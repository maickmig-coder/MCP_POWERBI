#!/usr/bin/env python3
"""Revisión automática de un tablero en construcción antes de entregarlo al analista (regla 21).

Solo lee el tablero (`01_ia\\[BI]`); no cambia nada. Revisa:
  1. archivos del reporte contra el esquema oficial de Microsoft;
  2. modelo: idioma, compatibilidad, sumas automáticas bloqueadas, «Fecha y hora automáticas» apagada,
     Calendario estándar y medida de la última actualización;
  3. que cada campo que usan los visuales exista en el modelo y que los KPI y gráficos usen medidas;
  4. encabezado y filtros según el diccionario de formatos (17) y que ninguna pieza se monte sobre otra ni se salga
     de la página;
  5. que no haya contraseñas, tokens ni rutas personales;
  6. texto en UTF-8 sin BOM;
  7. que el reporte no tenga cambios hechos fuera de la especificación.

Uso (desde la raíz MCP_POWERBI):
    python 00_dlc/02_ai_dlc_bi/01_Creacion/scripts/revisar_tablero.py --bi "01_bi/01_versiones/01_ia/[BI]"

Deja el resultado en `01_ia\\[BI]\\[BI] - revision.md`.
Códigos de salida: 0 sin errores (puede haber avisos) · 1 hay errores: no se entrega · 2 error de uso.
Requiere el paquete `jsonschema` (pip install jsonschema) para validar los esquemas; sin él, o sin conexión la
primera vez, esa revisión queda «No verificada» (aviso).
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import sys
import tempfile
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import construir_reporte as cr  # noqa: E402  (mismas medidas que el programa que arma el reporte)

VERSION = "1.1.0"  # 1.1.0 (2026-12-02): revisa choques y límites de la página en vez de cantidades
CACHE = Path(tempfile.gettempdir()) / "mcp_powerbi_esquemas"
TABLAS_AUTOMATICAS = ("LocalDateTable_", "DateTableTemplate_")
COLUMNAS_CALENDARIO = {"Fecha", "Año", "Número Mes", "Mes", "Mes Corto", "Día", "Orden Mes Año", "Mes Año"}
SECRETOS = re.compile(r"(password|pwd|passwd|contraseña|secret|token|api[_-]?key)\s*[=:]\s*[\"']?[^\s\"';]{3,}", re.I)
RUTA_PERSONAL = re.compile(r"[A-Za-z]:[\\/]+(Users|Usuarios)[\\/]+[^\\/\"']+", re.I)
TOL = 1.0  # tolerancia en píxeles al comparar posiciones


class Informe:
    def __init__(self):
        self.filas: list[tuple[str, str, str]] = []  # (estado, revisión, detalle)

    def ok(self, revision, detalle=""):
        self.filas.append(("OK", revision, detalle))

    def aviso(self, revision, detalle):
        self.filas.append(("AVISO", revision, detalle))

    def error(self, revision, detalle):
        self.filas.append(("ERROR", revision, detalle))

    @property
    def errores(self):
        return [f for f in self.filas if f[0] == "ERROR"]

    @property
    def avisos(self):
        return [f for f in self.filas if f[0] == "AVISO"]


# ---- 1. Esquemas ---------------------------------------------------------------------------------------------------
def _bajar(url: str) -> dict:
    CACHE.mkdir(parents=True, exist_ok=True)
    archivo = CACHE / (hashlib.sha1(url.encode()).hexdigest() + ".json")
    if archivo.exists():
        return json.loads(archivo.read_text(encoding="utf-8"))
    with urllib.request.urlopen(url, timeout=30) as r:
        datos = r.read().decode("utf-8")
    archivo.write_text(datos, encoding="utf-8")
    return json.loads(datos)


def revisar_esquemas(rep: Path, inf: Informe):
    try:
        import jsonschema
        from referencing import Registry, Resource
    except ImportError:
        inf.aviso("Esquema oficial", "No verificado: falta el paquete jsonschema (pip install jsonschema).")
        return
    registro = Registry(retrieve=lambda uri: Resource.from_contents(_bajar(uri)))
    archivos = [f for f in rep.rglob("*") if f.is_file() and ".pbi" not in f.parts
                and (f.suffix in (".json", ".pbip", ".pbir", ".pbism") or f.name == ".platform")
                and "RegisteredResources" not in f.parts]
    fallas, revisados = [], 0
    for f in sorted(archivos):
        d = json.loads(f.read_text(encoding="utf-8-sig"))
        url = d.get("$schema")
        if not url:
            continue
        try:
            esquema = _bajar(url)
        except Exception as e:  # sin conexión o versión no publicada
            inf.aviso("Esquema oficial", f"No verificado {f.relative_to(rep.parent)}: no se pudo leer {url} ({e.__class__.__name__}).")
            continue
        validador = jsonschema.Draft7Validator(esquema, registry=registro)
        errs = list(validador.iter_errors(d))
        revisados += 1
        if errs:
            fallas.append(f"{f.relative_to(rep.parent)}: {errs[0].message[:160]}")
    if fallas:
        for x in fallas:
            inf.error("Esquema oficial", x)
    else:
        inf.ok("Esquema oficial", f"{revisados} archivos cumplen su esquema")


# ---- 2. Modelo -----------------------------------------------------------------------------------------------------
def leer(ruta: Path) -> str:
    return ruta.read_text(encoding="utf-8-sig") if ruta.exists() else ""


def revisar_modelo(mod: Path, inf: Informe, modo_fecha: str = "jerarquia"):
    definicion = mod / "definition"
    modelo_tmdl, base_tmdl = leer(definicion / "model.tmdl"), leer(definicion / "database.tmdl")
    tablas = cr.leer_modelo(mod)
    def chequear(cond, revision, ok, mal):
        (inf.ok(revision, ok) if cond else inf.error(revision, mal))
    chequear(re.search(r"^\tculture:\s*es-CO", modelo_tmdl, re.M), "Idioma del modelo", "es-CO",
             "El modelo no está en es-CO (regla 19 §3.1)")
    chequear(re.search(r"compatibilityLevel:\s*1606", base_tmdl), "Compatibilidad", "1606",
             "La compatibilidad no es 1606 (regla 19 §3.1)")
    chequear(re.search(r"^\tdiscourageImplicitMeasures", modelo_tmdl, re.M), "Sumas automáticas", "bloqueadas",
             "Falta discourageImplicitMeasures (regla 19 §3.3)")
    chequear(re.search(r"__PBI_TimeIntelligenceEnabled\s*=\s*0", modelo_tmdl), "Fecha y hora automáticas", "apagada",
             "«Fecha y hora automáticas» no está apagada (__PBI_TimeIntelligenceEnabled = 0, regla 19 §3.1)")
    automaticas = [t for t in tablas if t.startswith(TABLAS_AUTOMATICAS)]
    chequear(not automaticas, "Tablas de fecha ocultas", "ninguna",
             f"Hay tablas automáticas de fecha: {', '.join(automaticas)} (borrarlas con el servidor, regla 19)")
    cal = tablas.get("Calendario")
    if not cal and modo_fecha == "ninguno":
        inf.aviso("Calendario", "Sin Calendario ni filtro de fecha («filtro_fecha»: «ninguno»): solo si la fuente no tiene "
                  "fecha y el analista lo decidió en el levantamiento (17 §4.2)")
    elif not cal:
        inf.error("Calendario", "Falta la tabla Calendario estándar (regla 20 §3)")
    else:
        faltan = COLUMNAS_CALENDARIO - cal["columnas"]
        chequear(not faltan, "Calendario", "columnas completas", f"Faltan columnas: {', '.join(sorted(faltan))}")
        cal_tmdl = leer(definicion / "tables" / "Calendario.tmdl")
        chequear("dataCategory: Time" in cal_tmdl, "Calendario como tabla de fechas", "marcada",
                 "Calendario no está marcada como tabla de fechas")
        chequear(re.search(r"toColumn:\s*Calendario\.Fecha", leer(definicion / "relationships.tmdl")),
                 "Relación con el Calendario", "existe", "Ninguna tabla está unida a Calendario[Fecha]")
    fa = tablas.get("Fecha De Actualización")
    tmdl_fa = leer(definicion / "tables" / "Fecha De Actualización.tmdl")
    if not fa or "Última Actualización" not in fa["medidas"]:
        inf.error("Última actualización", "Falta la tabla «Fecha De Actualización» o su medida «Última Actualización» (17 §2.3)")
    elif "AM/PM" not in tmdl_fa:
        inf.error("Última actualización", "La medida no tiene el formato dd/MM/yyyy hh:mm:ss AM/PM (17 §2.3)")
    else:
        inf.ok("Última actualización", "tabla, medida y formato")
    return tablas


# ---- 3. Campos de los visuales ----------------------------------------------------------------------------------
def _recorrer(nodo, encontrados):
    if isinstance(nodo, dict):
        for tipo in ("Column", "Measure"):
            x = nodo.get(tipo)
            if isinstance(x, dict) and "Property" in x:
                ent = x.get("Expression", {}).get("SourceRef", {}).get("Entity")
                if ent:
                    encontrados.append((tipo, ent, x["Property"]))
        for v in nodo.values():
            _recorrer(v, encontrados)
    elif isinstance(nodo, list):
        for v in nodo:
            _recorrer(v, encontrados)


def visuales(rep: Path):
    for f in sorted((rep / "definition" / "pages").glob("*/visuals/*/visual.json")):
        yield f, json.loads(f.read_text(encoding="utf-8-sig"))


def revisar_campos(rep: Path, tablas, inf: Informe):
    rotos, implicitas = set(), set()
    for f, d in visuales(rep):
        v = d.get("visual", {})
        usados = []
        _recorrer(v.get("query", {}), usados)
        _recorrer(d.get("filterConfig", {}), usados)
        for tipo, t, c in usados:
            grupo = "columnas" if tipo == "Column" else "medidas"
            if c not in tablas.get(t, {}).get(grupo, set()):
                rotos.add(f"{t}[{c}] ({'columna' if tipo == 'Column' else 'medida'})")
        for rol in v.get("query", {}).get("queryState", {}).values():
            for p in rol.get("projections", []):
                if "Aggregation" in p.get("field", {}):
                    implicitas.add(f"{v.get('visualType')} «{p.get('displayName') or p.get('queryRef')}»")
    for x in sorted(rotos):
        inf.error("Campos de los visuales", f"No existe en el modelo: {x}")
    for x in sorted(implicitas):
        inf.error("Solo medidas", f"Suma automática en {x}: usar una medida (regla 19 §3.3)")
    if not rotos and not implicitas:
        inf.ok("Campos de los visuales", "todos existen y los valores usan medidas")


# ---- 4. Encabezado y filtros ------------------------------------------------------------------------------------
def _cerca(a, b):
    return abs(float(a) - float(b)) <= TOL


def _lit(obj, *ruta):
    for k in ruta:
        if isinstance(obj, list):
            obj = obj[0] if obj else {}
        obj = obj.get(k, {}) if isinstance(obj, dict) else {}
    return obj.get("expr", {}).get("Literal", {}).get("Value") if isinstance(obj, dict) else None


def modo_fecha_de(bi: Path) -> str:
    """Forma del filtro de fecha elegida en la especificación: jerarquia (por defecto), separado o ninguno (17 §4.2)."""
    espec = bi / f"{bi.name} - especificacion.json"
    if not espec.exists():
        return "jerarquia"
    return json.loads(espec.read_text(encoding="utf-8-sig")).get("filtro_fecha", "jerarquia")


def revisar_encabezado(rep: Path, inf: Informe):
    modo_fecha = modo_fecha_de(rep.parent)
    paginas = {}
    for f, d in visuales(rep):
        paginas.setdefault(f.parents[2].name, []).append(d)
    nombres = {}
    for pj in (rep / "definition" / "pages").glob("*/page.json"):
        nombres[pj.parent.name] = json.loads(pj.read_text(encoding="utf-8-sig")).get("displayName", pj.parent.name)
    for pid, vs in paginas.items():
        pag = nombres.get(pid, pid)
        problemas = []
        def buscar(tipo, cond):
            return [d for d in vs if d.get("visual", {}).get("visualType") == tipo and cond(d["position"])]
        segs_todas = buscar("slicer", lambda p: True)
        filas_y = sorted({round(d["position"]["y"]) for d in segs_todas}) or [cr.SEG["y"]]
        esperadas = [cr.SEG["y"] + n * cr.SEG["paso_fila"] for n in range(len(filas_y))]
        if filas_y != esperadas:
            problemas.append(f"filas de filtros en y {', '.join(map(str, esperadas))} (hay y {', '.join(map(str, filas_y))})")
        h_header = cr.alto_header(len(filas_y))
        fondo = buscar("shape", lambda p: _cerca(p["x"], 0) and _cerca(p["y"], 0) and _cerca(p["width"], 1280))
        if not fondo or not _cerca(fondo[0]["position"]["height"], h_header):
            problemas.append(f"fondo del encabezado de 1280 × {h_header} en 0,0 ({len(filas_y)} fila(s) de filtros)")
        elif len(filas_y) > 1:
            inf.aviso(f"Encabezado · {pag}", f"Filtros en {len(filas_y)} filas (caso atípico): confirmar con el analista (17 §4.1)")
        titulos = buscar("textbox", lambda p: _cerca(p["x"], cr.TITULO["x"]) and _cerca(p["y"], cr.TITULO["y"]))
        if not titulos:
            problemas.append("título en x 10, y 7")
        else:
            t = titulos[0]
            texto = "".join(r.get("value", "") for par in t["visual"]["objects"]["general"][0]["properties"]["paragraphs"]
                            for r in par.get("textRuns", []))
            a = cr.ancho_titulo(texto)
            if not _cerca(t["position"]["width"], a):
                problemas.append(f"ancho del título {t['position']['width']} (debe ser {a} para «{texto}»)")
            x_sep = cr.TITULO["x"] + a + cr.SEPARADOR["despues_titulo"]
            if not buscar("shape", lambda p: _cerca(p["x"], x_sep) and _cerca(p["width"], cr.SEPARADOR["ancho"])):
                problemas.append(f"separador de 2 px en x {x_sep}")
            x_f = x_sep + cr.FECHA["despues_separador"]
            fecha = buscar("card", lambda p: _cerca(p["x"], x_f) and _cerca(p["y"], cr.FECHA["y"]))
            if not fecha:
                problemas.append(f"«Última actualización» en x {x_f}, y 7")
            if not buscar("shape", lambda p: _cerca(p["x"], x_f) and _cerca(p["y"], cr.FECHA["linea_y"])):
                problemas.append(f"línea bajo la etiqueta en x {x_f}, y {cr.FECHA['linea_y']}")
        lg = cr.LOGO_POS
        logos = buscar("image", lambda p: _cerca(p["x"], lg["x"]) and _cerca(p["y"], lg["y"])
                       and _cerca(p["width"], lg["ancho"]) and _cerca(p["height"], lg["alto"]))
        if len([d for d in vs if d["visual"].get("visualType") == "image"]) != 1 or not logos:
            problemas.append("un solo logo, Nebula, de 121 × 29 en x 1144, y 23")
        elif _lit(logos[0]["visual"]["objects"], "imageScaling", "properties", "imageScalingType") != "'Fit'":
            problemas.append("logo con escala «Ajustar»")
        segs = sorted(segs_todas, key=lambda d: (d["position"]["y"], d["position"]["x"]))
        if not segs and modo_fecha != "ninguno":
            problemas.append("filtro de fecha en la fila de filtros")
        elif segs:
            ref = lambda c: c.replace("[", ".").rstrip("]")
            refs_de = lambda s: [p.get("queryRef") for p in s["visual"]["query"]["queryState"]["Values"]["projections"]]
            if modo_fecha == "ninguno":
                pass  # sin filtro de fecha por decisión del analista (fuente sin fecha); se avisa en revisar_modelo
            elif modo_fecha == "separado":
                esperado = [[ref(c) for c in f["campos"]] for f in cr.FILTROS_FECHA_SEPARADOS]
                hay = [refs_de(s) for s in segs[:len(esperado)]]
                if hay != esperado:
                    problemas.append(f"primeros filtros = Año, Mes y Día por separado (hay {hay})")
            else:
                esperado = [ref(c) for c in cr.FILTRO_FECHA["campos"]]
                if refs_de(segs[0]) != esperado:
                    problemas.append(f"primer filtro = Fecha en jerarquía {' → '.join(esperado)} (hay {refs_de(segs[0])})")
                elif not segs[0]["visual"].get("expansionStates"):
                    problemas.append("filtro de fecha abierto hasta el mes")
            for s in segs:
                p, v = s["position"], s["visual"]
                if not _cerca(p["height"], cr.SEG["alto"]):
                    problemas.append(f"filtro en x {round(p['x'])}: alto 69")
                if not v.get("syncGroup", {}).get("groupName"):
                    problemas.append(f"filtro en x {round(p['x'])}: sincronizado con las demás páginas")
                if _lit(v.get("visualContainerObjects", {}), "border", "properties", "radius") != "6D":
                    problemas.append(f"filtro en x {round(p['x'])}: radio 6")
                fondo_seg = v.get("visualContainerObjects", {}).get("background", [{}])[0].get("properties", {})
                if json.dumps(fondo_seg).find(cr.C["seg_fondo"]) < 0:
                    problemas.append(f"filtro en x {round(p['x'])}: fondo #474747")
        if problemas:
            for x in problemas:
                inf.error(f"Encabezado · {pag}", f"Falta o no coincide: {x} (17 §2 y §4)")
        else:
            inf.ok(f"Encabezado · {pag}", "título, separador, última actualización, logo y filtros en su lugar")


# ---- 4b. Organización: nada encima de otra cosa ni fuera de la página -------------------------------------------
def _es_fondo_o_linea(d) -> bool:
    """El fondo del encabezado lleva piezas encima a propósito; la línea de 1 px va dentro de «Última actualización»."""
    p, tipo = d["position"], d.get("visual", {}).get("visualType")
    return tipo == "shape" and ((_cerca(p["x"], 0) and _cerca(p["y"], 0) and _cerca(p["width"], 1280))
                                or float(p["height"]) <= 2)


def _boton_dentro(boton, grafico) -> bool:
    """True si `boton` es un botón de vista (marcador) completamente dentro de `grafico`."""
    v = boton.get("visual", {})
    if v.get("visualType") != "actionButton" or "'Bookmark'" not in json.dumps(v.get("visualContainerObjects", {})):
        return False
    b, g = boton["position"], grafico["position"]
    return (float(b["x"]) >= float(g["x"]) - TOL and float(b["y"]) >= float(g["y"]) - TOL
            and float(b["x"]) + float(b["width"]) <= float(g["x"]) + float(g["width"]) + TOL
            and float(b["y"]) + float(b["height"]) <= float(g["y"]) + float(g["height"]) + TOL)


def revisar_organizacion(rep: Path, inf: Informe):
    """Sin cantidades máximas (17 §3): lo que se revisa es que ninguna pieza se monte sobre otra y que todo quede
    dentro de la página de 1280 × 720 (la página no crece hacia abajo)."""
    paginas, nombres = {}, {}
    for f, d in visuales(rep):
        paginas.setdefault(f.parents[2].name, []).append(d)
    for pj in (rep / "definition" / "pages").glob("*/page.json"):
        nombres[pj.parent.name] = json.loads(pj.read_text(encoding="utf-8-sig")).get("displayName", pj.parent.name)
    ancho_l, alto_l = cr.LIENZO
    for pid, vs in paginas.items():
        pag, problemas = nombres.get(pid, pid), []
        def rect(d):
            p = d["position"]
            return float(p["x"]), float(p["y"]), float(p["x"]) + float(p["width"]), float(p["y"]) + float(p["height"])
        def nombre(d):
            v = d.get("visual", {})
            return f"{v.get('visualType')} en x {round(float(d['position']['x']))}, y {round(float(d['position']['y']))}"
        for d in vs:
            x0, y0, x1, y1 = rect(d)
            if x0 < -TOL or y0 < -TOL or x1 > ancho_l + TOL or y1 > alto_l + TOL:
                problemas.append(f"{nombre(d)} se sale de la página de {ancho_l} × {alto_l}")
        piezas = [d for d in vs if not _es_fondo_o_linea(d)]
        for i, a in enumerate(piezas):
            for b in piezas[i + 1:]:
                if a.get("isHidden") or b.get("isHidden"):
                    continue  # vistas con marcadores: comparten lugar y solo una se ve a la vez (17 §3.2)
                if _boton_dentro(a, b) or _boton_dentro(b, a):
                    continue  # botón de vista dentro de su gráfico, arriba a la derecha (17 §3.2)
                ax0, ay0, ax1, ay1 = rect(a)
                bx0, by0, bx1, by1 = rect(b)
                if min(ax1, bx1) - max(ax0, bx0) > TOL and min(ay1, by1) - max(ay0, by0) > TOL:
                    problemas.append(f"{nombre(a)} se monta sobre {nombre(b)}")
        if problemas:
            for x in problemas:
                inf.error(f"Organización · {pag}", f"{x} (17 §3)")
        else:
            inf.ok(f"Organización · {pag}", "ninguna pieza se monta sobre otra y todo cabe en la página")
    revisar_marcadores(rep, paginas, inf)


def revisar_marcadores(rep: Path, paginas, inf: Informe):
    """Vistas con marcadores (17 §3.2): cada botón de vista apunta a un marcador que existe, y cada marcador solo
    nombra piezas de su propia página."""
    carpeta = rep / "definition" / "bookmarks"
    marcadores = {}
    for f in carpeta.glob("*.bookmark.json") if carpeta.exists() else []:
        d = json.loads(f.read_text(encoding="utf-8-sig"))
        marcadores[d.get("name")] = d
    problemas = []
    for pid, vs in paginas.items():
        for d in vs:
            enlace = d.get("visual", {}).get("visualContainerObjects", {}).get("visualLink", [{}])[0].get("properties", {})
            if enlace.get("type", {}).get("expr", {}).get("Literal", {}).get("Value") == "'Bookmark'":
                nombre = (enlace.get("bookmark", {}).get("expr", {}).get("Literal", {}).get("Value") or "").strip("'")
                if nombre not in marcadores:
                    problemas.append(f"un botón de vista apunta al marcador {nombre or '(vacío)'}, que no existe")
    for nombre, d in marcadores.items():
        estado = d.get("explorationState", {})
        pid = estado.get("activeSection")
        nombres = {x.get("name") for x in paginas.get(pid, [])}
        faltan = [n for n in d.get("options", {}).get("targetVisualNames", []) if n not in nombres]
        if pid not in paginas or faltan:
            problemas.append(f"el marcador «{d.get('displayName')}» nombra piezas que no están en su página")
    if problemas:
        for x in problemas:
            inf.error("Vistas con marcadores", f"{x} (17 §3.2)")
    elif marcadores:
        inf.ok("Vistas con marcadores", f"{len(marcadores)} marcadores, todos con sus botones y piezas")


# ---- 5 y 6. Secretos, rutas personales y codificación ------------------------------------------------------------
def revisar_texto(bi: Path, inf: Informe):
    secretos, rutas, bom, no_utf8 = [], [], [], []
    for f in sorted(bi.rglob("*")):
        if not f.is_file() or ".pbi" in f.parts or f.suffix.lower() in (".png", ".jpg", ".jpeg", ".abf"):
            continue
        datos = f.read_bytes()
        if datos.startswith(b"\xef\xbb\xbf"):
            bom.append(f.name)
        try:
            texto = datos.decode("utf-8-sig")
        except UnicodeDecodeError:
            no_utf8.append(f.name)
            continue
        rel = str(f.relative_to(bi))
        if SECRETOS.search(texto):
            secretos.append(rel)
        if RUTA_PERSONAL.search(texto):
            rutas.append(rel)
    for x in secretos:
        inf.error("Contraseñas y tokens", f"Posible secreto en {x}: revisarlo y quitarlo")
    for x in rutas:
        inf.aviso("Rutas personales", f"Ruta de un usuario en {x}: usar una ruta acordada (regla 16, Paso 0.1)")
    for x in no_utf8:
        inf.error("Codificación", f"{x} no está en UTF-8")
    for x in bom:
        inf.error("Codificación", f"{x} tiene BOM (debe ser UTF-8 sin BOM)")
    if not secretos:
        inf.ok("Contraseñas y tokens", "ninguno")
    if not rutas:
        inf.ok("Rutas personales", "ninguna")
    if not no_utf8 and not bom:
        inf.ok("Codificación", "UTF-8 sin BOM")


# ---- 7. Cambios fuera de la especificación ---------------------------------------------------------------------
def revisar_construccion(bi: Path, rep: Path, inf: Informe):
    man = bi / f"{bi.name} - construccion.json"
    if not man.exists():
        inf.aviso("Construcción", "No hay registro de construcción: el reporte no se armó con construir_reporte.py (regla 20)")
        return
    anterior = json.loads(man.read_text(encoding="utf-8")).get("huella_reporte")
    if anterior == cr.huella(rep):
        inf.ok("Construcción", "el reporte es el que armó el programa desde la especificación")
    else:
        inf.aviso("Construcción", "El reporte cambió después de construirlo (se guardó en Power BI o a mano). "
                  "Si los cambios se aceptan, pasarlos a la especificación y reconstruir (regla 20 §1).")


# ---- Informe --------------------------------------------------------------------------------------------------
def escribir_informe(bi: Path, inf: Informe) -> Path:
    ahora = dt.datetime.now().astimezone().isoformat(timespec="seconds")
    estado = "NO SE ENTREGA" if inf.errores else "LISTO PARA LA REVISIÓN DEL ANALISTA"
    lineas = [f"# Revisión automática — {bi.name}", "",
              f"> {ahora} · revisar_tablero.py v{VERSION} · regla 21", "",
              f"**Resultado: {estado}** — {len(inf.errores)} error(es), {len(inf.avisos)} aviso(s).", "",
              "| Estado | Revisión | Detalle |", "|---|---|---|"]
    for e, r, d in inf.filas:
        lineas.append(f"| {e} | {r} | {d.replace('|', '/')} |")
    lineas += ["", "Los errores se corrigen antes de pedir al analista que abra el tablero. Los avisos se explican al "
               "analista y se registran en el levantamiento."]
    salida = bi / f"{bi.name} - revision.md"
    with open(salida, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lineas) + "\n")
    return salida


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Revisión automática de un tablero en construcción (regla 21).")
    ap.add_argument("--bi", required=True, help="Carpeta de trabajo: 01_bi/01_versiones/01_ia/[Nombre exacto BI]")
    a = ap.parse_args(argv)
    bi = Path(a.bi)
    if not bi.is_absolute():
        bi = (Path.cwd() / bi).resolve()
    rep, mod = bi / f"{bi.name}.Report", bi / f"{bi.name}.SemanticModel"
    if not rep.exists() or not mod.exists():
        print(f"ERROR: no encuentro {rep.name} y {mod.name} en {bi}")
        return 2
    inf = Informe()
    try:
        revisar_esquemas(rep, inf)
        tablas = revisar_modelo(mod, inf, modo_fecha_de(bi))
        revisar_campos(rep, tablas, inf)
        revisar_encabezado(rep, inf)
        revisar_organizacion(rep, inf)
        revisar_texto(bi, inf)
        revisar_construccion(bi, rep, inf)
    except cr.ErrorEspecificacion as e:
        inf.error("Modelo", str(e))
    salida = escribir_informe(bi, inf)
    for e, r, d in inf.filas:
        if e != "OK":
            print(f"{e:5} {r}: {d}")
    print(f"{'NO SE ENTREGA' if inf.errores else 'OK'}: {len(inf.errores)} error(es), {len(inf.avisos)} aviso(s). "
          f"Informe: {salida.name}")
    return 1 if inf.errores else 0


if __name__ == "__main__":
    sys.exit(main())
