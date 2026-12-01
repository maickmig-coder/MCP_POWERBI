#!/usr/bin/env python3
"""CENSO BI — ritual AI-DLC v2.3.14. Genera, valida y registra el censo de un tablero Power BI en PBIP.

La única salida es un Markdown. El script hace todo el trabajo mecánico (inventarios, IDs, posiciones, bindings,
dependencias, clasificación de uso, conciliación); la IA solo completa los marcadores [IA: ...].

Comandos (todos de solo lectura sobre el PBIP):
  borrador    Lee el PBIP y escribe "<BI> - censo.md" con todo lo mecánico resuelto.
  pendientes  Lista los marcadores [IA: ...] que faltan, con su línea.
  validar     Revisa el Markdown y lo concilia contra el PBIP.
  comparar    Compara el borrador con el censo vigente: traslada validaciones y escribe el bloque de cambios.
  iniciar-validacion  Prepara un borrador de tipo Validación (mismo PBIP) para registrar respuestas del dueño.
  registrar   Valida y, si no hay errores, cierra la ejecución: historial, registro de cambios y archivo del censo anterior;
              después actualiza el diccionario de datos (00_dlc/00_diccionario_datos) con las fuentes del censo (R60).
  guia-validacion  Ficha de cada punto pendiente, en orden, para presentarlo al dueño uno por uno (R59).
  vigencia    Dice si el censo corresponde a la última versión del PBIP y si es apto para el DLC de modificación.
  inventario  (diagnóstico) Vuelca a JSON lo que el script lee del PBIP.

Ejemplos:
  python scripts/censo.py borrador --pbip "C:/.../01_versiones/00_original/GC - Flotillas" --salida "C:/.../02_censo/GC - Flotillas" \
      --version 00_original --tipo Inicial --correo-ejecutor a@b.co --correo-dueno-tablero c@d.co
  python scripts/censo.py pendientes --markdown "C:/.../GC - Flotillas - censo.md"
  python scripts/censo.py validar   --pbip "C:/.../GC - Flotillas" --markdown "C:/.../GC - Flotillas - censo.md"
  python scripts/censo.py registrar --pbip "C:/.../GC - Flotillas" --markdown "C:/.../GC - Flotillas - censo.md" --alcance "..."

Requiere solo Python 3.9+ (sin paquetes externos).
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from censo_analisis import TARJETAS, TIPO_LEGIBLE, analyze  # noqa: E402
from censo_lectura import (AUTO_DATE, M_OPS, comentarios, dax_refs, elide_long_literals, origen_m,  # noqa: E402
                           read_pbip, referencias_m, sql_nativo, tablas_sql_detalle)
import censo_versiones as cv  # noqa: E402

RITUAL = "2.3.14"
# DLC del diccionario de datos (hermano de este DLC en 00_dlc): se actualiza al registrar un censo (R60)
DICCIONARIO_DIR = Path(__file__).resolve().parents[2] / "00_diccionario_datos"


def actualizar_diccionario(censo_vigente: Path, correo: str) -> None:
    """R60: al registrar un censo, el diccionario de datos incorpora sus fuentes. Si falla, el censo ya quedó
    registrado: solo se avisa (se puede repetir con «actualiza censos» en el DLC del diccionario)."""
    script = DICCIONARIO_DIR / "scripts" / "diccionario.py"
    if not script.exists():
        print(f"AVISO (R60): no se encontró el DLC del diccionario en {DICCIONARIO_DIR}; el diccionario no se actualizó.")
        return
    censos = censo_vigente.resolve().parent.parent  # 02_censo
    print("\nActualizando el diccionario de datos (R60)…")
    # el proceso hijo escribe en UTF-8 (sin esto usa la página de códigos de Windows y las tildes salen dañadas)
    entorno = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1"}
    try:
        r = subprocess.run([sys.executable, str(script), "actualizar", "--censos", str(censos), "--salida",
                            str(DICCIONARIO_DIR), "--correo-ejecutor", correo],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600, env=entorno)
        print(r.stdout.rstrip())
        if r.returncode != 0:
            print((r.stderr or "").rstrip())
            print("AVISO (R60): el censo quedó registrado, pero el diccionario no se actualizó. "
                  "Repetir con «actualiza censos» en el DLC del diccionario.")
    except Exception as e:  # noqa: BLE001 - el registro del censo ya terminó; no se revierte
        print(f"AVISO (R60): el censo quedó registrado, pero el diccionario no se actualizó ({e}). "
              "Repetir con «actualiza censos».")
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass

CAT = {
    "estado_uso": {"En uso", "Uso técnico", "Sin uso interno identificado", "Uso desconocido", "Referencia rota"},
    "estado_censo": {"Completado y validado", "Completado pendiente de validación", "Revisión incompleta", "Interrumpido", "Fallido"},
    "tipo_censo": {"Inicial", "Actualización", "Validación"},
    "tipo_hallazgo": {"Hallazgo", "Riesgo", "Vacío", "Observación"},
    "prioridad": {"Alta", "Media", "Baja"},
    "estado_punto": {"Pendiente de validación", "Confirmado por el dueño", "Descartado por el dueño"},
    "certeza": {"Encontrado", "Inferido", "Desconocido"},
}
SECCIONES = ["Control obligatorio previo", "Identificación", "Objetivo y alcance", "Fuentes de datos y conexiones", "Transformaciones",
             "Modelo de datos", "Columnas", "Medidas", "Páginas", "Visuales", "KPIs", "Filtros, segmentaciones e interacciones",
             "Bookmarks, botones y navegación", "Recursos, tema y presentación", "Reglas de negocio", "Dependencias",
             "Hallazgos, vacíos y puntos de revisión", "Limitaciones y control para DLC posteriores", "Validación final"]
CLASES = ["V", "F", "D", "M", "PQ", "BK", "SQL", "SEC"]
OBLIGATORIAS = ["V", "F", "D", "M", "PQ", "BK"]
VERBOS = re.compile(r"\b(cambiar|eliminar|reemplazar|corregir|desactivar|retirar|depurar|borrar|quitar|usar\s+\S+\s+en\s+lugar\s+de)\b", re.I)
TRUNC = re.compile(r"\b[0-9a-f][0-9a-f-]{5,}(?:…|\.\.\.)")
APROX = re.compile(r"(≈|~\s*\d|\baprox\.?\s*\d|\baproximadamente\s+\d)", re.I)
EMAIL = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
CID = re.compile(r"^\d{8}T\d{6}-[a-z0-9-]+$")
FECHA = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?([+-]\d{2}:\d{2}|Z)$")
IA = re.compile(r"\[IA:[^\]]*\]")


# =============================================================================================
# Markdown
# =============================================================================================
def cell(v):
    if v is None or v == "" or v == []:
        return "—"
    if isinstance(v, bool):
        return "Sí" if v else "No"
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    return str(v).replace("|", "\\|").replace("\n", " ").strip() or "—"


def tabla(headers, rows, num=()):
    if not rows:
        return "_Sin registros._\n"
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join("---:" if h in num else "---" for h in headers) + "|"]
    out += ["| " + " | ".join(cell(x) for x in r) + " |" for r in rows]
    return "\n".join(out) + "\n"


def code(lang, text):
    fence = "````" if "```" in text else "```"
    return f"{fence}{lang}\n{text.rstrip()}\n{fence}\n"


def ref_txt(t, c):
    return f"Expresión «{c}»" if t is None else f"{t}[{c}]"


# =============================================================================================
# Fuentes: estructura real (catálogo de Athena), tablas embebidas y tablas de fecha automáticas (R61–R63)
# =============================================================================================
MAX_FILAS_EMBEBIDA = 200  # se muestran completas hasta este tamaño; si no, las primeras y el total


def _modulo_diccionario():
    """diccionario.py del DLC del diccionario: el censo lee el catálogo de Athena igual que el diccionario."""
    ruta = DICCIONARIO_DIR / "scripts"
    if not (ruta / "diccionario.py").exists():
        return None
    if str(ruta) not in sys.path:
        sys.path.insert(0, str(ruta))
    try:
        import diccionario  # noqa: PLC0415
        return diccionario
    except Exception:  # noqa: BLE001
        return None


def _pii(dd, nombre) -> str:
    """«Sí (por el nombre)» si el nombre de la columna sugiere un dato personal (regla del diccionario de datos)."""
    f = getattr(dd, "es_dato_personal", None)
    si = f(nombre) if f else bool(dd.PII_RE.search(nombre or ""))
    return "Sí (por el nombre)" if si else "—"


def _norm_tabla(t: str) -> str:
    return re.sub(r"[^a-z0-9]", "", (t or "").lower())


def equivalentes_athena(cat: dict, nombre: str, columnas: list[str]) -> list[tuple[str, int, int]]:
    """Tablas del catálogo de Athena con el mismo nombre (sin importar esquema, guiones ni el prefijo «spiga_») que una
    fuente que no está en el catálogo: SQL Server, flujo de datos. Es una pista para la migración, no una confirmación.
    Devuelve [(«esquema.tabla», columnas del tablero que coinciden por nombre, total de columnas del tablero)]."""
    n = _norm_tabla(nombre)
    if not n:
        return []
    claves = {n, "spiga" + n, n[5:] if n.startswith("spiga") else n}
    cols = {re.sub(r"[^a-z0-9]", "", c.lower()) for c in columnas if c}
    out = []
    for k, e in cat.items():
        if _norm_tabla(k.split(".", 1)[1]) in claves:
            reales = {re.sub(r"[^a-z0-9]", "", c.lower()) for c, _ in e["columnas"]}
            out.append((k, len(cols & reales), len(cols)))
    return sorted(out, key=lambda x: (-x[1], x[0]))[:4]


def _txt_equivalentes(eq) -> str:
    if not eq:
        return "no hay en el catálogo de Athena una tabla con ese nombre"
    return "posible equivalente en Athena, por nombre: " + ", ".join(
        f"`{k}` ({m} de {t} columnas del tablero coinciden)" if t else f"`{k}`" for k, m, t in eq)


def estructura_real(inv: dict, a: dict) -> dict:
    """R61: compara cada fuente de base de datos con su estructura real en el catálogo de Athena.
    Devuelve {"estado": texto del catálogo, "fuentes": [ {tabla, clave, en_catalogo, filas, cambios, fuera} ]}."""
    dd = _modulo_diccionario()
    res = {"estado": "", "fuentes": [], "n_catalogo": 0}
    if dd is None:
        res["estado"] = "No se encontró el DLC del diccionario de datos; la comparación con la estructura real no se hizo."
        return res
    rutas = dd.rutas_catalogo(DICCIONARIO_DIR)
    if not rutas:
        res["estado"] = "No hay catálogo configurado (`00_dlc/00_diccionario_datos/config.json`); la comparación no se hizo."
        return res
    faltan = dd.catalogo_faltante(DICCIONARIO_DIR)
    if faltan:
        res["estado"] = ("No se encontró el catálogo de Athena (" + ", ".join(p.name for p in faltan) +
                         "); la comparación con la estructura real no se hizo.")
        return res
    cat = dd.leer_catalogo(DICCIONARIO_DIR)
    res["n_catalogo"] = len(cat)
    res["catalogo"] = cat
    res["estado"] = (f"Catálogo de Athena: {', '.join(p.name for p in rutas)} ({len(cat)} tablas), configurado en "
                     "`00_dlc/00_diccionario_datos/config.json`. Es una copia del catálogo; si está desactualizado, una "
                     "columna puede figurar como «No está en el catálogo» sin que falte en la base.")
    tablas = {t["tabla"]: t for t in inv.get("tablas", [])}
    for q in a["consultas"] + a.get("compartidas", []):
        info = dd.analizar_m(q["codigo"])  # el diccionario ignora el código comentado (/* … */)
        if not info["conector"]:
            continue  # embebida, literal o calculada en M: no viene de una base
        org = origen_m(q["codigo"])
        f = {"tabla": q["tabla"], "motor": info["motor"], "clave": None, "en_catalogo": False, "filas": [], "cambios": [],
             "fuera": [], "compuesto": info["compuesto"], "sql": None, "tablas_sql": [], "sin_catalogo": [],
             "origen": org, "compartida": q.get("compartida", False), "usada_por": q.get("tablas_finales", []),
             "equivalentes": [], "detalle_sql": []}
        res["fuentes"].append(f)
        cols_tablero = [a["col_rows"][(q["tabla"], c["nombre"])]["origen"] for c in tablas.get(q["tabla"], {"columnas": []})["columnas"]
                        if not c["calculada"]]
        sqls = sql_nativo(q["codigo"])
        if sqls:  # consulta SQL nativa: se comparan las tablas que lee (FROM/JOIN) y las columnas que devuelve
            _estructura_sql(f, q, sqls, cat, dd, tablas, a)
            for d in f["detalle_sql"]:
                if not cat.get(d["clave"]):
                    d["equivalentes"] = equivalentes_athena(cat, d["tabla"], cols_tablero)
            continue
        if info["motor"] == "Flujo de datos de Power BI":
            f["equivalentes"] = equivalentes_athena(cat, org.get("entidad") or "", cols_tablero)
            continue
        if info["motor"] in ("SharePoint", "Archivo Excel", "Archivo CSV", "Carpeta", "Web"):
            tipos = [t for st in q["pasos"] for t in st.get("tipos", [])]
            f["columnas_archivo"] = list(dict.fromkeys(c for c, _ in tipos))
            continue
        clave = dd.clave_catalogo(info) if info["motor"] == "Amazon Athena" else None
        f["clave"] = clave
        entrada = cat.get(clave) if clave else None
        if not entrada:
            continue
        f["en_catalogo"] = True
        t = tablas.get(q["tabla"], {"columnas": []})
        modelo = {}
        for c in t["columnas"]:
            if c["calculada"]:
                continue
            origen = a["col_rows"][(q["tabla"], c["nombre"])]["origen"]
            modelo.setdefault(dd.clave_col(origen if origen not in ("", "—") else c["nombre"]), (origen, c))
        quitadas = {}
        for st in q["pasos"]:
            for x in st.get("eliminadas") or []:
                quitadas[dd.clave_col(x)] = f"Quitada en el paso {st['idx']} «{st['paso']}» (4)"
        for nombre, tipo_real in entrada["columnas"]:
            k = dd.clave_col(nombre)
            pii = _pii(dd, nombre)
            if k in modelo:
                origen, c = modelo.pop(k)
                tipo_mod = c["tipo_dato"] or "—"
                m_real, m_mod = dd.tipo_m_catalogo(tipo_real), dd.tipo_m(tipo_mod)
                fam_r, fam_m = dd.FAMILIA_M.get(m_real), dd.FAMILIA_M.get(m_mod)
                if fam_r and fam_m and fam_r != fam_m:
                    resultado = f"Cambia de tipo: {fam_r} → {fam_m}"
                    f["cambios"].append((origen, tipo_real, tipo_mod, c, f"{fam_r} → {fam_m}"))
                elif m_real == "type number" and m_mod == "Int64.Type":
                    resultado = "Cambia de tipo: decimal → entero"
                    f["cambios"].append((origen, tipo_real, tipo_mod, c, "decimal → entero"))
                else:
                    resultado = "Igual"
                f["filas"].append([origen, tipo_real, ref_txt(q["tabla"], c["nombre"]), tipo_mod, resultado, pii])
            else:
                f["filas"].append([nombre, tipo_real, "—", "—", quitadas.get(k, "No se carga"), pii])
        creadas = creadas_en_power_query(q)
        for origen, c in modelo.values():  # columnas que el tablero carga y el catálogo no tiene
            if c["nombre"] in creadas or origen in creadas:
                f["filas"].append(["—", "—", ref_txt(q["tabla"], c["nombre"]), c["tipo_dato"] or "—",
                                   creadas.get(c["nombre"]) or creadas[origen], "—"])
                continue
            f["fuera"].append((origen, c))
            f["filas"].append([origen, "—", ref_txt(q["tabla"], c["nombre"]), c["tipo_dato"] or "—", "No está en el catálogo",
                               _pii(dd, origen)])
    return res


def creadas_en_power_query(q: dict) -> dict:
    """Columnas que crea la propia consulta M (no vienen de la base): {nombre final: descripción}. Sigue los renombres.
    Incluye las columnas combinadas (Table.CombineColumns) y las que trae otra consulta al expandir una combinación."""
    cod = q["codigo"]
    creadas = {}
    for st in q["pasos"]:
        u = st.get("union") or {}
        if st["op"] == "Expansión" and u.get("nuevas"):
            otra = next((x["union"]["tabla"] for x in q["pasos"] if x["op"] == "Combinación" and x.get("union")
                         and x["union"].get("nueva") == u.get("columna")), u.get("columna"))
            for o, n in zip(u["originales"], u["nuevas"]):
                creadas[n] = f"Se crea en Power Query: viene de «{o}» de la consulta `{otra}` (paso {st['idx']} «{st['paso']}»)"
    for m in re.finditer(r'Table\.CombineColumns\s*\(.*?\}\s*,\s*Combiner\.\w+\([^)]*\)\s*,\s*"((?:[^"]|"")*)"', cod, re.S):
        creadas[m.group(1)] = "Se crea en Power Query: columnas combinadas"
    for m in re.finditer(r'Table\.DuplicateColumn\s*\(\s*[^,]+,\s*"((?:[^"]|"")*)"\s*,\s*"((?:[^"]|"")*)"', cod):
        creadas[m.group(2)] = f"Se crea en Power Query: copia de «{m.group(1)}»"
    for m in re.finditer(r'Table\.AddColumn\s*\(\s*[^,]+,\s*"((?:[^"]|"")*)"', cod):
        creadas[m.group(1)] = "Se crea en Power Query: columna agregada"
    for st in q["pasos"]:
        for viejo, nuevo in st["renombres"]:
            if viejo in creadas:
                creadas[nuevo] = creadas[viejo]  # se conservan los dos nombres: el de origen y el final
    return creadas


def _estructura_sql(f: dict, q: dict, sqls: list, cat: dict, dd, tablas: dict, a: dict) -> None:
    """R61 para una consulta SQL nativa: tablas que lee y, por cada columna que el tablero carga, en qué tabla leída
    está y con qué tipo real. Una columna que no está en ninguna tabla leída se calcula o renombra dentro del SQL."""
    f["sql"] = "\n\n".join(s for _, s in sqls)
    f["tablas_sql"] = []
    base = f["origen"].get("base")
    for s in sqls:
        for d in tablas_sql_detalle(s[1], base):
            if d["nombre"].lower() not in {x["nombre"].lower() for x in f["detalle_sql"]}:
                d["otra_base"] = bool(base and d["base"] and d["base"].lower() != base.lower())
                f["detalle_sql"].append(d)
            if d["clave"] not in f["tablas_sql"]:
                f["tablas_sql"].append(d["clave"])
    leidas = {x: cat.get(x) for x in f["tablas_sql"]}
    f["sin_catalogo"] = [d["nombre"] for d in f["detalle_sql"] if not leidas.get(d["clave"])]
    f["en_catalogo"] = any(leidas.values())
    nombre_de = {d["clave"]: d["nombre"] for d in f["detalle_sql"]}
    f["clave"] = ", ".join(f["tablas_sql"]) or "consulta SQL"
    por_col = defaultdict(list)  # clave de columna -> [(tabla leída, nombre, tipo real)]
    for x, e in leidas.items():
        for nombre, tipo in (e or {}).get("columnas", []):
            por_col[dd.clave_col(nombre)].append((x, nombre, tipo))
    t = tablas.get(q["tabla"], {"columnas": []})
    creadas = creadas_en_power_query(q)
    for c in t["columnas"]:
        if c["calculada"]:
            continue
        origen = a["col_rows"][(q["tabla"], c["nombre"])]["origen"]
        origen = origen if origen not in ("", "—") else c["nombre"]
        pii = _pii(dd, origen)
        tipo_mod = c["tipo_dato"] or "—"
        if c["nombre"] in creadas or origen in creadas:
            f["filas"].append(["—", "—", "—", ref_txt(q["tabla"], c["nombre"]), tipo_mod, creadas.get(c["nombre"]) or creadas[origen], pii])
            continue
        hallada = por_col.get(dd.clave_col(origen), [])
        if not hallada:
            resultado = ("No está en las tablas leídas: se calcula o renombra en el SQL" if f["en_catalogo"] and not f["sin_catalogo"]
                         else "No verificable: alguna tabla leída no está en el catálogo")
            f["filas"].append(["—", origen, "—", ref_txt(q["tabla"], c["nombre"]), tipo_mod, resultado, pii])
            continue
        x, nombre, tipo_real = hallada[0]
        fam_r, fam_m = dd.FAMILIA_M.get(dd.tipo_m_catalogo(tipo_real)), dd.FAMILIA_M.get(dd.tipo_m(tipo_mod))
        if fam_r and fam_m and fam_r != fam_m:
            resultado = f"Cambia de tipo: {fam_r} → {fam_m}"
            f["cambios"].append((origen, tipo_real, tipo_mod, c, f"{fam_r} → {fam_m}"))
        elif dd.tipo_m_catalogo(tipo_real) == "type number" and dd.tipo_m(tipo_mod) == "Int64.Type":
            resultado = "Cambia de tipo: decimal → entero"
            f["cambios"].append((origen, tipo_real, tipo_mod, c, "decimal → entero"))
        else:
            resultado = "Igual"
        if len(hallada) > 1:
            resultado += f" (también en {', '.join(nombre_de.get(h[0], h[0]) for h in hallada[1:])})"
        f["filas"].append([nombre_de.get(x, x), nombre, tipo_real, ref_txt(q["tabla"], c["nombre"]), tipo_mod, resultado, pii])


def comparaciones_imposibles(sql: str) -> list[tuple[str, str]]:
    """R67: comparaciones del SQL que no pueden filtrar como parecen, porque convierten el texto a minúsculas (o
    mayúsculas) y lo comparan con un literal en el caso contrario. Ej.: lower(canal) like '%MG%' nunca se cumple.
    Devuelve [(fragmento, efecto)] con efecto «nunca se cumple» o «siempre se cumple» (si la comparación es negada)."""
    s = re.sub(r"--[^\n]*|/\*.*?\*/", " ", sql, flags=re.S)
    out = []
    patron = r"\b(lower|upper|lcase|ucase)\s*\(\s*([^()]*?)\s*\)\s*(=|<>|!=|not\s+like|like)\s*'((?:[^']|'')*)'"
    for m in re.finditer(patron, s, flags=re.I):
        func, op, lit = m.group(1).lower(), re.sub(r"\s+", " ", m.group(3).lower()), m.group(4)
        letras = re.sub(r"[^A-Za-zÁÉÍÓÚÑáéíóúñ]", "", lit)
        a_minusculas = func in ("lower", "lcase")
        if letras and ((a_minusculas and letras != letras.lower()) or (not a_minusculas and letras != letras.upper())):
            efecto = "siempre se cumple" if op in ("<>", "!=", "not like") else "nunca se cumple"
            frag = re.sub(r"\s+", " ", m.group(0)).strip()
            if (frag, efecto) not in out:
                out.append((frag, efecto))
    return out


def tabla_embebida(codigo: str) -> dict | None:
    """R62: decodifica una tabla escrita a mano en Power Query (Binary.FromText en base64, con o sin compresión).
    Devuelve {"columnas", "filas"} o {"error"}; None si el código no tiene tabla embebida."""
    import base64  # noqa: PLC0415
    import gzip  # noqa: PLC0415
    import zlib  # noqa: PLC0415
    m = re.search(r'Binary\.FromText\(\s*"([^"]+)"', codigo)
    if not m:
        return None
    try:
        raw = base64.b64decode(m.group(1))
        if "Compression.Deflate" in codigo:
            raw = zlib.decompress(raw, -15)
        elif "Compression.GZip" in codigo:
            raw = gzip.decompress(raw)
        filas = json.loads(raw.decode("utf-8"))
    except Exception as e:  # noqa: BLE001
        return {"error": f"no se pudo decodificar ({type(e).__name__})"}
    cols = []
    tt = re.search(r"type\s+table\s*\[(.*?)\]\s*\)?\s*in\s+type", codigo, re.S) or re.search(r"type\s+table\s*\[(.*?)\]", codigo, re.S)
    if tt:
        cols = [x[2:-1].replace('""', '"') if x.startswith('#"') else x
                for x in re.findall(r'(#"(?:[^"]|"")*"|[^\s,=\[\]]+)\s*=', tt.group(1))]
    ancho = max((len(f) for f in filas), default=0)
    if len(cols) != ancho:
        cols = [f"Columna{i}" for i in range(1, ancho + 1)]
    return {"columnas": cols, "filas": filas}


# =============================================================================================
# Borrador
# =============================================================================================
def render(inv: dict, a: dict, args, census_id: str, fecha: str) -> str:
    bi = Path(inv["raiz"]).name
    R, M = inv.get("report_dir", "—"), inv.get("model_dir", "—")
    tablas = inv.get("tablas", [])
    reales = [t for t in tablas if not t["auto"]]
    autos = [t for t in tablas if t["auto"]]
    vis = inv.get("visuales", [])
    pages = inv.get("paginas", [])
    pname = {p["page_id"]: p["pagina"] for p in pages}
    vi = a["visual_info"]
    a["pname"] = pname
    L = []
    w = L.append

    # ---------------------------------------------------------------- 0 y encabezado
    w("# 0. Control obligatorio previo\n")
    w(f"- **Correo de quien realiza el CENSO:** {args.correo_ejecutor}")
    w(f"- **Correo del dueño/responsable del tablero:** {args.correo_dueno_tablero}\n")
    w("Ambos correos se registraron antes de leer el PBIP (R02).\n\n---\n")
    w(f"# Censo BI — {bi}\n")
    w("> Estado: [IA: valor de CAT-07 al cerrar el censo]\n>")
    w(f"> census_id: {census_id}\n>")
    w(f"> Fecha y hora de ejecución: {fecha}\n>")
    w(f"> Versión analizada: {args.version}\n>")
    w(f"> Huella del PBIP: {args.huella} ({args.huella_n} archivos)\n>")
    w(f"> Tipo de CENSO: {args.tipo}\n>")
    w(f"> Versión del ritual: {RITUAL}\n")
    w("Convenciones de todo el documento: los IDs son nativos y completos (CAT-15); `—` = no aplica o no disponible; "
      "las rutas de evidencia se indican una vez por tabla, relativas a la carpeta del BI. Cada dato aparece en un solo lugar; "
      "las demás secciones lo citan por su ID.\n\n---\n")

    # ---------------------------------------------------------------- 1
    w("# 1. Identificación\n")
    props = inv.get("propiedades", {})
    w(tabla(["Campo", "Valor"], [
        ["census_id", census_id], ["census_id del censo anterior", args.census_anterior or "No aplica"],
        ["Nombre BI", bi], ["Archivo .pbip", ", ".join(inv.get("pbip", [])) or "No encontrado"],
        ["Área", "[IA: área de negocio, con certeza Encontrado/Inferido]"],
        ["Tecnología", f"Power BI PBIP — reporte PBIR, modelo TMDL, compatibilityLevel {props.get('compatibilityLevel', '—')}"],
        ["Repositorio", "No identificado en el PBIP"], ["Ambiente", "No identificado en el PBIP"],
        ["Archivos de salida", f"`{bi} - censo.md`, `historial-censos.md`"],
    ]))

    # ---------------------------------------------------------------- 2
    w("# 2. Objetivo y alcance\n")
    w("## 2.1 Objetivo del BI\n\n[IA: 2–4 frases: qué entrega el tablero, a quién y con qué grano de dato. Indicar certeza. No afirmar lo que un vacío de la sección 16 declara desconocido: si no se sabe qué es un campo, no se le pone adjetivo. Ejemplo: no «valor facturado (ver V01)», sino «valor (`Tabla[Valor]`, definición pendiente: V01)».]\n")
    w("## 2.2 Pregunta central\n\n[IA: una frase que responda ¿qué información entrega este BI y para qué se usa?]\n")
    w("## 2.3 Alcance del censo\n")
    w("Lectura de solo lectura de todo el PBIP con `scripts/censo.py borrador`: modelo TMDL (tablas, columnas, medidas, relaciones, "
      "jerarquías, roles, particiones M), reporte PBIR (páginas, visuales, bindings, filtros, interacciones, bookmarks, botones, "
      "recursos y tema), contenido de las tablas embebidas y comparación de cada fuente con su estructura real en el catálogo "
      "de Athena (3.2). No incluye datos de las bases (filas), el servicio Power BI ni consumidores externos.\n")
    w("## 2.4 Fuentes inspeccionadas\n")
    w(tabla(["Elemento", "Ruta", "Objetos leídos"], [
        ["Tablas TMDL", f"{M}/definition/tables/", len(tablas)], ["Relaciones", f"{M}/definition/relationships.tmdl", len(inv.get("relaciones", []))],
        ["Roles", f"{M}/definition/roles/", len(inv.get("roles", []))], ["Páginas", f"{R}/definition/pages/", len(pages)],
        ["Visuales", f"{R}/definition/pages/*/visuals/", len(vis)], ["Bookmarks", f"{R}/definition/bookmarks/", len(inv.get("bookmarks", []))],
        ["Recursos", f"{R}/StaticResources/", len(inv.get("recursos", []))],
    ], num=("Objetos leídos",)))
    if inv.get("advertencias"):
        w("Advertencias de lectura: " + "; ".join(inv["advertencias"]) + "\n")

    # ---------------------------------------------------------------- 3
    w("# 3. Fuentes de datos y conexiones\n")
    w("Todas las tablas del modelo con su origen: bases de datos, tablas escritas a mano (embebidas), tablas calculadas y "
      "tablas de fecha automáticas. 3.2 compara cada base con su estructura real; 3.3 muestra el contenido de las tablas "
      "embebidas; 3.4 detalla las tablas de fecha automáticas; 3.5 inventaría el código desactivado (comentado), con sus "
      "conexiones (R61–R63).\n")
    w("## 3.1 Fuentes y conexiones\n")
    w(f"Evidencia: particiones en `{M}/definition/tables/<Tabla>.tmdl`.\n")
    rows = []
    compartidas = a.get("compartidas", [])
    n_tablas_m = len(a["consultas"])
    fid_compartida = {}  # nombre de la consulta compartida -> fuente_id (se numeran después de las tablas)
    for k, c in enumerate(compartidas, 1):
        fid_compartida[c["tabla"]] = f"F{n_tablas_m + k:02d}"

    def fila_origen(i, q, numero_4):
        """Tipo, conector, servidor/base/archivo y navegación de una consulta M, en palabras (ignora el código comentado)."""
        s0 = q["pasos"][0] if q["pasos"] else {}
        org = origen_m(q["codigo"])
        tipo = s0.get("op", "—")
        conn = org["conector"] or s0.get("funcion") or "—"
        donde = org["detalle"]
        nav = " / ".join(org["navegacion"]) or "—"
        usa = [n for n in fid_compartida if n in (q.get("referencias") or [])]
        if s0.get("op") == "Tabla embebida":
            e = tabla_embebida(q["codigo"]) or {}
            conn = ("Tabla embebida vacía (sin filas; 3.3)" if e.get("filas") == [] else "Tabla embebida (base64; contenido en 3.3)")
            tipo, donde = "Tabla embebida", "Escrita a mano en el PBIP"
        elif not org["conector"] and usa:
            tipo = "Combina consultas compartidas" if s0.get("funcion") == "Table.Combine" else "Usa consultas compartidas"
            conn = "Sin conector propio"
            donde = "Lee " + ", ".join(f"`{n}` ({fid_compartida[n]})" for n in usa)
        elif not org["conector"] and q["pasos"]:
            tipo, conn = "Calculada en Power Query", "Sin conector"
            donde = "No lee ninguna fuente: la consulta calcula su valor" + \
                (" (fecha y hora del momento de la actualización)" if "LocalNow" in q["codigo"] else "")
        elif sql_nativo(q["codigo"]):
            conn = f"{org['conector']} · consulta SQL nativa (4.{numero_4}; tablas que lee en 3.2)"
            bases = []
            for _, sql in sql_nativo(q["codigo"]):
                for d in tablas_sql_detalle(sql, org.get("base")):
                    if d["base"] and d["base"].lower() not in {b.lower() for b in bases}:
                        bases.append(d["base"])
            otras = [b for b in bases if not org.get("base") or b.lower() != org["base"].lower()]
            if otras:
                donde += " · el SQL lee además la base " + ", ".join(f"`{b}`" for b in otras) + " del mismo servidor"
        if usa and org["conector"]:
            donde += " · además usa " + ", ".join(f"`{n}` ({fid_compartida[n]})" for n in usa)
        return [f"F{i:02d}", q["tabla"], q["particion"], q["modo"], tipo, conn, donde, nav]

    for i, q in enumerate(a["consultas"], 1):
        rows.append(fila_origen(i, q, i))
    for t in reales:
        for p in t["particiones"]:
            if p["tipo"].startswith("calculated"):
                expr_t = p.get("source") or ""
                leidas = {x for x, _ in dax_refs(expr_t) if x} | set(re.findall(r"'((?:[^']|'')+)'", expr_t))
                sin_texto = re.sub(r'"(?:[^"]|"")*"', '""', expr_t)  # nombres de tabla sin comillas, fuera de textos
                leidas |= {x["tabla"] for x in tablas if re.fullmatch(r"\w+", x["tabla"])
                           and re.search(rf"(?<![\w'\[]){re.escape(x['tabla'])}(?![\w\]])", sin_texto)}
                origen = sorted((leidas & {x["tabla"] for x in tablas}) - {t["tabla"]})
                rows.append([f"F{len(rows) + 1:02d}", t["tabla"], p["nombre"], p["modo"], "Tabla calculada DAX", "Expresión DAX (6.1)",
                             "Calculada en el modelo", "Lee: " + ", ".join(origen) if origen else "—"])
    rel_fecha = {r["tabla_hacia"]: ref_txt(r["tabla_desde"], r["columna_desde"]) for r in inv.get("relaciones", [])}
    for t in autos:
        p = (t["particiones"] or [{}])[0]
        rows.append([f"F{len(rows) + 1:02d}", t["tabla"], p.get("nombre", "—"), p.get("modo", "import"),
                     "Tabla de fecha automática (Power BI)", "Calendario DAX (3.4)", "Generada por Power BI",
                     f"Fechas de {rel_fecha[t['tabla']]}" if t["tabla"] in rel_fecha else "Plantilla (sin relación)"])
    # las consultas compartidas van después de las tablas para no mover los fuente_id de las tablas (F01…)
    calc_y_auto = rows[n_tablas_m:]
    rows = rows[:n_tablas_m]
    for k, c in enumerate(compartidas, 1):
        fila = fila_origen(n_tablas_m + k, c, n_tablas_m + k)
        quien = c.get("tablas_finales") or []
        fila[2] = "—"
        fila[3] = "—"
        fila[4] = (f"Consulta compartida — la usa: {', '.join(quien)}" if quien else
                   "Consulta compartida sin uso — ninguna tabla la carga")
        rows.append(fila)
    for j, r in enumerate(calc_y_auto, len(rows) + 1):
        rows.append([f"F{j:02d}"] + r[1:])
    # el código comentado no es la fuente activa, pero no se pierde de vista: sus conexiones van al final (3.5)
    muerto = a["codigo_desactivado"] = codigo_desactivado(inv, a)
    for d in muerto:
        if d.get("conexion"):
            o = d["conexion"]
            d["fuente_id"] = f"F{len(rows) + 1:02d}"
            rows.append([d["fuente_id"], d["objeto"], d.get("particion", "—"), "—", "Fuente desactivada (código comentado, 3.5)",
                         o["conector"], o["detalle"], " / ".join(o["navegacion"]) or "—"])
    w(tabla(["fuente_id", "Tabla del modelo", "Partición", "Modo", "Tipo", "Conector", "Servidor, base o archivo", "Navegación"], rows))
    w("El código M completo de cada consulta está en la sección 4" +
      (f"; el de las consultas compartidas (expresiones de `expressions.tmdl`, sin tabla propia), en 4.{n_tablas_m + 1} "
       f"a 4.{n_tablas_m + len(compartidas)}" if compartidas else "") + ".\n")
    params = [p for p in inv.get("parametros", []) if p.get("es_parametro")]
    w("**Parámetros M:** " + ("; ".join(f"`{p['nombre']}` = `{cell(p['expr'])[:120]}`" for p in params) if params else
                               "ninguno.") + "\n")
    w("Credenciales: el PBIP no contiene credenciales; no se registran (R06). Frecuencia de actualización y propietario: ver sección 16.\n")

    w("## 3.2 Estructura real de las fuentes\n")
    er = a["estructura_real"] = estructura_real(inv, a)
    w(er["estado"] + "\n")
    if not er["fuentes"]:
        w("No aplica: ninguna tabla del modelo se carga desde una base de datos.\n")
    n_consulta = {q["tabla"]: i for i, q in enumerate(a["consultas"] + a.get("compartidas", []), 1)}
    for f in er["fuentes"]:
        org = f["origen"]
        w(f"### {f['tabla']}" + (" (consulta compartida)" if f["compartida"] else "") + "\n")
        if f["compartida"]:
            w(("La cargan: " + ", ".join(f"`{x}`" for x in f["usada_por"]) + ". " if f["usada_por"] else
               "**Sin uso:** ninguna tabla del modelo la carga; se describe para que la fuente quede identificada. ") +
              f"Código en 4.{n_consulta.get(f['tabla'], '?')}.\n")
        if f["sql"] is not None:
            if not f["tablas_sql"]:
                w(f"Consulta SQL nativa (texto completo en 4.{n_consulta.get(f['tabla'], '?')}): no se identificaron tablas con "
                  "esquema después de FROM o JOIN; su estructura real no se pudo comparar.\n")
                continue
            def _desc(d):
                e = er["catalogo"].get(d["clave"])
                donde = (f"base `{d['base']}`" + (", otra base del mismo servidor" if d.get("otra_base") else "")) if d["base"] else "sin base explícita"
                if e:
                    return f"`{d['nombre']}` ({donde}; {len(e['columnas'])} columnas en el catálogo de Athena)"
                return f"`{d['nombre']}` ({donde}; no está en el catálogo de Athena; {_txt_equivalentes(d.get('equivalentes'))})"
            cuenta = Counter(r[5].split(":")[0].split(" (")[0] for r in f["filas"])
            w(f"{org['detalle']}. Consulta SQL nativa (texto completo en 4.{n_consulta.get(f['tabla'], '?')}). "
              f"Lee {len(f['detalle_sql'])} tabla(s), cada una con su base: " +
              "; ".join(_desc(d) for d in f["detalle_sql"]) + "." +
              (" Cada columna que el tablero carga se busca en esas tablas. Resultado: " +
               ", ".join(f"{k} {v}" for k, v in cuenta.items()) + "." if f["filas"] else "") + "\n")
            if f["filas"]:
                w(tabla(["Tabla leída", "Columna en la base", "Tipo real", "Columna en el tablero", "Tipo en el tablero", "Resultado",
                         "Posible dato personal"], f["filas"]))
            continue
        if f["motor"] == "Flujo de datos de Power BI":
            w(f"Flujo de datos de Power BI: {org['detalle']}. El catálogo de Athena no incluye flujos de datos: su estructura "
              f"real no se pudo comparar; {_txt_equivalentes(f['equivalentes'])}. Las columnas que carga el tablero, con su "
              "tipo, están en la Matriz A (6.1).\n")
            continue
        if "columnas_archivo" in f:
            cols_a = f["columnas_archivo"]
            w(f"{f['motor']}: {org['detalle']}. Un archivo no tiene catálogo: su estructura es la que fija la propia consulta" +
              (f" en el cambio de tipo (4.{n_consulta.get(f['tabla'], '?')}): {len(cols_a)} columnas — " +
               ", ".join(f"`{c}`" for c in cols_a) + "." if cols_a else ".") +
              " Posible dato personal (por el nombre): " +
              (", ".join(c for c in cols_a if _pii(_modulo_diccionario(), c) != "—") or "ninguno") + ".\n")
            continue
        if not f["clave"]:
            w(f"Fuente {f['motor']} ({org['detalle']}): no está en el alcance del catálogo de Athena; su estructura real no se "
              "pudo comparar.\n")
            continue
        if not f["en_catalogo"]:
            w(f"`{f['clave']}` no está en el catálogo de Athena (fuente aún no migrada o catálogo desactualizado): su estructura "
              "real no se pudo comparar (ver sección 16).\n")
            continue
        cuenta = Counter(r[4].split(":")[0].split(" en el paso")[0] for r in f["filas"])
        w(f"`{f['clave']}`: {sum(1 for r in f['filas'] if r[1] != '—')} columnas en la base. Resultado: " +
          ", ".join(f"{k} {v}" for k, v in cuenta.items()) + "." +
          (" La consulta combina varios orígenes: la comparación es solo orientativa." if f["compuesto"] else "") + "\n")
        w(tabla(["Columna en la base", "Tipo real", "Columna en el tablero", "Tipo en el tablero", "Resultado", "Posible dato personal"],
                f["filas"]))

    w("## 3.3 Contenido de las tablas embebidas\n")
    emb = [(q, tabla_embebida(q["codigo"])) for q in a["consultas"] + a.get("compartidas", [])]
    emb = [(q, e) for q, e in emb if e is not None]
    if not emb:
        w("No aplica: el modelo no tiene tablas escritas a mano en Power Query.\n")
    for q, e in emb:
        w(f"### {q['tabla']}" + (" (consulta compartida)" if q.get("compartida") else "") + "\n")
        if q.get("compartida"):
            w(("La usa: " + ", ".join(f"`{x}`" for x in q.get("tablas_finales", [])) if q.get("tablas_finales") else
               "Sin uso: ninguna tabla la carga") + ".\n")
        if "error" in e:
            w(f"El contenido está en `{q['ruta']}` pero {e['error']}; se revisa abriendo la tabla en Power BI Desktop.\n")
            continue
        n = len(e["filas"])
        if n == 0:  # tabla «Especificar datos» sin filas: en la práctica, un contenedor de medidas
            nmed = next((len(x["medidas"]) for x in tablas if x["tabla"] == q["tabla"]), 0)
            w(f"Evidencia: `{q['ruta']}`. Tabla vacía (0 filas): no tiene contenido que validar." +
              (f" El modelo la usa para agrupar {nmed} medida(s) (sección 7)." if nmed else "") + "\n")
            continue
        dd = _modulo_diccionario()
        pii = [c for c in e["columnas"] if dd and _pii(dd, c) != "—"]
        w(f"Evidencia: `{q['ruta']}` (literal en base64 de la sección 4). {n} filas, {len(e['columnas'])} columnas." +
          (f" Posible dato personal (por el nombre): {', '.join(pii)}." if pii else "") +
          (f" Se muestran las primeras {MAX_FILAS_EMBEBIDA}." if n > MAX_FILAS_EMBEBIDA else "") +
          " Es parte de la lógica del tablero: el dueño valida que la lista esté completa y vigente.\n")
        w(tabla(["#"] + e["columnas"], [[i] + list(r) + ["—"] * (len(e["columnas"]) - len(r))
                                        for i, r in enumerate(e["filas"][:MAX_FILAS_EMBEBIDA], 1)], num=("#",)))

    w("## 3.4 Tablas de fecha automáticas\n")
    if not autos:
        w("No aplica: el modelo no tiene tablas de fecha automáticas.\n")
    else:
        w("Las crea Power BI por cada columna de fecha cuando la inteligencia de tiempo automática está activa (5.4); no vienen de "
          "una base. Cada una cubre los años completos entre la fecha mínima y la máxima de su columna de origen. Columnas e IDs en 6.2.\n")
        arows = []
        for t in autos:
            p = (t["particiones"] or [{}])[0]
            expr = re.sub(r"\s+", " ", p.get("source") or "").strip()
            estados = Counter(a["col_rows"][(t["tabla"], c["nombre"])]["estado"] for c in t["columnas"])
            arows.append([t["tabla"], rel_fecha.get(t["tabla"], "Plantilla (sin relación)"), f"`{expr}`" if expr else "—",
                          len(t["columnas"]), ", ".join(f"{k} {v}" for k, v in estados.items())])
        w(tabla(["Tabla", "Columna de fecha que la origina", "Rango (expresión DAX)", "Columnas", "Estado de uso de sus columnas"],
                arows, num=("Columnas",)))

    # ---------------------------------------------------------------- 4
    w("## 3.5 Código desactivado (comentado)\n")
    if not muerto:
        w("No aplica: el modelo no tiene código comentado en Power Query ni en DAX.\n")
    else:
        notas = a.get("notas_comentario", 0)
        bloques = muerto
        w("Código que está en el PBIP pero no se ejecuta porque está comentado (`/* … */`, `//` o `--`). No es la fuente ni la "
          "lógica activa del tablero, pero se inventaría: muestra conexiones, filtros y cálculos que existieron o que alguien "
          "dejó como referencia. Las conexiones desactivadas también figuran en 3.1. El código completo, con sus comentarios, "
          "está en la sección indicada en «Dónde ver»." +
          (f" Los comentarios que son notas en lenguaje natural ({notas}) no se listan." if notas else "") + "\n")
        w(tabla(["#", "Objeto", "Lenguaje", "Qué es", "Línea", "Inicio del código", "Dónde ver"],
                [[i, d["objeto"], d["lenguaje"], d["que"], d["linea"], d["inicio"], d["donde"]] for i, d in enumerate(bloques, 1)],
                num=("#", "Línea")))

    w("# 4. Transformaciones (Power Query/M)\n")
    w("El código M completo de cada consulta está aquí una sola vez. Los renombres y tipos finales por columna están en la Matriz A "
      "(columnas «Nombre en origen» y «Tipo»), no se repiten en la tabla de pasos.\n")
    for i, q in enumerate(a["consultas"] + a.get("compartidas", []), 1):
        if q.get("compartida"):
            quien = q.get("tablas_finales") or []
            w(f"## 4.{i} {q['tabla']} (expresión compartida `{q['tabla']}`, {len(q['pasos'])} pasos)\n")
            w("Consulta compartida sin tabla propia. " + ("La cargan: " + ", ".join(f"`{x}`" for x in quien) + "." if quien else
                                                          "**Sin uso:** ninguna tabla la carga.") + "\n")
        else:
            w(f"## 4.{i} {q['tabla']} (partición `{q['particion']}`, {len(q['pasos'])} pasos)\n")
        w(f"Evidencia: `{q['ruta']}`.\n")
        sqls = sql_nativo(q["codigo"])
        codigo_m = q["codigo"]
        for k, (lit, sql) in enumerate(sqls, 1):  # R19: el SQL se muestra una vez, legible, debajo del código M
            ref = "«Consulta SQL»" if len(sqls) == 1 else f"«Consulta SQL {k}»"
            codigo_m = codigo_m.replace(lit, f'"[[SQL de {len(sql)} caracteres: ver {ref} debajo]]"', 1)
        w(code("m", elide_long_literals(codigo_m, q["ruta"])))
        for k, (lit, sql) in enumerate(sqls, 1):
            w(("Consulta SQL" if len(sqls) == 1 else f"Consulta SQL {k}") + " (texto completo de la consulta nativa):\n")
            w(code("sql", sql.strip()))
        prow = []
        for st in q["pasos"]:
            if st["renombres"]:
                af = f"{len(st['renombres'])} renombre(s)"
            elif st["tipos"]:
                af = f"{len(st['tipos'])} cambio(s) de tipo: " + ", ".join(c for c, _ in st["tipos"]) if len(st["tipos"]) <= 3 else \
                    f"{len(st['tipos'])} cambios de tipo"
            elif st["eliminadas"]:
                af = "Elimina: " + ", ".join(st["eliminadas"])
            else:
                af = ", ".join(st["afecta"]) or "—"
            prow.append([st["idx"], st["paso"], st["op"], af])
        w(tabla(["#", "Paso", "Operación", "Columnas afectadas"], prow, num=("#",)))

    # ---------------------------------------------------------------- 5
    w("# 5. Modelo de datos\n")
    w("## 5.1 Tablas\n")
    w(f"Evidencia: `{M}/definition/tables/<Tabla>.tmdl`.\n")
    rows = []
    for t in reales:
        rol = "Calculada DAX" if any(p["tipo"].startswith("calculated") for p in t["particiones"]) else \
            ("Solo medidas" if not t["columnas"] and t["medidas"] else "Importada (M)" if t["particiones"] else "—")
        rows.append([t["table_id"], t["tabla"], rol, "Oculta" if t["oculta"] else "Visible", len(t["columnas"]), len(t["medidas"]),
                     ", ".join(f"{p['nombre']} ({p['modo']})" for p in t["particiones"]) or "—"])
    w(tabla(["table_id", "Tabla", "Origen", "Visibilidad", "Columnas", "Medidas", "Particiones (modo)"], rows, num=("Columnas", "Medidas")))
    if autos:
        w(f"Además, {len(autos)} tablas de fecha automáticas (inventario en 6.2).\n")
    w("[IA: indicar en una lista corta el rol (hechos, dimensión, auxiliar) y la granularidad de cada tabla de la 5.1. No llamar "
      "«sin uso» a una tabla que tiene una fila H-A de tabla puente: decir que conecta otras tablas. Si dos tablas leen la misma "
      "fuente (fila H-A «misma fuente»), decirlo. Si una tabla anexa filas de otra consulta (R68), no afirmar que esas filas llegan "
      "al modelo cuando una fila H-A dice que un filtro puede dejarlas fuera.]\n")
    w("## 5.2 Relaciones\n")
    w(f"Evidencia: `{M}/definition/relationships.tmdl`.\n")
    w(tabla(["relationship_id", "Desde", "Hacia", "Cardinalidad", "Filtro", "Activa", "joinOnDateBehavior"],
            [[r["relationship_id"], ref_txt(r["tabla_desde"], r["columna_desde"]), ref_txt(r["tabla_hacia"], r["columna_hacia"]),
              f"{r['card_desde']}:{r['card_hacia']}", r["filtro"], r["activa"], r["join_fecha"]] for r in inv.get("relaciones", [])]))
    w("## 5.3 Jerarquías y ordenamiento\n")
    hrows = [[h["hierarchy_id"], t["tabla"], h["nombre"], " > ".join(f"{lv} ({c})" for lv, c in h["niveles"])] for t in reales for h in t["jerarquias"]]
    w(tabla(["hierarchy_id", "Tabla", "Jerarquía", "Niveles (columna)"], hrows))
    srt = [[ref_txt(t["tabla"], c["nombre"]), c["sort_by"]] for t in reales for c in t["columnas"] if c.get("sort_by")]
    w("Ordenamiento (`sortByColumn`): " + ("; ".join(f"{x} por {y}" for x, y in srt) if srt else "ninguno.") +
      (f" Las {len(autos)} tablas automáticas tienen su jerarquía de fechas propia." if autos else "") + "\n")
    w("## 5.4 Propiedades del modelo\n")
    w(tabla(["Propiedad", "Valor"], [[k, v] for k, v in props.items()]))
    w("## 5.5 Seguridad\n")
    rr = [[r["rol"], r["permiso"], tbl, expr or "Sin expresión"] for r in inv.get("roles", []) for tbl, expr in (r["filtros"] or [("—", "Sin reglas RLS")])]
    w(tabla(["Rol", "Permiso", "Tabla", "Expresión RLS"], rr) if rr else "No aplica: el modelo no tiene roles.\n")

    # ---------------------------------------------------------------- 6
    w("# 6. Columnas\n")
    has_sql = bool(a["native_sql"])
    has_sec = a["has_roles"]
    cls = OBLIGATORIAS + (["SQL"] if has_sql else []) + (["SEC"] if has_sec else [])
    w("Clases de dependencia (CAT-03): V visuales · F filtros y segmentaciones · D DAX · M relaciones, jerarquías y ordenamiento · "
      "PQ pasos de Power Query · BK bookmarks" + (" · SQL consulta nativa" if has_sql else "") + (" · SEC seguridad" if has_sec else "") + ".")
    w("Valor de cada celda (CAT-04): número = referencias encontradas · `0` = no encontrada en el alcance revisado · `NA` = no aplica · "
      "`NV` = no verificable · `P` = pendiente." + ("" if has_sql else " SQL: no aplica (no hay consulta nativa en el PBIP).") +
      ("" if has_sec else " SEC: no aplica (sin roles).") + " El detalle de cada referencia está en su sección de origen "
      "(V → 9, F → 11, D → 6.1 expresiones y 7, M → 5, BK → 12).\n")
    w("## 6.1 Matriz A — columnas por tabla\n")
    for t in reales:
        w(f"### {t['tabla']} ({len(t['columnas'])} columnas)\n")
        w(f"Evidencia: `{t['ruta']}`.\n")
        rows = []
        for c in t["columnas"]:
            r = a["col_rows"][(t["tabla"], c["nombre"])]
            clase = "Calculada DAX" if c["calculada"] else "Origen"
            rows.append([c["column_id"], c["nombre"], r["origen"] if not c["calculada"] else "—", c["tipo_dato"] or "—", clase,
                         "Oculta" if c["oculta"] else "Visible"] + [r["clases"][k] for k in cls] + [r["estado"], r["nota"]])
        w(tabla(["column_id", "Columna", "Nombre en origen", "Tipo", "Clase", "Visibilidad"] + cls + ["Estado de uso", "Nota"], rows))
        for p in t["particiones"]:  # R66: la fórmula de una tabla calculada es su origen; se muestra completa, una vez
            if p["tipo"].startswith("calculated") and (p.get("source") or "").strip():
                w(f"Expresión de la tabla calculada {t['tabla']} (partición `{p['nombre']}`):\n")
                w(code("dax", p["source"].strip()))
        calc = [c for c in t["columnas"] if c["calculada"]]
        if calc:
            w(f"Expresiones de columnas calculadas de {t['tabla']}:\n")
            w(code("dax", "\n\n".join(f"-- {c['nombre']}\n{c['expr']}" for c in calc)))
    if autos:
        w("## 6.2 Tablas de fecha automáticas\n")
        w("Las genera Power BI por la inteligencia de tiempo automática; tienen la misma estructura. Se listan sus IDs completos por columna.\n")
        rel_by_tab = {r["tabla_hacia"]: ref_txt(r["tabla_desde"], r["columna_desde"]) for r in inv.get("relaciones", [])}
        rows = []
        for t in autos:
            estados = Counter(a["col_rows"][(t["tabla"], c["nombre"])]["estado"] for c in t["columnas"])
            rows.append([t["table_id"], t["tabla"], rel_by_tab.get(t["tabla"], "Plantilla (sin relación)"), len(t["columnas"]),
                         "; ".join(f"{c['nombre']}={c['column_id']}" for c in t["columnas"]),
                         ", ".join(f"{k} {v}" for k, v in estados.items())])
        w(tabla(["table_id", "Tabla", "Origen (relación)", "Columnas", "column_id por columna", "Estado de uso"], rows, num=("Columnas",)))

    # ---------------------------------------------------------------- 7
    w("# 7. Medidas\n")
    w(f"Evidencia: `{M}/definition/tables/<Tabla>.tmdl`. Las expresiones completas están en el bloque de código al final de la sección.\n")
    rows = []
    allm = [(t, m) for t in tablas for m in t["medidas"]]
    for t, m in allm:
        r = a["meas_rows"][(t["tabla"], m["nombre"])]
        rows.append([m["measure_id"], m["nombre"], t["tabla"], m["formato"] or "—", ", ".join(r["usa"]) or "—", r["V"], r["F"], r["BK"], r["D"],
                     r["estado"], r["nota"]])
    w(tabla(["measure_id", "Medida", "Tabla", "Formato", "Usa", "V", "F", "BK", "D", "Estado de uso", "Nota"], rows))
    if allm:
        w(code("dax", "\n\n".join(f"-- {t['tabla']}[{m['nombre']}]\n{m['expr'] or '(sin expresión)'}" for t, m in allm)))

    # ---------------------------------------------------------------- utilidades de nombres
    def vn(vid, pid=None):
        """«visual_id · nombre» para que el visual se identifique sin abrir el PBIP."""
        v = a["by_vid"].get(vid)
        if v is None:
            return f"{vid} · no existe en el PBIP"
        return f"{vid} · {vi[(v['page_id'], vid)]['nombre']}"

    def pn(pid):
        if pid in (None, "—"):
            return "—"
        return f"{pid} · {pname[pid]}" if pid in pname else f"{pid} · no existe en el PBIP"

    bks = inv.get("bookmarks", [])
    bname = {b["bookmark_id"]: b["nombre"] for b in bks}

    def bn(bid):
        if not bid:
            return "—"
        return f"{bid} · {bname[bid]}" if bid in bname else f"{bid} · no existe en el PBIP"

    # ---------------------------------------------------------------- 8
    w("# 8. Páginas\n")
    w(f"Evidencia: `{R}/definition/pages/<page_id>/page.json`.\n")
    w(tabla(["page_id", "Página", "Orden", "Visibilidad", "Tamaño", "Ajuste", "Fondo", "Tipo", "Visuales"],
            [[p["page_id"], p["pagina"], p["orden"], p["visibilidad"], f"{p['ancho']}×{p['alto']}", p["display"], p["fondo"], p["tipo"],
              p["total_visuales"]] for p in sorted(pages, key=lambda x: x["orden"] or 99)], num=("Orden", "Visuales")))
    if a["phantom_pages"]:
        w("**Páginas referenciadas que no existen:**\n")
        w(tabla(["page_id", "Bookmarks que la usan", "Botones que navegan a ella"],
                [[k, "; ".join(bn(b) for b in v["bookmarks"]) or "—", "; ".join(vn(x) for x in v["botones"]) or "—"]
                 for k, v in a["phantom_pages"].items()]))

    # ---------------------------------------------------------------- 9
    w("# 9. Visuales\n")
    w(f"Evidencia: `{R}/definition/pages/<page_id>/visuals/<visual_id>/visual.json`. Posición y tamaño en píxeles enteros del lienzo.\n")
    w("Por cada página hay dos tablas: la primera dice **qué es y dónde está** cada visual (una fila por visual); la segunda, "
      "**qué datos usa** (una fila por campo). Clases: «Con binding válido» = muestra datos y todos sus campos existen; «Decorativo» = "
      "imagen, forma o texto sin datos; «Botón/acción»; «Referencia rota» = algún campo de datos apunta a una entidad que no existe, "
      "por lo que el visual no puede dibujarse. Un «Formato huérfano» es una regla de formato (colores por categoría, formato "
      "condicional) que apunta a una entidad inexistente: no impide que el visual funcione y no lo convierte en referencia rota.\n")
    resumen = []
    for i, p in enumerate(sorted(pages, key=lambda x: x["orden"] or 99), 1):
        pv = [v for v in vis if v["page_id"] == p["page_id"]]
        w(f"## 9.{i} {p['pagina']} (`{p['page_id']}`) — {len(pv)} visuales\n")
        w(tabla(["visual_id", "Nombre", "Tipo", "Oculto", "x", "y", "Ancho", "Alto", "z", "Grupo", "Clase", "Formato huérfano", "Estado de uso"],
                [[v["visual_id"], vi[(p["page_id"], v["visual_id"])]["nombre"], v["tipo"], v["oculto"], v["x"], v["y"], v["ancho"],
                  v["alto"], v["z"], v["grupo"], vi[(p["page_id"], v["visual_id"])]["clase"],
                  vi[(p["page_id"], v["visual_id"])]["formato_huerfano"], vi[(p["page_id"], v["visual_id"])]["estado"]]
                 for v in pv], num=("x", "y", "Ancho", "Alto", "z")))
        brow = []
        for v in pv:
            nm = vi[(p["page_id"], v["visual_id"])]["nombre"]
            for b in v["bindings"]:
                brow.append([v["visual_id"], nm, b["rol"], ref_txt(b["tabla"], b["campo"]), b["agregacion"], b.get("estado_ref", "—")])
            for kind, ent, prop, agg, est in v.get("otros_ref", []):
                brow.append([v["visual_id"], nm, "Formato/propiedad", ref_txt(ent, prop), agg or "—", est])
        w(f"Bindings de {p['pagina']} ({len(brow)}):\n")
        w(tabla(["visual_id", "Visual", "Rol", "Campo", "Agregación", "Referencia"], brow))
        c = Counter(vi[(p["page_id"], v["visual_id"])]["clase"] for v in pv)
        fh = sum(1 for v in pv if vi[(p["page_id"], v["visual_id"])]["formato_huerfano"])
        resumen.append([p["page_id"], p["pagina"], p["total_visuales"], len(pv), c["Con binding válido"], c["Decorativo"], c["Botón/acción"],
                        c["Referencia rota"], sum(c.values()), fh])
    w(f"## 9.{len(pages) + 1} Conciliación por página\n")
    tot = [sum(r[k] for r in resumen) for k in range(2, 10)]
    w(tabla(["page_id", "Página", "visual.json en PBIP", "Fichas", "Con binding válido", "Decorativos", "Botones/acciones", "Con referencia rota",
             "Suma", "Con formato huérfano (informativo)"], resumen + [["Total", "—"] + tot],
            num=("visual.json en PBIP", "Fichas", "Con binding válido", "Decorativos", "Botones/acciones", "Con referencia rota", "Suma",
                 "Con formato huérfano (informativo)")))
    w("La columna «Suma» debe ser igual a «visual.json en PBIP». «Con formato huérfano» no suma: esos visuales ya están contados en su clase.\n")

    # ---------------------------------------------------------------- 10
    w("# 10. KPIs\n")
    w("Se listan los visuales de tipo tarjeta o indicador con lo que calculan realmente. En «Calcula», `Count` es el recuento de "
      "valores distintos (opción «Recuento (distintivo)» de Power BI) y `CountNonNull`, el recuento de valores no vacíos (opción "
      "«Recuento»: cuenta filas, con repetidos). Las tarjetas cuyo título promete un promedio, valores distintos o una vigencia que "
      "el cálculo no hace tienen su fila al inicio de la sección 16 (R65).\n")
    w("[IA: completar la columna «Interpretación funcional» según lo que calcula cada tarjeta (ver la equivalencia de `Count` y "
      "`CountNonNull` arriba). Seguir cada columna que la medida suma o cuenta hasta su origen (Matriz A, 3.2 y 4): si solo la "
      "traen las filas anexadas de otra consulta o una tabla escrita a mano (fila H-A de R68), decirlo y citar esa fila; no "
      "atribuirla a la fuente principal de la tabla. Si el título no coincide con lo calculado y no lo cubre ya una fila H-A, "
      "registrarlo en la sección 16.]\n")
    rows = []
    for v in vis:
        if v["tipo"] in TARJETAS:
            calc = "; ".join((f"{b['agregacion']}({ref_txt(b['tabla'], b['campo'])})" if b["agregacion"] not in ("—",) else f"[{b['campo']}]")
                             for b in v["bindings"]) or "—"
            rows.append([pname.get(v["page_id"]), v["visual_id"], vi[(v["page_id"], v["visual_id"])]["nombre"], calc, v["oculto"], "—"])
    w(tabla(["Página", "visual_id", "Título", "Calcula", "Oculto", "Interpretación funcional"], rows))

    # ---------------------------------------------------------------- 11
    w("# 11. Filtros, segmentaciones e interacciones\n")
    flt = inv.get("filtros", [])
    w(f"## 11.1 Filtros ({len(flt)})\n")
    w("Evidencia: `filterConfig` de `report.json` (Informe), `page.json` (Página) y `visual.json` (Visual).\n")
    w(tabla(["filter_id", "Ámbito", "Página", "Visual", "Campo", "Tipo", "Condición", "Oculto", "Bloqueado", "Invertido"],
            [[f["filter_id"], f["ambito"], pn(f["page_id"]), vn(f["visual_id"]) if f["visual_id"] not in ("—", None) else "—",
              ref_txt(f["tabla"], f["campo"]), f["tipo"], f["condicion"], f["oculto"], f["bloqueado"], f["invertido"]] for f in flt]))
    sl = [v for v in vis if (v["tipo"] or "").lower().startswith("slicer")]
    w(f"## 11.2 Segmentaciones ({len(sl)})\n")
    w(tabla(["visual_id", "Segmentación", "Página", "Modo", "Selección única", "Grupo de sincronización"],
            [[v["visual_id"], vi[(v["page_id"], v["visual_id"])]["nombre"], pn(v["page_id"]), v["slicer_modo"] or "—",
              v["slicer_unico"] if v["slicer_unico"] is not None else "—", v["sync"] or "—"] for v in sl]))
    it = inv.get("interacciones", [])
    w(f"## 11.3 Interacciones ({len(it)})\n")
    w("Evidencia: `visualInteractions` de cada `page.json`.\n")
    w(tabla(["Página", "Visual origen", "Visual destino", "Tipo"], [[pn(x["page_id"]), vn(x["origen"]), vn(x["destino"]), x["tipo"]] for x in it]))

    # ---------------------------------------------------------------- 12
    w("# 12. Bookmarks, botones y navegación\n")
    w(f"Evidencia: `{R}/definition/bookmarks/<bookmark_id>.bookmark.json`.\n")
    w(f"## 12.1 Bookmarks ({len(bks)})\n")
    opts = Counter(b["opciones"] for b in bks)
    comun = opts.most_common(1)[0][0] if opts else "—"
    w(f"Opciones comunes a la mayoría de los bookmarks: `{comun}`. Solo se indican en la tabla las que difieren.\n")
    w("«Targets» son los visuales a los que se aplica el bookmark (`targetVisualNames`). Un target puede **existir** en el PBIP y aun así "
      "**no funcionar** (referencia rota de datos). El estado del bookmark considera ambas cosas.\n")
    w(tabla(["bookmark_id", "Nombre", "Página", "Opciones distintas", "Targets: total / existen / funcionan", "Invocado por", "Estado de uso", "Motivo"],
            [[b["bookmark_id"], b["nombre"], pn(b["seccion"]), b["opciones"] if b["opciones"] != comun else "—",
              f"{len(b['targets_detalle'])} / {sum(d['existe'] for d in b['targets_detalle'])} / {sum(d['funciona'] for d in b['targets_detalle'])}",
              "; ".join(vn(x) for x in b["invocado_por"]) or "—", b["estado"], b["motivo"]] for b in bks]))
    w("## 12.2 Detalle de cada bookmark\n")
    w("Una fila por bookmark y efecto. «Se aplica» = lo que realmente pasa al activar el bookmark. «Guardado sin efecto» = estados que "
      "Power BI guardó al crear el bookmark (foto de toda la página) pero que no se aplican porque el bookmark solo actúa sobre sus "
      "targets (`applyOnlyToTargetVisuals`). Cada visual se lista como `visual_id · nombre · funciona/roto`.\n")

    def vfun(vid):
        v = a["by_vid"].get(vid)
        if v is None:
            return f"{vid} · no existe en el PBIP"
        info = vi[(v["page_id"], vid)]
        return f"{vid} · {info['nombre']} · {'roto' if info['rota'] else 'funciona'}"

    drow = []
    for b in bks:
        tgt = b["targets_detalle"]
        if tgt:
            for efecto in ("Muestra", "Oculta", "Sin estado guardado"):
                ids = [d["id"] for d in tgt if d["existe"] and d["efecto"] == efecto]
                if ids:
                    drow.append([b["bookmark_id"], b["nombre"], pn(b["seccion"]), f"Se aplica: {efecto.lower()}", len(ids), "; ".join(vfun(x) for x in ids)])
            miss = [d["id"] for d in tgt if not d["existe"]]
            if miss:
                drow.append([b["bookmark_id"], b["nombre"], pn(b["seccion"]), "Target inexistente", len(miss), "; ".join(f"{x} · no existe en el PBIP" for x in miss)])
        else:
            for efecto in ("Muestra", "Oculta"):
                ids = [x for x, st in b["estados_aplicados"].items() if st == efecto]
                if ids:
                    drow.append([b["bookmark_id"], b["nombre"], pn(b["seccion"]), f"Se aplica (toda la página): {efecto.lower()}", len(ids),
                                 "; ".join(vfun(x) for x in ids)])
        if b["estados_sin_efecto"]:
            drow.append([b["bookmark_id"], b["nombre"], pn(b["seccion"]), "Guardado sin efecto", len(b["estados_sin_efecto"]),
                         "Detalle por visual en 12.3"])
    w(tabla(["bookmark_id", "Bookmark", "Página", "Efecto", "Cantidad", "Visuales (visual_id · nombre · estado)"], drow, num=("Cantidad",)))
    w("## 12.3 Estados guardados sin efecto\n")
    w("Matriz por página: una fila por visual y una columna por bookmark. `O` = guardado oculto, `V` = guardado visible, `·` = sin estado "
      "guardado en ese bookmark. Son estados que Power BI guardó en la foto de la página pero que no se aplican porque el bookmark "
      "solo actúa sobre sus targets (12.2). Se mapean para que un cambio futuro sobre el bookmark (por ejemplo, quitar "
      "`applyOnlyToTargetVisuals`) conozca su efecto.\n")
    by_sec = defaultdict(list)
    for b in bks:
        if b["estados_sin_efecto"]:
            by_sec[b["seccion"]].append(b)
    if not by_sec:
        w("Ninguno.\n")
    for sec, bl in by_sec.items():
        vids = sorted({x for b in bl for x in b["estados_sin_efecto"]}, key=lambda x: (x not in a["by_vid"], vfun(x).split(" · ")[1] if x in a["by_vid"] else x))
        w(f"### {pn(sec)}\n")
        w("Columnas: " + "; ".join(f"**B{i}** = {bn(b['bookmark_id'])}" for i, b in enumerate(bl, 1)) + ".\n")
        mrows = []
        for x in vids:
            mrows.append([vfun(x)] + [("O" if b["estados_guardados"].get(x) == "Oculta" else "V") if x in b["estados_sin_efecto"] else "·"
                                      for b in bl])
        w(tabla(["Visual (visual_id · nombre · estado)"] + [f"B{i}" for i in range(1, len(bl) + 1)], mrows))
    w("## 12.4 Botones y acciones\n")
    btn = [(v, ac) for v, ac in ((v, ac) for v in vis for ac in v["acciones"]) if ac.get("type")]

    def destino(ac):
        d = ac.get("navigationSection") or ac.get("drillthroughSection")
        if d:
            return pn(d)
        return ac.get("webUrl") or "—"
    w(tabla(["Botón (visual_id · nombre)", "Página", "Acción", "Destino", "Bookmark asociado"],
            [[vn(v["visual_id"]), pn(v["page_id"]), ac.get("type"), destino(ac), bn(ac.get("bookmark"))] for v, ac in btn]))
    w("## 12.5 Tooltips y drillthrough\n")
    tt = [p for p in pages if p["tipo"] in ("Tooltip", "Drillthrough")]
    w(tabla(["page_id", "Página", "Tipo"], [[p["page_id"], p["pagina"], p["tipo"]] for p in tt]) if tt else "No encontrado: ninguna página es de tipo Tooltip o Drillthrough.\n")
    w("El efecto real al activar cada bookmark o botón no se ve en los archivos; se declara en 17.1.\n")

    # ---------------------------------------------------------------- 13
    w("# 13. Recursos, tema y presentación\n")
    w("Sección de estética: archivos gráficos, dónde está ubicado cada elemento visual de diseño (banners, logos, formas, textos) y el tema.\n")
    rec = inv.get("recursos", [])
    w(f"## 13.1 Archivos de recursos ({len(rec)})\n")
    w(f"Rutas relativas a la carpeta del BI (`{inv['raiz'].replace(chr(92), '/')}`).\n")
    w(tabla(["resource_id", "Tipo", "Ruta del archivo", "Peso (bytes)", "Tamaño original (px)", "Usos", "Estado de uso"],
            [[r["resource_id"], r.get("tipo") or "—", r.get("ruta"), r.get("peso"), f"{r['ancho']}×{r['alto']}" if r.get("ancho") else "—",
              len(r.get("usado_por", [])), r.get("estado")] for r in rec], num=("Peso (bytes)", "Usos")))
    w("## 13.2 Ubicación de los elementos de diseño por página\n")
    w("Incluye todo lo que está dentro de un banner (también tarjetas y segmentaciones, porque forman parte de su composición) y, fuera "
      "del banner, las imágenes, formas, textos y botones. Un banner es una forma que ocupa al menos el 80 % del ancho de la página; "
      "pertenecen a él los elementos que quedan dentro de su franja vertical. Tamaño colocado frente al original indica la escala de "
      "cada imagen.\n")
    rec_by = {r["resource_id"]: r for r in rec}
    for p in sorted(pages, key=lambda x: x["orden"] or 99):
        pv = [v for v in vis if v["page_id"] == p["page_id"]]
        W = p["ancho"] or 1280
        bands = sorted([v for v in pv if v["tipo"] in ("shape", "basicShape") and (v["ancho"] or 0) >= 0.8 * W and not v["oculto"]],
                       key=lambda v: v["y"] or 0)
        rows = []
        usados = set()
        for k, bnd in enumerate(bands, 1):
            y0, y1 = (bnd["y"] or 0), (bnd["y"] or 0) + (bnd["alto"] or 0)
            zona = "Banner superior" if k == 1 and y0 <= 0.1 * (p["alto"] or 720) else f"Banner {k}"
            dentro = [v for v in pv if (v["y"] or 0) >= y0 - 2 and (v["y"] or 0) + (v["alto"] or 0) <= y1 + 2 and not v["oculto"]]
            for v in sorted(dentro, key=lambda v: (v["y"] or 0, v["x"] or 0)):
                usados.add(v["visual_id"])
                rows.append(_fila_disenio(zona, v, bnd, vi, rec_by))
        for v in sorted(pv, key=lambda v: (v["y"] or 0, v["x"] or 0)):
            if v["visual_id"] not in usados and (v["tipo"] in ("image", "shape", "basicShape", "textbox", "actionButton") or v.get("recurso")):
                rows.append(_fila_disenio("Cuerpo de la página", v, None, vi, rec_by))
        w(f"### {p['pagina']} (`{p['page_id']}`)\n")
        w(tabla(["Zona", "visual_id", "Elemento", "Rol en el diseño", "x", "y", "Ancho", "Alto", "z", "Oculto", "Imagen (archivo · original → colocado)"],
                rows, num=("x", "y", "Ancho", "Alto", "z")))
    w("## 13.3 Tema\n")
    td = inv.get("tema_detalle", {})
    w(tabla(["Tema", "Nombre", "Archivo", "dataColors", "Fondo", "Primer plano", "Fuentes"],
            [[k, x.get("nombre"), x.get("archivo"), x.get("dataColors"), x.get("background"), x.get("foreground"), x.get("fuentes")]
             for k, x in td.items()]) if td else "No se encontró tema en `report.json`.\n")
    w("## 13.4 Metadatos del proyecto\n")
    md_ = inv.get("metadatos", {})
    w(tabla(["Elemento", "Valor"], [["Archivo .pbip", ", ".join(inv.get("pbip", []))], ["Modelo referenciado por el reporte", md_.get("modelo_referenciado")],
                                    ["Versión PBIR", md_.get("version_pbir")], ["logicalId del reporte", md_.get("report_logicalId")],
                                    ["logicalId del modelo", md_.get("model_logicalId")], ["Página activa al abrir", pn(md_.get("pagina_activa"))]]))

    # ---------------------------------------------------------------- 14
    w("# 14. Reglas de negocio\n")
    w("La implementación remite al objeto que la contiene; el código está en las secciones 4, 6.1 y 11. Los filtros sin condición "
      "guardada no son reglas (siguen inventariados en 11.1).\n")
    w("[IA: completar «Interpretación funcional», «Certeza» y «Validación del dueño» («No requerida» si es Encontrado; «Pendiente de validación» si es Inferido, hasta que el dueño responda, R55); agregar reglas que solo se deduzcan del conjunto (R64): en especial, si los filtros de página juntos reparten el universo del tablero (una página por segmento) o si una tabla embebida de 3.3 define qué filas cuentan en cada segmento, registrarlo como regla de conjunto que cite los rule_id que la forman, con certeza «Inferido». Una columna calculada se interpreta desde su expresión en 6.1 (no desde su nombre) y respetando su «Estado de uso»; su significado de negocio es «Inferido» (R51). Un filtro sobre `[Name]` de una carpeta (`SharePoint.Files`, `Folder.Files`) elige los archivos por su nombre antes de abrirlos: no filtra filas de la hoja; decirlo así.]\n")
    rr, n = [], 0
    for q in a["consultas"] + [c for c in a.get("compartidas", []) if c.get("tablas_finales")]:
        for st in q["pasos"]:
            if st["op"] == "Filtro de filas":
                n += 1
                donde = (f"{q['tabla']} (consulta compartida de {', '.join(q['tablas_finales'])})" if q.get("compartida")
                         else q["tabla"])
                rr.append([f"RN{n:02d}", f"Filtro de carga en {donde}", f"Paso {st['idx']} «{st['paso']}» (4): {cell(st['codigo'])[:140]}", "—", "—"])
    for t in reales:
        for c in t["columnas"]:
            if c["calculada"]:
                n += 1
                rr.append([f"RN{n:02d}", f"Columna calculada {c['nombre']}", f"{ref_txt(t['tabla'], c['nombre'])} (6.1)", "—", "—"])
    for f in flt:
        if f["ambito"] in ("Página", "Informe") and f["condicion"] != "Sin condición guardada":
            n += 1
            rr.append([f"RN{n:02d}", f"Filtro de {f['ambito'].lower()} en {pname.get(f['page_id'], 'todo el informe')}",
                       f"{f['filter_id']}: {ref_txt(f['tabla'], f['campo'])} {f['condicion']} (11.1)", "—", "—"])
    rr = [r + ["—", "—"] for r in rr]
    w(tabla(["rule_id", "Regla", "Implementación (dónde)", "Interpretación funcional", "Certeza", "Validación del dueño", "Respuesta del dueño"], rr))

    # ---------------------------------------------------------------- 15
    w("# 15. Dependencias\n")
    top = sorted(((len(v), k) for k, v in a["consumers"].items() if k[0] == "measure"), reverse=True)[:3]
    aisl = [t["tabla"] for t in reales if not any(r["tabla_desde"] == t["tabla"] or r["tabla_hacia"] == t["tabla"] for r in inv.get("relaciones", []))]
    w("- Medidas más referenciadas por otras medidas: " + (", ".join(f"[{k[2]}] ({n})" for n, k in top) or "ninguna") + ".")
    w("- Tablas sin relaciones con otras tablas: " + (", ".join(aisl) or "ninguna") + ".\n")
    w("[IA: mapa de arquitectura en un bloque `text` de 5–12 líneas: Fuente → Consulta → Tabla → Columna/Medida → Visual → Página → KPI. "
      "Cada fuente con su servidor y base, DSN, flujo de datos o archivo y hoja (3.1), las tablas escritas a mano o anexadas y las "
      "conexiones desactivadas (3.5). No repetir conteos ni hallazgos: citar su ID de la sección 16.]\n")

    # ---------------------------------------------------------------- 16
    w("# 16. Hallazgos, vacíos y puntos de revisión\n")
    w("Tabla maestra única (R45): hallazgos, riesgos, observaciones y vacíos de información, una fila por asunto. Las filas `H-A*` y `V-A*` "
      "las genera el script; la IA revisa certeza, prioridad e impacto y agrega las de negocio (`H01`, `V01`…). No se repite un asunto "
      "que ya cubre otra fila: se ajusta esa fila. La columna «Punto de revisión» no usa verbos de cambio (R47).\n")
    w("[IA: revisar las filas H-A y V-A, ajustar prioridad/impacto y agregar hallazgos o vacíos de negocio que no estén cubiertos "
      "(por ejemplo, títulos que no coinciden con lo calculado en la sección 10 o definiciones de KPI sin confirmar). Revisar en "
      "especial las filas H-A de la revisión de la carga (R68: filas anexadas, misma fuente, datos personales, nombres reutilizados): "
      "si afectan una tarjeta, citarlas en la sección 10. Si una tabla escrita a mano (3.3) tiene fechas, decir hasta cuándo llega. "
      "Todo asunto que necesite respuesta del dueño debe tener su fila aquí, aunque ya se describa en otra sección: tarjetas cuyo "
      "título no coincide con lo que calcula (10), estados de bookmark con visuales que faltan (12.2), rangos o etiquetas de columnas "
      "calculadas que no coinciden con su cálculo (6.1), definiciones de KPI sin confirmar. Dentro de una celda de tabla, una barra "
      "vertical se escribe `\\|` (no se reemplaza por otro símbolo).]\n")
    w(tabla(["ID", "Tipo", "Categoría", "Descripción concreta", "Página y objeto", "page_id", "visual_id / object_id (con nombre)", "bookmark_id / estado",
             "Evidencia exacta", "Certeza", "Objetos afectados y dependencias", "Impacto", "Prioridad", "Punto de revisión", "Validación requerida", "Estado", "Respuesta del dueño"],
            [r + ["—"] for r in hallazgos(inv, a, pname, vn, bn) + vacios(args, a)]))

    # ---------------------------------------------------------------- 17
    w("# 17. Limitaciones y control para DLC posteriores\n")
    w("## 17.1 Limitaciones\n")
    lim = ["Censo estructural: no se ejecutó el modelo ni se vieron datos; un binding correcto no garantiza el valor mostrado.",
           "La base de datos no se consultó: su estructura real sale del catálogo de Athena (3.2), que es una copia y puede estar desactualizada; el uso de columnas fuera del PBIP no es verificable.",
           "El efecto en ejecución de bookmarks y botones requiere validación visual en Power BI Desktop.",
           "Literales de más de 300 caracteres en M se omiten en el código de la sección 4; el contenido de las tablas embebidas se muestra en 3.3.",
           "El censo describe solo la versión analizada del PBIP; los cambios respecto a versiones anteriores están en «[BI] - cambios.md» (R52)."]
    w("\n".join(f"{i}. {x}" for i, x in enumerate(lim, 1)) + "\n")
    w("[IA: agregar solo limitaciones del proceso del censo (qué no se pudo revisar y por qué) o escribir «Sin limitaciones adicionales». Los problemas del tablero van en la sección 16, no aquí.]\n")
    w("## 17.2 Candidatas a depuración\n")
    w("Objetos con estado `Sin uso interno identificado` o `Referencia rota`. Su detalle está en la sección de origen; aquí solo lo que "
      "necesita el DLC de depuración. Aprobación de todas: **Pendiente; el CENSO no autoriza eliminar** (R27). Los objetos `En uso` y "
      "`Uso técnico` se consideran protegidos. Los formatos huérfanos no son candidatos: su visual funciona.\n")
    cand = candidatas(inv, a)
    tipos = sorted({r[1] for r in cand})
    w("Riesgo y pruebas por defecto según el tipo de objeto (la IA puede precisarlos en la columna «Nota» de cada fila):\n")
    w(tabla(["Tipo", "Riesgo por defecto", "Pruebas sugeridas"], [[t, RIESGO[t], PRUEBAS[t]] for t in tipos]))
    w(tabla(["#", "Tipo", "Objeto", "ID", "Sección", "Estado de uso", "Nota"], cand, num=("#",)))

    # ---------------------------------------------------------------- 18
    w("# 18. Validación final\n")
    w("## 18.1 Conciliación contra el PBIP\n")
    ncol = sum(len(t["columnas"]) for t in tablas)
    w(tabla(["Inventario", "En PBIP", "En este documento", "Diferencia"], [
        ["Tablas", len(tablas), len(reales) + len(autos), 0], ["Columnas", ncol, ncol, 0],
        ["Medidas", sum(len(t["medidas"]) for t in tablas), len(allm), 0], ["Relaciones", len(inv.get("relaciones", [])), len(inv.get("relaciones", [])), 0],
        ["Páginas", len(pages), len(pages), 0], ["Visuales", len(vis), len(vis), 0], ["Filtros", len(flt), len(flt), 0],
        ["Segmentaciones", len(sl), len(sl), 0], ["Interacciones", len(it), len(it), 0], ["Bookmarks", len(bks), len(bks), 0],
        ["Recursos", len(rec), len(rec), 0]], num=("En PBIP", "En este documento", "Diferencia")))
    w("`censo.py validar` recalcula esta tabla desde el documento y el PBIP. El resultado de la validación queda en `historial-censos.md`.\n")
    w("## 18.2 Estado final\n\n[IA: 1–3 frases que justifiquen el estado del encabezado según CAT-07. Si quedan puntos pendientes, "
      "decir que el tablero no es apto para el DLC de modificación ni para el de depuración hasta cerrar la validación (R56).]\n")
    return "\n".join(L)


def _fila_disenio(zona, v, banda, vi, rec_by):
    info = vi[(v["page_id"], v["visual_id"])]
    if banda is not None and v["visual_id"] == banda["visual_id"]:
        rol = "Fondo del banner"
    elif v["tipo"] == "image" or v.get("recurso"):
        rol = "Logo / imagen"
    elif v["tipo"] in ("shape", "basicShape"):
        rol = "Separador / forma" if min(v["ancho"] or 0, v["alto"] or 0) <= 20 else "Forma / fondo de bloque"
    elif v["tipo"] == "textbox":
        rol = "Título / texto"
    elif v["tipo"] == "actionButton":
        rol = "Botón"
    else:
        rol = "Contenido: " + TIPO_LEGIBLE.get(v["tipo"], v["tipo"])
    img = "—"
    if v.get("recurso"):
        r = rec_by.get(v["recurso"], {})
        orig = f"{r.get('ancho')}×{r.get('alto')}" if r.get("ancho") else "?"
        esc = f" ({round(100 * (v['ancho'] or 0) / r['ancho'])} %)" if r.get("ancho") else ""
        img = f"{v['recurso']} · {orig} → {v['ancho']}×{v['alto']}{esc} · {r.get('ruta', '—')}"
    return [zona, v["visual_id"], info["nombre"], rol, v["x"], v["y"], v["ancho"], v["alto"], v["z"], v["oculto"], img]


def vacios(args, a=None):
    d = args.correo_dueno_tablero
    base = [("Frecuencia y proceso de actualización", "Vigencia del dato", "El PBIP no guarda la programación de refresco"),
            ("Ambiente y workspace de publicación", "Dónde se consume", "Sin evidencia en el PBIP"),
            ("Propietario de cada fuente de la sección 3", "Gobierno del dato", "No está en el PBIP")]
    filas = [["Vacío", "Gobierno", f"No se conoce: {x}.", "BI", ev, "—", imp, "Media", "Confirmar con el dueño."] for x, imp, ev in base]
    if a is not None:
        usadas = a["consultas"] + [c for c in a.get("compartidas", []) if c.get("tablas_finales")]
        # motivo de negocio de cada filtro de carga (la sección 14 dice qué filtran, no por qué)
        fl = [f"«{q['tabla']}» {_paso_ref(q, st)}" for q in usadas for st in q["pasos"] if st["op"] == "Filtro de filas"]
        for q in usadas:  # condiciones dentro del SQL nativo (sin contar las comentadas)
            sqls = [re.sub(r"--[^\n]*|/\*.*?(\*/|$)", " ", sql, flags=re.S) for _, sql in sql_nativo(q["codigo"])]
            if any(re.search(r"\bWHERE\b", x, re.I) for x in sqls):
                fl.append(f"«{q['tabla']}» condiciones WHERE de su consulta SQL (sección 4)")
        if fl:
            filas.append(["Vacío", "Datos", f"No se conoce el motivo de negocio de {len(fl)} filtro(s) de carga (reglas «Filtro de carga» "
                          "de la sección 14): " + "; ".join(fl) + ". El PBIP dice qué filas quedan fuera, no por qué.",
                          "Modelo", "Pasos «Filtro de filas» de la sección 4", "Filas que llegan a cada tabla y todas sus cifras",
                          "Si un filtro no es el esperado, las cifras cubren otro universo", "Media",
                          "Confirmar con el dueño el motivo de cada filtro de carga y si define el universo esperado."])
        # quién genera y actualiza los archivos y las tablas escritas a mano
        arch = []
        for q in usadas:
            o = origen_m(q["codigo"])
            e = tabla_embebida(q["codigo"])
            if o["conector"] and re.search(r"SharePoint|Excel|File\.Contents|Folder|Csv|Web\.Contents", o["conector"]):
                arch.append(f"«{q['tabla']}» ({o['detalle']})")
            elif e and "error" not in e and e["filas"]:
                arch.append(f"«{q['tabla']}» (tabla escrita a mano, {len(e['filas'])} filas, 3.3)")
        if arch:
            filas.append(["Vacío", "Gobierno", "No se conoce quién genera y actualiza estos archivos o tablas escritas a mano, ni cada "
                          "cuánto: " + "; ".join(arch) + ". No vienen de una base: su contenido depende de una persona o de un proceso "
                          "fuera del tablero.", "Modelo", "Secciones 3.1 y 3.3", "Tablas que los cargan y sus cifras",
                          "Datos desactualizados o incompletos sin aviso", "Media",
                          "Confirmar con el dueño quién mantiene cada archivo o tabla escrita a mano y cada cuánto se actualiza."])
    return [[f"V-A{i:02d}", f[0], f[1], f[2], f[3], "—", "—", "—", f[4], "Desconocido", f[5], f[6], f[7], f[8], f"Sí ({d})",
             "Pendiente de validación"] for i, f in enumerate(filas, 1)]


# Cálculos implícitos de Power BI (Aggregation.Function del PBIR) en palabras sencillas.
# `Count` (2) es «Recuento (distintivo)»; `CountNonNull` (5) es «Recuento» (valores no vacíos, con repetidos).
AGG_TXT = {"Sum": "suma de los valores", "Avg": "promedio de los valores", "Count": "recuento de valores distintos",
           "CountNonNull": "recuento de valores no vacíos (cuenta filas, con repetidos)", "Min": "valor mínimo (o el primero, si es texto)",
           "Max": "valor máximo (o el último, si es texto)", "Median": "mediana", "StandardDeviation": "desviación estándar",
           "Variance": "varianza"}
# R65: qué promete el título de una tarjeta (sin tildes, en minúsculas) y qué cálculo implícito lo cumple.
# Un cálculo implícito nunca aplica una condición de vigencia: esa promesa solo se cumple con una medida o un filtro.
PROMESAS_TITULO = [
    ("un promedio", r"promedio|\bmedia\b|average|\bavg\b", lambda agg: agg in ("Avg", "Median")),
    ("valores distintos", r"distint|unic[oa]s?\b", lambda agg: agg == "Count"),
    ("una vigencia (vigente, activo u hoy)", r"vigente|\bactiv[oa]s?\b|\bhoy\b", lambda agg: False),
]


def _sin_tildes(t: str) -> str:
    import unicodedata  # noqa: PLC0415
    return unicodedata.normalize("NFKD", t or "").encode("ascii", "ignore").decode().lower()


def titulos_que_no_coinciden(inv, a):
    """R65: tarjetas cuyo título promete un promedio, valores distintos o una vigencia que su cálculo implícito no hace.
    Devuelve [(visual, binding, promesa, nota)]. Las medidas no se juzgan aquí: su DAX lo interpreta la IA (sección 10)."""
    filtros_visual = defaultdict(list)
    for f in inv.get("filtros", []):
        if f["ambito"] == "Visual" and f["condicion"] != "Sin condición guardada":
            filtros_visual[f["visual_id"]].append(f"{ref_txt(f['tabla'], f['campo'])} {f['condicion']}")
    out = []
    for v in inv.get("visuales", []):
        if v["tipo"] not in TARJETAS:
            continue
        titulo = _sin_tildes(a["visual_info"][(v["page_id"], v["visual_id"])]["nombre"])
        for b in v["bindings"]:
            agg = b["agregacion"]
            if agg not in AGG_TXT or b.get("estado_ref") != "Válida":
                continue
            for promesa, patron, cumple in PROMESAS_TITULO:
                if re.search(patron, titulo) and not cumple(agg):
                    nota = ""
                    if promesa.startswith("una vigencia") and filtros_visual.get(v["visual_id"]):
                        nota = (" La tarjeta tiene filtros propios (" + "; ".join(filtros_visual[v["visual_id"]]) +
                                "): confirmar si son los que definen la vigencia.")
                    out.append((v, b, promesa, nota))
                    break
    return out


AGG_DAX_RE = re.compile(r"\b(DISTINCTCOUNTNOBLANK|DISTINCTCOUNT|COUNTA|COUNTX|COUNT|SUM|AVERAGE)\s*\(\s*"
                        r"(?:'((?:[^']|'')+)'|([A-Za-z_][\w]*))\[([^\]]+)\]", re.I)


def tarjetas_subconjunto(inv, a, pname, vn) -> list[list]:
    """Tarjetas cuya medida (directamente o a través de otras medidas) cuenta o suma una columna calculada que devuelve
    vacío (BLANK) como resultado fuera de una condición: la cifra cubre solo las filas que cumplen esa condición, aunque el
    título no lo diga. Una fila por columna, con las medidas que la agregan y las tarjetas que la muestran."""
    cols_ci = {(t.lower(), c.lower()): (t, c) for (t, c) in a["cols"]}
    meas_ci = {k[1].lower(): k for k in a["meas"]}
    # BLANK() como valor devuelto: último argumento de IF/SWITCH o tras RETURN (no dentro de una comparación)
    blank_ret = re.compile(r"(,\s*BLANK\s*\(\s*\)\s*\)|\bRETURN\s+BLANK\s*\(\s*\))", re.I)

    def masc(expr):
        m_ = re.sub(r'"(?:[^"]|"")*"', '""', expr or "")
        m_ = re.sub(r"/\*.*?(\*/|$)", " ", m_, flags=re.S)
        return re.sub(r"(//|--)[^\n]*", " ", m_)

    def aggs(mk, cadena, vistos, prof=0):
        out = []
        e = masc(a["meas"][mk]["expr"])
        for m in AGG_DAX_RE.finditer(e):
            t = (m.group(2) or "").replace("''", "'") or m.group(3)
            k = cols_ci.get((t.lower(), m.group(4).strip().lower()))
            if k:
                out.append((m.group(1).upper(), k, mk, cadena))
        if prof < 3:
            for m in re.finditer(r"(?<![\w'\]])\[([^\]]+)\]", e):
                sub = meas_ci.get(m.group(1).strip().lower())
                if sub and sub not in vistos:
                    vistos.add(sub)
                    out += aggs(sub, cadena + [sub[1]], vistos, prof + 1)
        return out

    grupos = {}
    for v in inv.get("visuales", []):
        if v["tipo"] not in TARJETAS:
            continue
        for b in v["bindings"]:
            mk = (b["tabla"], b["campo"])
            if mk not in a["meas"] or b.get("estado_ref") != "Válida":
                continue
            for fn, ck, directa, cadena in aggs(mk, [mk[1]], {mk}):
                c = a["cols"][ck]
                if not (c.get("calculada") and blank_ret.search(masc(c.get("expr") or ""))):
                    continue
                g = grupos.setdefault(ck, {"medidas": {}, "tarjetas": {}})
                g["medidas"][directa[1]] = fn
                titulo = a["visual_info"][(v["page_id"], v["visual_id"])]["nombre"]
                via = f", a través de [{'], ['.join(cadena[1:])}]" if len(cadena) > 1 else ""
                g["tarjetas"].setdefault((titulo, mk[1], via), []).append(v)
    out = []
    for ck, g in grupos.items():
        ex = re.sub(r"\s+", " ", a["cols"][ck].get("expr") or "").strip()
        ex = ex if len(ex) <= 400 else ex[:400] + " [sigue en 6.1]"
        meds = "; ".join(f"[{m}] ({'la suma' if fn in ('SUM', 'AVERAGE') else 'la cuenta'} con {fn})" for m, fn in sorted(g["medidas"].items()))
        tjs = "; ".join(f"«{t}» en {', '.join(sorted({pname.get(v['page_id']) for v in vs}))} ([{m}]{via})"
                        for (t, m, via), vs in sorted(g["tarjetas"].items()))
        vs_all = [v for vs in g["tarjetas"].values() for v in vs]
        out.append(["Hallazgo", "Métrica",
                    f"La columna calculada `{ck[0]}[{ck[1]}]` devuelve vacío (BLANK) fuera de una condición: `{ex}`. La usan {meds}, "
                    f"así que esas cifras cubren solo las filas que cumplen la condición. Tarjetas que las muestran: {tjs}. "
                    "Sus títulos no dicen ese alcance.",
                    ", ".join(sorted({pname.get(v["page_id"]) for v in vs_all})), ", ".join(sorted({v["page_id"] for v in vs_all})),
                    "; ".join(vn(v["visual_id"]) for v in vs_all), "—",
                    f"Columna {ck[0]}[{ck[1]}] (6.1) y medidas de la sección 7",
                    "Medidas " + ", ".join(f"[{m}]" for m in sorted(g["medidas"])) + " y las tarjetas citadas",
                    "Quien lee la tarjeta puede entender un total cuando es una parte", "Media",
                    f"Confirmar con el dueño si las cifras que usan `{ck[0]}[{ck[1]}]` deben cubrir solo las filas de esa condición "
                    "y si los títulos de sus tarjetas lo reflejan."])
    return out


def hallazgos(inv, a, pname, vn, bn):
    rows, n = [], 0

    def add(tipo, cat, desc, pag, pid, oid, bk, ev, afect, imp, prio, punto, certeza="Encontrado"):
        nonlocal n
        n += 1
        rows.append([f"H-A{n:02d}", tipo, cat, desc, pag, pid, oid, bk, ev, certeza, afect, imp, prio, punto, "Sí", "Pendiente de validación"])

    # R65: primero, las tarjetas cuyo título promete algo que su cálculo no hace (lo que más confunde a quien lee el tablero)
    titulos = titulos_que_no_coinciden(inv, a)
    con_fila_propia = {(v["page_id"], v["visual_id"]) for v, _, _, _ in titulos}  # no se repiten en el hallazgo de conteos (R45)
    for v, b, promesa, nota in titulos:
        titulo = a["visual_info"][(v["page_id"], v["visual_id"])]["nombre"]
        ref = ref_txt(b["tabla"], b["campo"])
        add("Hallazgo", "Métrica", f"La tarjeta «{titulo}» ({pname.get(v['page_id'])}) promete {promesa}, pero calcula "
            f"{b['agregacion']}({ref}): {AGG_TXT[b['agregacion']]}.{nota}", pname.get(v["page_id"]), v["page_id"], vn(v["visual_id"]), "—",
            "Binding en visual.json (secciones 9 y 10)", f"Columna {ref}",
            "Quien lee la tarjeta entiende un número distinto al que se muestra", "Alta",
            f"Confirmar con el dueño qué debe mostrar la tarjeta «{titulo}» y si su título corresponde al cálculo.")

    by_ent = defaultdict(dict)
    for v, b in a["broken_bindings"]:
        by_ent[b["tabla"]][(v["page_id"], v["visual_id"])] = v
    for ent, uniq in by_ent.items():
        ocultos = sum(1 for v in uniq.values() if v["oculto"])
        add("Riesgo", "Referencias", f"{len(uniq)} visuales ({ocultos} ocultos) muestran datos de la entidad «{ent}», que no existe en el modelo; "
            "no pueden dibujarse.", ", ".join(sorted({pname.get(p, p) for p, _ in uniq})), ", ".join(sorted({p for p, _ in uniq})),
            "; ".join(vn(v) for _, v in uniq), "—", "Bindings de datos en visual.json (sección 9)", "Bookmarks de 12.2 que los incluyen",
            "Mantenimiento y confusión; error si se muestran", "Media", f"Validar con el dueño si los visuales que usan «{ent}» pertenecen a este tablero.")
    of = defaultdict(dict)
    for v, ent, prop in a["orphan_formats"]:
        of[(v["page_id"], v["visual_id"])][ent] = v
    if of:
        ents = sorted({e for d in of.values() for e in d})
        funcionan = [k for k in of if not a["visual_info"][k]["rota"]]
        rotos = len(of) - len(funcionan)
    if of and funcionan:
        add("Observación", "Presentación", (f"1 visual que funciona conserva reglas de formato que apuntan a entidades " if len(funcionan) == 1 else
         f"{len(funcionan)} visuales que funcionan conservan reglas de formato que apuntan a entidades ") +
        f"inexistentes ({', '.join(ents)})." + (f" Otros {rotos} visuales con formato huérfano ya están rotos por sus datos y se cubren "
            "en los hallazgos de referencias." if rotos else "") + " Figuran como «Formato huérfano» en los bindings de la sección 9.",
            ", ".join(sorted({pname.get(p, p) for p, _ in funcionan})), ", ".join(sorted({p for p, _ in funcionan})),
            "; ".join(vn(v) for _, v in funcionan), "—",
            "Filas «Formato huérfano» en los bindings (sección 9)", "Ninguno: la regla no se aplica", "Bajo: no afecta los datos mostrados", "Baja",
            "Revisar con el dueño si estos formatos heredados de la plantilla deben conservarse.")
    ph = a["phantom_pages"]
    bk_ph = [b for b in inv.get("bookmarks", []) if b["seccion"] in ph]
    if bk_ph:
        add("Riesgo", "Referencias", f"{len(bk_ph)} bookmarks apuntan a páginas que no existen ({', '.join(sorted({b['seccion'] for b in bk_ph}))}).",
            "Reporte", "—", "; ".join(bn(b["bookmark_id"]) for b in bk_ph), "activeSection", "bookmark.json (sección 12.1)",
            "Botones o navegadores que los invoquen (12.4)", "Navegación sin destino", "Media",
            "Validar visualmente en Power BI qué ocurre al activar estos bookmarks.")
    bk_r = [b for b in inv.get("bookmarks", []) if b["seccion"] not in ph and b["estado"] == "Referencia rota"]
    if bk_r:
        add("Riesgo", "Referencias", f"{len(bk_r)} bookmarks de páginas existentes solo actúan sobre visuales rotos o inexistentes: al activarlos "
            "muestran u ocultan visuales que no funcionan.", "Reporte", ", ".join(sorted({b["seccion"] for b in bk_r})),
            "; ".join(bn(b["bookmark_id"]) for b in bk_r), "Targets (12.2)", "bookmark.json (sección 12.2)", "Visuales rotos de la sección 9",
            "Puede mostrar mensajes de error al usuario", "Media", "Validar visualmente en Power BI cada bookmark con el dueño.")
    bk_t = [b for b in inv.get("bookmarks", []) if b["seccion"] not in ph and b["estado"] != "Referencia rota" and any(not d["existe"] for d in b["targets_detalle"])]
    if bk_t:
        add("Observación", "Referencias", f"{len(bk_t)} bookmarks tienen además algún target que no existe en el PBIP.", "Reporte",
            ", ".join(sorted({b["seccion"] for b in bk_t})), "; ".join(bn(b["bookmark_id"]) for b in bk_t), "targetVisualNames",
            "bookmark.json (12.2)", "—", "Bajo", "Baja", "Revisar con el dueño si estos bookmarks siguen en uso.")
    for b in inv.get("bookmarks", []):
        if b["seccion"] in ph or b["targets_detalle"]:
            continue
        faltan = {}
        for x, st_ in b["estados_aplicados"].items():
            if x not in a["by_vid"]:
                faltan.setdefault(st_, []).append(x)
        if faltan:
            add("Riesgo", "Referencias", f"El bookmark «{b['nombre']}» ({pname.get(b['seccion'], b['seccion'])}) aplica su estado a toda la "
                "página e incluye visuales que no existen en el PBIP: " + "; ".join(
                    f"{'muestra' if k == 'Muestra' else 'oculta' if k == 'Oculta' else k.lower()} {', '.join(f'`{i}`' for i in sorted(v_))}"
                    for k, v_ in sorted(faltan.items())) + ". La vista que guardó el bookmark contaba con un visual que ya no está.",
                pname.get(b["seccion"], b["seccion"]), b["seccion"], "; ".join(sorted(x for v_ in faltan.values() for x in v_)),
                bn(b["bookmark_id"]), "bookmark.json (12.2, fila «Se aplica (toda la página)»)",
                "Botones que lo invocan: " + ("; ".join(vn(x) for x in b["invocado_por"]) or "ninguno"),
                "La vista del bookmark puede no ser la que se diseñó", "Media",
                f"Validar visualmente en Power BI el bookmark «{b['nombre']}» y confirmar con el dueño qué mostraba el visual que falta.")
    for fila in tarjetas_subconjunto(inv, a, pname, vn):
        add(*fila)
    for v in inv.get("visuales", []):
        for ac in v["acciones"]:
            dest = ac.get("navigationSection") or ac.get("drillthroughSection")
            if dest and dest in ph:
                add("Riesgo", "Referencias", f"El botón «{a['visual_info'][(v['page_id'], v['visual_id'])]['nombre']}» navega a la página {dest}, que no existe.",
                    pname.get(v["page_id"]), v["page_id"], vn(v["visual_id"]), bn(ac.get("bookmark")), "visualLink en visual.json (12.4)",
                    "Bookmark asociado: " + bn(ac.get("bookmark")), "Botón sin destino", "Media", "Validar visualmente en Power BI a dónde lleva el botón.")
    vac = [(t, m) for (t, m), r in a["meas_rows"].items() if "Sin expresión" in r["nota"]]
    if vac:
        add("Observación", "Modelo", f"Medidas sin expresión: {', '.join(m for _, m in vac)}.", "Modelo", "—",
            "; ".join(f"{a['meas'][k]['measure_id']} · {k[1]}" for k in vac), "—", "TMDL (sección 7)", "Ninguno", "Bajo", "Baja",
            "Confirmar con el dueño si estas medidas se necesitan.")
    dup = sorted({tuple(sorted([m] + r["nota"].split("Misma expresión que ")[1].split(";")[0].split(", "))) for (t, m), r in a["meas_rows"].items()
                  if "Misma expresión que" in r["nota"]})
    for g in dup:
        add("Observación", "Modelo", f"Medidas con la misma expresión: {', '.join(g)}.", "Modelo", "—",
            "; ".join(f"{mm['measure_id']} · {m}" for (t, m), mm in a["meas"].items() if m in g), "—", "TMDL (sección 7)",
            "Ver columna «Usa» de la sección 7", "Bajo", "Baja", "Confirmar con el dueño cuál de las medidas es la vigente.")
    seen = defaultdict(list)
    for v in inv.get("visuales", []):
        if (v["tipo"] or "").lower().startswith("slicer") and not v["oculto"]:
            for b in v["bindings"]:
                seen[(v["page_id"], b["tabla"], b["campo"])].append(v["visual_id"])
    for (pid, t, c), ids in seen.items():
        if len(ids) > 1:
            add("Observación", "Reporte", f"{len(ids)} segmentaciones visibles de {ref_txt(t, c)} en la misma página.", pname.get(pid), pid,
                "; ".join(vn(x) for x in ids), "—", "Bindings (sección 9) y 11.2", "Interacciones de 11.3", "Bajo", "Baja",
                "Revisar con el dueño el propósito de cada segmentación.")
    conteos = defaultdict(list)
    for v in inv.get("visuales", []):
        if v["tipo"] in TARJETAS and (v["page_id"], v["visual_id"]) not in con_fila_propia:
            for b in v["bindings"]:
                if b["agregacion"] in ("Count", "CountNonNull") and b.get("estado_ref") == "Válida":
                    conteos[(b["agregacion"], b["tabla"], b["campo"])].append(v)
    for (agg, t, c), vs in conteos.items():
        add("Hallazgo", "Métrica", f"{len(vs)} tarjeta(s) calculan {agg}({ref_txt(t, c)}): {AGG_TXT[agg]}; es un cálculo implícito "
            "de Power BI, no una medida del modelo.",
            ", ".join(sorted({pname.get(v['page_id']) for v in vs})), ", ".join(sorted({v["page_id"] for v in vs})),
            "; ".join(vn(v["visual_id"]) for v in vs), "—", "Bindings en visual.json (secciones 9 y 10)", f"Columna {ref_txt(t, c)}",
            "El valor puede no corresponder al título de la tarjeta", "Media",
            "Confirmar con el dueño qué debe mostrar cada tarjeta y si el título coincide con lo calculado.")
    p = inv.get("propiedades", {})
    if str(p.get("__PBI_TimeIntelligenceEnabled", "")) == "1":
        autos = [t for t in inv.get("tablas", []) if t["auto"]]
        add("Observación", "Modelo", f"La inteligencia de tiempo automática está activa: {len(autos)} tablas de fecha automáticas.",
            "Modelo", "—", "; ".join(f"{t['table_id']} · {t['tabla']}" for t in autos), "—", "model.tmdl (5.4) y 6.2", "Relaciones de 5.2",
            "Tamaño del modelo", "Baja", "Confirmar con el dueño si se usan las jerarquías de fecha automáticas.")
    for r in inv.get("roles", []):
        if not r["filtros"]:
            add("Observación", "Seguridad", f"El rol «{r['rol']}» no tiene reglas RLS.", "Modelo", "—", r["rol"], "—", r["ruta"], "Todas las tablas",
                "Acceso total a las filas", "Baja", "Confirmar con el dueño si corresponde seguridad por filas.")
    for r in inv.get("recursos", []):
        if r.get("estado") in ("Sin uso interno identificado", "Referencia rota"):
            add("Observación", "Presentación", f"Recurso «{r['resource_id']}»: {r['estado'].lower()}.", "Reporte", "—", r["resource_id"], "—",
                f"{r.get('ruta')} (13.1)", "Ninguno", "Bajo", "Baja", "Revisar con el dueño si el recurso se necesita.")
    for kind, host, name, ref in a["rota_dax"]:
        add("Hallazgo", "Modelo", f"La expresión DAX de {name} referencia {ref}, que no existe.", "Modelo", "—", name, "—", "TMDL (6.1 o 7)",
            "Visuales que usan el objeto", "Error de cálculo", "Alta", "Verificar en Power BI Desktop si el objeto calcula sin error.")
    # R67: condiciones del SQL que no filtran como parecen (minúsculas contra mayúsculas o al revés)
    for i, q in enumerate(a["consultas"], 1):
        malas = [x for _, sql in sql_nativo(q["codigo"]) for x in comparaciones_imposibles(sql)]
        if malas:
            add("Riesgo", "Fuentes", f"El SQL de «{q['tabla']}» tiene {len(malas)} condición(es) que no filtran como parecen: " +
                "; ".join(f"`{frag}` {efecto}" for frag, efecto in malas) +
                ". La función convierte el texto a minúsculas (o mayúsculas) y luego lo compara con un texto escrito en el caso "
                "contrario.", "Modelo", "—", q["tabla"], "—", f"Consulta SQL de la sección 4.{i}",
                f"Filas que carga {q['tabla']} y todo lo que la usa (6.1)",
                "El tablero puede estar dejando fuera (o dentro) filas que la condición pretendía filtrar", "Alta",
                "Confirmar con el dueño qué debía filtrar cada condición y si las filas que hoy carga el tablero son las esperadas.")
    # R61: fuentes frente a su estructura real (sección 3.2); al final para no mover los IDs de las filas anteriores
    flujos = []
    for f in a.get("estructura_real", {}).get("fuentes", []):
        if f["compartida"] and not f["usada_por"]:
            continue  # consulta compartida sin uso: se lista en su propio hallazgo y en 17.2
        if f["motor"] == "Flujo de datos de Power BI":
            flujos.append(f)
        if f["sql"] is not None and f["sin_catalogo"]:
            detalle = {d["nombre"]: d for d in f["detalle_sql"]}
            add("Vacío", "Fuentes", f"La consulta SQL de «{f['tabla']}» ({f['origen']['detalle']}) lee tablas que no están en el "
                "catálogo de Athena: " + "; ".join(
                    f"`{x}`" + (" (otra base del mismo servidor)" if detalle.get(x, {}).get("otra_base") else "") +
                    f" — {_txt_equivalentes(detalle.get(x, {}).get('equivalentes'))}" for x in f["sin_catalogo"]) +
                ". Las columnas que vienen de ellas no se pudieron comparar con su estructura real.", "Modelo", "—", f["tabla"], "—",
                "Sección 3.2 y SQL de la sección 4", f"Columnas de {f['tabla']} (6.1)",
                "No se sabe si el tablero trae esas columnas con su tipo real", "Media",
                "Confirmar con el dueño si esas tablas ya están migradas a Athena y con qué nombre.")
        elif f["sql"] is None and f["clave"] and not f["en_catalogo"]:
            add("Vacío", "Fuentes", f"La tabla `{f['clave']}` (tabla del modelo «{f['tabla']}») no está en el catálogo de Athena: "
                "su estructura real (columnas y tipos) no se pudo comparar.", "Modelo", "—", f["tabla"], "—", "Sección 3.2",
                f"Columnas de {f['tabla']} (6.1)", "No se sabe si el tablero trae todas las columnas ni con su tipo real", "Media",
                "Confirmar con el dueño si la fuente ya está migrada a Athena y con qué nombre.")
        if f["cambios"]:
            riesgo = any(c[4].startswith("texto") for c in f["cambios"])
            add("Riesgo", "Fuentes", f"{len(f['cambios'])} columna(s) de `{f['clave']}` tienen en el tablero un tipo distinto al de la base: " +
                "; ".join(f"{o} ({tr} en la base, {tm} en el tablero: {d})" for o, tr, tm, _, d in f["cambios"]) + ".",
                "Modelo", "—", "; ".join(f"{c['column_id']} · {ref_txt(f['tabla'], c['nombre'])}" for _, _, _, c, _ in f["cambios"]),
                "—", "Sección 3.2 y pasos de cambio de tipo (4)", "Visuales y medidas que usan esas columnas (6.1)",
                ("Un valor con letras, guiones o ceros a la izquierda se pierde o hace fallar la actualización" if riesgo else
                 "Se pierden decimales"), "Media",
                "Confirmar con el dueño si esas columnas siempre traen valores compatibles con el tipo del tablero.")
        if f["fuera"]:
            add("Observación", "Fuentes", f"{len(f['fuera'])} columna(s) que el tablero carga de `{f['clave']}` no están en el catálogo de "
                f"Athena: {', '.join(o for o, _ in f['fuera'])}.", "Modelo", "—",
                "; ".join(f"{c['column_id']} · {ref_txt(f['tabla'], c['nombre'])}" for _, c in f["fuera"]), "—", "Sección 3.2",
                "—", "Bajo: puede ser un catálogo desactualizado", "Baja",
                "Confirmar con el dueño si esas columnas siguen existiendo en la base.")
    if flujos:
        add("Vacío", "Fuentes", f"{len(flujos)} tabla(s) vienen de flujos de datos de Power BI, que el catálogo de Athena no "
            "incluye; su estructura real no se pudo comparar: " + "; ".join(
                f"«{f['tabla']}» (entidad `{f['origen'].get('entidad')}`: {_txt_equivalentes(f['equivalentes'])})" for f in flujos) + ".",
            "Modelo", "—", ", ".join(f["tabla"] for f in flujos), "—", "Secciones 3.1 y 3.2", "Columnas de esas tablas (6.1)",
            "No se sabe si el tablero trae todas las columnas ni con su tipo real", "Media",
            "Confirmar con el dueño de qué base alimenta cada flujo de datos y si ya existe en Athena.")
    muerto = a.get("codigo_desactivado", [])
    conexiones = [d for d in muerto if d.get("conexion")]
    if conexiones:
        add("Observación", "Fuentes", f"{len(conexiones)} conexión(es) desactivada(s) con código comentado: " + "; ".join(
            f"«{d['objeto']}» ({d['conexion']['conector']} · {d['conexion']['detalle']})" for d in conexiones) +
            ". No es la fuente activa de la tabla, pero queda en el PBIP como referencia.", "Modelo", "—",
            "; ".join(f"{d['fuente_id']} · {d['objeto']}" for d in conexiones), "—", "Secciones 3.1 y 3.5",
            "Ninguno en el tablero", "Bajo: no cambia los datos mostrados", "Baja",
            "Confirmar con el dueño si esa conexión sigue siendo una fuente de respaldo o es historia.")
    otros = [d for d in muerto if not d.get("conexion")]
    if otros:
        por_objeto = defaultdict(int)
        for d in otros:
            por_objeto[d["objeto"]] += 1
        add("Observación", "Modelo", f"{len(otros)} bloque(s) de código desactivado (comentado) en {len(por_objeto)} objeto(s): " +
            ", ".join(f"{o} ({n})" for o, n in sorted(por_objeto.items())) + ". Son filtros, uniones o cálculos que no se "
            "ejecutan; el detalle está en 3.5.", "Modelo", "—", "; ".join(sorted(por_objeto)), "—", "Sección 3.5",
            "Los objetos listados", "Bajo: no cambia los datos mostrados; puede confundir a quien lea el código", "Baja",
            "Confirmar con el dueño si ese código desactivado se conserva como referencia.")
    sin_uso = [c for c in a.get("compartidas", []) if not c.get("tablas_finales")]
    if sin_uso:
        def _o(c):
            o = origen_m(c["codigo"])
            return f"`{c['tabla']}` ({o['detalle'] if o['conector'] else 'sin conexión'})"
        add("Observación", "Fuentes", f"{len(sin_uso)} consulta(s) compartida(s) de `expressions.tmdl` no las carga ninguna tabla: " +
            "; ".join(_o(c) for c in sin_uso) + ". Conservan su conexión en el PBIP aunque el tablero no las use.",
            "Modelo", "—", ", ".join(c["tabla"] for c in sin_uso), "—", "Secciones 3.1, 4 y 17.2", "Ninguno en el tablero",
            "Bajo: no cambian los datos mostrados", "Baja", "Confirmar con el dueño si esas consultas siguen vigentes.")
    for fila in revision_carga(inv, a):
        add(*fila[:12], certeza=fila[12])
    for t, vecinas in tablas_puente(inv, a).items():
        rels = [r for r in inv.get("relaciones", []) if r["activa"] and t in (r["tabla_desde"], r["tabla_hacia"])]
        add("Riesgo", "Modelo", f"La tabla «{t}» no aparece en visuales, filtros ni medidas, pero sus relaciones conectan " +
            ", ".join(f"«{x}»" for x in vecinas) + " y al menos una filtra en ambos sentidos: un filtro sobre una de ellas puede "
            "llegar a las otras a través de esta tabla.", "Modelo", "—",
            "; ".join(f"{r['relationship_id']} · {ref_txt(r['tabla_desde'], r['columna_desde'])} → "
                      f"{ref_txt(r['tabla_hacia'], r['columna_hacia'])} ({r['filtro']})" for r in rels), "—",
            "relationships.tmdl (5.2) y Matriz A (6.1)", "Tablas " + ", ".join(vecinas) + " y las tarjetas que las usan",
            "Las cifras de esas tablas pueden depender de esta tabla; quitarla o cambiarla puede cambiar resultados", "Media",
            f"Confirmar con el dueño para qué está «{t}» y si el filtro entre {', '.join(vecinas)} es intencional.")
    return rows


RIESGO = {"Columna": "Medio: puede tener uso fuera del PBIP (fuente, otros reportes)", "Columna calculada": "Bajo: sin consumidores en el PBIP",
          "Consulta compartida": "Bajo: ninguna tabla la carga; su conexión se conserva solo en el PBIP",
          "Medida": "Bajo: sin consumidores en el PBIP", "Visual": "Bajo si está oculto; medio si es visible", "Bookmark": "Bajo",
          "Recurso": "Bajo"}
PRUEBAS = {"Columna": "Confirmar con el dueño y con la fuente; comparar totales de visuales antes y después",
           "Consulta compartida": "Actualizar el modelo completo y revisar que ninguna tabla dé error",
           "Columna calculada": "Comparar visuales y medidas antes y después", "Medida": "Abrir todas las páginas y revisar errores",
           "Visual": "Comparar la página en cada bookmark antes y después", "Bookmark": "Probar navegación y botones",
           "Recurso": "Revisar visualmente fondos, logos e íconos"}


def candidatas(inv, a):
    rows = []

    def add(tipo, obj, oid, sec, est, nota="—"):
        rows.append([len(rows) + 1, tipo, obj, oid, sec, est, nota])

    puentes = tablas_puente(inv, a)
    for (t, c), r in a["col_rows"].items():
        cc = a["cols"][(t, c)]
        if r["estado"] == "Sin uso interno identificado" and not t.startswith(("LocalDateTable_", "DateTableTemplate_")):
            nota = (f"La tabla {t} propaga filtros entre {', '.join(puentes[t])} (relaciones de 5.2): no basta con revisar "
                    "esta columna" if t in puentes else "—")
            add("Columna calculada" if cc["calculada"] else "Columna", ref_txt(t, c), cc["column_id"], "6.1", r["estado"], nota)
    for (t, m), r in a["meas_rows"].items():
        if r["estado"] == "Sin uso interno identificado":
            add("Medida", f"[{m}]", a["meas"][(t, m)]["measure_id"], "7", r["estado"])
    for v in inv.get("visuales", []):
        info = a["visual_info"][(v["page_id"], v["visual_id"])]
        if info["estado"] == "Referencia rota":
            add("Visual", f"{info['nombre']} ({a['pname'].get(v['page_id'], v['page_id'])})", v["visual_id"], "9", "Referencia rota")
    for b in inv.get("bookmarks", []):
        if b["estado"] == "Referencia rota":
            add("Bookmark", b["nombre"], b["bookmark_id"], "12", "Referencia rota")
    for r in inv.get("recursos", []):
        if r.get("estado") in ("Sin uso interno identificado", "Referencia rota"):
            add("Recurso", r["resource_id"], r["resource_id"], "13.1", r["estado"])
    n_tab = len(a["consultas"])
    for k, c in enumerate(a.get("compartidas", []), 1):
        if not c.get("tablas_finales"):
            add("Consulta compartida", f"`{c['tabla']}` (expressions.tmdl)", c["tabla"], f"3.1 y 4.{n_tab + k}",
                "Sin uso interno identificado", "Ninguna tabla la carga")
    return rows


def codigo_desactivado(inv, a) -> list[dict]:
    """Inventario del código comentado (desactivado) de las consultas M (tablas y compartidas) y de las expresiones DAX
    (medidas, columnas y tablas calculadas). Una conexión comentada se describe como fuente desactivada. Las notas en
    lenguaje natural no se listan; su cantidad queda en a["notas_comentario"]."""
    out, notas = [], 0

    def inicio(t):
        t = re.sub(r"\s+", " ", t).strip()
        return t if len(t) <= 160 else t[:160].rstrip() + " [sigue]"

    def agregar(objeto, lenguaje, codigo, donde, particion=None):
        nonlocal notas
        for c in comentarios(codigo, "dax" if lenguaje == "DAX" else "m"):
            if not c["es_codigo"]:
                notas += 1
                continue
            d = {"objeto": objeto, "lenguaje": lenguaje, "linea": c["linea"], "inicio": inicio(c["texto"]), "donde": donde,
                 "particion": particion}
            org = origen_m(c["texto"]) if lenguaje == "Power Query (M)" else {"conector": None}
            if org["conector"]:
                d["conexion"] = org
                d["que"] = f"Conexión desactivada: {org['conector']} · {org['detalle']}"
            elif lenguaje == "Power Query (M)":
                pasos = sorted(set(re.findall(r"\bTable\.\w+", c["texto"])))
                d["que"] = ("Paso desactivado: " + ", ".join(M_OPS.get(x, x) for x in pasos)) if pasos else "Código M desactivado"
            else:
                d["que"] = "Expresión DAX desactivada" + (" (comentario sin cierre: llega hasta el final)" if c.get("sin_cierre") else "")
            out.append(d)

    todas = a["consultas"] + a.get("compartidas", [])
    for i, q in enumerate(todas, 1):
        agregar(q["tabla"] + (" (consulta compartida)" if q.get("compartida") else ""), "Power Query (M)", q["codigo"],
                f"4.{i}", q["particion"])
    for t in inv.get("tablas", []):
        if t["auto"]:
            continue
        for p in t["particiones"]:
            if p["tipo"].startswith("calculated"):
                agregar(f"{t['tabla']} (tabla calculada)", "DAX", p.get("source") or "", "6.1", p["nombre"])
        for c in t["columnas"]:
            if c["calculada"]:
                agregar(ref_txt(t["tabla"], c["nombre"]), "DAX", c["expr"] or "", "6.1")
        for m_ in t["medidas"]:
            agregar(f"[{m_['nombre']}]", "DAX", m_["expr"] or "", "7")
    a["notas_comentario"] = notas
    return out


def _paso_ref(q, st):
    return f"paso {st['idx']} «{st['paso']}»"


def columnas_finales_m(q) -> list[str] | None:
    """Columnas que entrega una consulta escrita a mano (tabla embebida), siguiendo sus pasos: duplicar, renombrar, quitar,
    seleccionar y agregar. None si no se puede saber sin abrir la fuente."""
    e = tabla_embebida(q["codigo"])
    if not e or "error" in e:
        return None
    cols = list(e["columnas"])
    for st in q["pasos"][1:]:
        cod = st["codigo"]
        if st["op"] == "Duplicar columna":
            m = re.search(r'Table\.DuplicateColumn\s*\(\s*[^,]+,\s*"((?:[^"]|"")*)"\s*,\s*"((?:[^"]|"")*)"', "x(" + cod) or \
                re.search(r'^\s*[^,]+,\s*"((?:[^"]|"")*)"\s*,\s*"((?:[^"]|"")*)"', cod.split("(", 1)[-1])
            if m:
                cols.append(m.group(2))
        elif st["op"] == "Renombrado":
            ren = dict(st["renombres"])
            cols = [ren.get(c, c) for c in cols]
        elif st["op"] == "Eliminación de columnas":
            cols = [c for c in cols if c not in st["eliminadas"]]
        elif st["op"] == "Selección de columnas":
            cols = [c for c in cols if c in st["afecta"]]
        elif st["op"] == "Columna personalizada" and st["nuevas"]:
            cols.append(st["nuevas"][0])
    return cols


def revision_carga(inv, a) -> list[list]:
    """R68 — revisión automática de la carga (Power Query). Devuelve filas para la sección 16:
    1) filas anexadas (Table.Combine con una tabla escrita a mano): qué columnas no traen y que usan los pasos siguientes,
       qué filtro posterior puede dejarlas fuera y qué columnas del modelo solo traen ellas (y qué medidas las usan);
    2) dos o más tablas que leen la misma fuente; 3) columnas con posible dato personal cargadas, y cuáles no se usan;
    4) una columna quitada cuyo nombre toma después otra columna."""
    out = []
    dd = _modulo_diccionario()
    compartidas = {c["tabla"]: c for c in a.get("compartidas", [])}
    consultas = {q["tabla"]: q for q in a["consultas"]}
    n_4 = {q["tabla"]: i for i, q in enumerate(a["consultas"] + a.get("compartidas", []), 1)}
    tablas = {t["tabla"]: t for t in inv.get("tablas", [])}

    # 1) filas anexadas
    for q in a["consultas"]:
        for k, st in enumerate(q["pasos"]):
            if st["op"] != "Anexado":
                continue
            anexadas = [n for n in referencias_m(st["codigo"], list(compartidas) + list(consultas)) if n != q["tabla"]]
            for nombre in anexadas:
                origen_q = compartidas.get(nombre) or consultas.get(nombre)
                cols_anex = columnas_finales_m(origen_q) if origen_q else None
                if cols_anex is None:
                    continue
                disponibles, contaminadas, faltan_en, filtros = set(cols_anex), set(), [], []
                for st2 in q["pasos"][k + 1:]:
                    if st2["op"] == "Renombrado":
                        for viejo, nuevo in st2["renombres"]:
                            if viejo in disponibles:
                                disponibles.add(nuevo)
                            if viejo in contaminadas:
                                contaminadas.add(nuevo)
                    elif st2["op"] in ("Columna personalizada", "Combinar columnas", "Duplicar columna"):
                        textos = re.findall(r'"((?:[^"]|"")*)"', re.sub(r'#"(?:[^"]|"")*"', " ", st2["codigo"]))
                        if st2["op"] == "Duplicar columna" and len(textos) >= 2:  # (tabla, "origen", "nueva")
                            nuevas, refs = [textos[1]], [textos[0]]
                        elif st2["op"] == "Combinar columnas" and textos:  # la última cadena es el nombre de la columna nueva
                            nuevas, refs = [textos[-1]], [r for r in st2["afecta"] if r != textos[-1]]
                        else:
                            nuevas = st2["nuevas"] or []
                            refs = [r for r in st2["afecta"] if r not in nuevas]
                        faltan = [r for r in refs if r not in disponibles and r not in contaminadas]
                        for nv in nuevas:
                            disponibles.add(nv)
                            if faltan or set(refs) & contaminadas:
                                contaminadas.add(nv)
                        if faltan:
                            faltan_en.append((st2, faltan, nuevas))
                    elif st2["op"] == "Filtro de filas":
                        malas = [r for r in st2["afecta"] if r in contaminadas or r not in disponibles]
                        if malas:
                            filtros.append((st2, malas, "null" in st2["codigo"]))
                # columnas del modelo que solo traen las filas anexadas (M distingue mayúsculas: «Tabla» no es «tabla»)
                base = "\n".join(x["codigo"] for x in q["pasos"][:k]) + "\n".join(sql for _, sql in sql_nativo(q["codigo"]))
                solo = []
                for c in tablas[q["tabla"]]["columnas"]:
                    o = a["col_rows"][(q["tabla"], c["nombre"])]["origen"]
                    if not c["calculada"] and o in cols_anex and not re.search(r"(?<![\w.])" + re.escape(o) + r"(?!\w)", base):
                        usos = sorted({x[2] for x in a["consumers"].get(("col", q["tabla"], c["nombre"]), []) if x[0] == "measure"})
                        solo.append((c, usos, a["col_rows"][(q["tabla"], c["nombre"])]["estado"]))
                # nombres que solo difieren en mayúsculas (Table.Combine las une por nombre exacto)
                casos = {}
                for _, fl, _ in faltan_en:
                    for r in fl:
                        for c in cols_anex:
                            if c != r and c.lower() == r.lower():
                                casos[c] = r
                for f2, ml, _ in filtros:
                    for r in ml:
                        for c in cols_anex:
                            if c != r and c.lower() == r.lower():
                                casos[c] = r
                for c, _, _ in solo:
                    o = a["col_rows"][(q["tabla"], c["nombre"])]["origen"]
                    m = re.search(r"(?<![\w.])" + re.escape(o) + r"(?!\w)", base, re.I)
                    if m and m.group(0) != o:
                        casos[o] = m.group(0)
                if not (faltan_en or filtros or solo or casos):
                    continue
                partes = [f"«{q['tabla']}» anexa las filas de «{nombre}» ({_paso_ref(q, st)}, 4.{n_4[q['tabla']]})."]
                if casos:
                    partes.append("Nombres que solo cambian en mayúsculas: " + "; ".join(
                        f"«{nombre}» trae `{c}` y «{q['tabla']}» usa `{r}`" for c, r in sorted(casos.items())) +
                        ". Power Query distingue mayúsculas al anexar: quedan como columnas distintas y, en las filas anexadas, "
                        + ", ".join(f"`{r}`" for r in sorted(set(casos.values()))) + " vale vacío.")
                if faltan_en:
                    partes.append("Esas filas no traen columnas que usan los pasos siguientes, así que en ellas valen vacío: " + "; ".join(
                        f"{_paso_ref(q, s2)} usa {', '.join(f'`{x}`' for x in fl)}" + (f" para crear `{', '.join(nv)}`" if nv else "")
                        for s2, fl, nv in faltan_en[:4]) + ".")
                if filtros:
                    partes.append("Después, " + "; ".join(
                        f"{_paso_ref(q, s2)} filtra por {', '.join(f'`{x}`' for x in ml)}" +
                        (" y descarta los vacíos: puede dejar fuera todas las filas anexadas" if nul else "")
                        for s2, ml, nul in filtros) + ".")
                if solo:
                    partes.append("Columnas del modelo que solo traen las filas anexadas: " + "; ".join(
                        f"`{c['nombre']}`" + (f" (la usa {', '.join(u)})" if u else f" ({est.lower()})") for c, u, est in solo) + ".")
                usadas = sorted({u for _, us, _ in solo for u in us})
                grave = bool(filtros and any(nul for _, _, nul in filtros) and usadas) or bool(casos and filtros)
                out.append(["Riesgo", "Fuentes", " ".join(partes), "Modelo", "—", f"{q['tabla']}; {nombre}", "—",
                            f"Pasos de 4.{n_4[q['tabla']]} y de 4.{n_4.get(nombre, '?')}; contenido en 3.3",
                            "Medidas " + ", ".join(usadas) + " y sus tarjetas (10)" if usadas else f"Columnas de {q['tabla']} (6.1)",
                            ("Las medidas que suman columnas de las filas anexadas pueden mostrar vacío o menos de lo esperado; "
                             "no se ejecutó el modelo" if usadas else "Las filas anexadas pueden no llegar al modelo; no se ejecutó el modelo"),
                            "Alta" if grave else "Media",
                            f"Verificar en Power BI Desktop si «{q['tabla']}» tiene filas de «{nombre}» y confirmar con el dueño qué deben "
                            "aportar a las medidas", "Inferido"])

    # 2) misma fuente en dos o más tablas
    grupos = defaultdict(list)
    for q in a["consultas"]:
        o = origen_m(q["codigo"])
        if o["conector"] and o["navegacion"] and not sql_nativo(q["codigo"]):
            grupos[(o["conector"], o["detalle"], tuple(o["navegacion"]))].append(q["tabla"])
    for (con, det, _), ts in grupos.items():
        if len(ts) > 1:
            out.append(["Observación", "Fuentes", f"{len(ts)} tablas leen la misma fuente ({con} · {det}): " +
                        ", ".join(f"«{t}»" for t in ts) + ". Cada una la transforma con sus propios pasos (sección 4).",
                        "Modelo", "—", ", ".join(ts), "—", "Sección 3.1 y pasos de la sección 4", ", ".join(ts),
                        "Bajo: dos versiones del mismo dato pueden dar cifras distintas", "Baja",
                        "Confirmar con el dueño para qué sirve cada tabla que lee la misma fuente.", "Encontrado"])

    # 3) datos personales cargados
    if dd is not None:
        por_tabla = []
        for q in a["consultas"]:
            cols = [(c, a["col_rows"][(q["tabla"], c["nombre"])]) for c in tablas[q["tabla"]]["columnas"] if not c["calculada"]]
            pii = [(c, r) for c, r in cols if _pii(dd, r["origen"] if r["origen"] not in ("", "—") else c["nombre"]) != "—"]
            if pii:
                por_tabla.append((q["tabla"], pii))
        if por_tabla:
            sin_uso = sum(1 for _, ps in por_tabla for _, r in ps if r["estado"] == "Sin uso interno identificado")
            out.append(["Observación", "Datos", f"{len(por_tabla)} tabla(s) cargan columnas con posible dato personal (por el "
                        "nombre): " + "; ".join(f"«{t}»: " + ", ".join(
                            f"`{c['nombre']}`" + (" (sin uso)" if r["estado"] == "Sin uso interno identificado" else "")
                            for c, r in ps) for t, ps in por_tabla) +
                        (f". {sin_uso} de ellas no tienen uso interno identificado." if sin_uso else "."),
                        "Modelo", "—", ", ".join(t for t, _ in por_tabla), "—", "Sección 3.2 (posible dato personal) y Matriz A (6.1)",
                        "Columnas listadas", "El modelo guarda datos personales; los que no se usan no aportan al tablero",
                        "Media" if sin_uso else "Baja",
                        "Confirmar con el dueño qué datos personales necesita el tablero.", "Encontrado"])

    # 4) nombre reutilizado: se quita una columna y otra toma su nombre
    for q in a["consultas"]:
        quitadas = {}
        for st in q["pasos"]:
            for x in st.get("eliminadas") or []:
                quitadas[x] = st
            for viejo, nuevo in st.get("renombres") or []:
                if nuevo in quitadas and viejo != nuevo:
                    out.append(["Observación", "Datos", f"En «{q['tabla']}» la columna `{nuevo}` se quita ({_paso_ref(q, quitadas[nuevo])}) "
                                f"y luego `{viejo}` toma ese nombre ({_paso_ref(q, st)}): `{q['tabla']}[{nuevo}]` contiene lo que "
                                f"era `{viejo}`, no lo que su nombre sugiere.", "Modelo", "—", f"{q['tabla']}[{nuevo}]", "—",
                                f"Pasos de la sección 4.{n_4[q['tabla']]}", f"Columna {q['tabla']}[{nuevo}] (6.1)",
                                "Quien lea la columna puede tomarla por otro dato", "Baja",
                                f"Confirmar con el dueño qué representa `{q['tabla']}[{nuevo}]`.", "Encontrado"])
    return out


def tablas_puente(inv, a) -> dict:
    """Tablas sin ninguna columna «En uso» que conectan otras tablas por relaciones activas, al menos una en ambos
    sentidos: no se muestran en el tablero, pero un filtro sobre una de sus vecinas llega a las otras a través de ellas.
    {tabla: [tablas vecinas]}."""
    out = {}
    rel = [r for r in inv.get("relaciones", []) if r["activa"]]
    for t in inv.get("tablas", []):
        nombre = t["tabla"]
        if t["auto"] or any(a["col_rows"][(nombre, c["nombre"])]["estado"] == "En uso" for c in t["columnas"]):
            continue
        mias = [r for r in rel if nombre in (r["tabla_desde"], r["tabla_hacia"])
                and not (r["tabla_hacia"] if r["tabla_desde"] == nombre else r["tabla_desde"]).startswith(AUTO_DATE)]
        vecinas = sorted({r["tabla_hacia"] if r["tabla_desde"] == nombre else r["tabla_desde"] for r in mias})
        if len(vecinas) >= 2 and any(r["filtro"] == "bothDirections" for r in mias):
            out[nombre] = vecinas
    return out


# =============================================================================================
# Lectura del Markdown para validar
# =============================================================================================
def split_cells(line):
    parts = re.split(r"(?<!\\)\|", line.strip())
    return [p.strip().replace("\\|", "|") for p in parts[1:-1]]


def md_sections(md):
    secs = {}
    cur, buf = None, []
    for line in md.splitlines():
        m = re.match(r"^# (\d{1,2})\. (.+)$", line)
        if m:
            if cur is not None:
                secs[cur[0]] = (cur[1], buf)
            cur, buf = (int(m.group(1)), m.group(2).strip()), []
        elif cur is not None:
            buf.append(line)
    if cur is not None:
        secs[cur[0]] = (cur[1], buf)
    return secs


def md_tables(lines):
    out, i = [], 0
    while i < len(lines) - 1:
        if lines[i].startswith("|") and re.match(r"^\|\s*:?-", lines[i + 1]):
            hdr = split_cells(lines[i])
            rows, j = [], i + 2
            while j < len(lines) and lines[j].startswith("|"):
                rows.append(split_cells(lines[j]))
                j += 1
            out.append((hdr, rows))
            i = j
        else:
            i += 1
    return out


def col_values(tables, header, require=None):
    vals = []
    for hdr, rows in tables:
        if header in hdr and (require is None or require in hdr):
            k = hdr.index(header)
            vals += [r[k] for r in rows if k < len(r)]
    return vals


def validate(md: str, pbip: Path | None):
    err, warn = [], []
    secs = md_sections(md)
    nums = sorted(secs)
    order = [int(m.group(1)) for m in re.finditer(r"^# (\d{1,2})\. ", md, re.M)]
    if order != list(range(len(SECCIONES))):
        err.append(f"Secciones: se esperan 0–{len(SECCIONES) - 1} en orden; encontradas {order}.")
    for n in nums:
        if n < len(SECCIONES) and not secs[n][0].lower().startswith(SECCIONES[n].lower()[:12]):
            warn.append(f"Sección {n} titulada «{secs[n][0]}»; se esperaba «{SECCIONES[n]}».")
    lines = md.splitlines()
    en_datos = False  # 3.3 copia datos de tablas embebidas: ahí no se buscan conteos aproximados ni IDs truncados
    en_codigo = False  # tampoco dentro de bloques de código (M, DAX, SQL): son copia literal del PBIP
    for i, line in enumerate(lines, 1):
        if line.startswith("```"):
            en_codigo = not en_codigo
        if line.startswith("#") and not en_codigo:
            en_datos = line.startswith("## 3.3 ") or (en_datos and line.startswith("### "))
        for m in IA.finditer(line):
            err.append(f"Línea {i}: marcador pendiente {m.group(0)[:80]}")
        if "[Completar" in line:
            err.append(f"Línea {i}: marcador de plantilla «[Completar]».")
        if en_datos or en_codigo:
            continue
        m = APROX.search(line)
        if m and not line.startswith(("```", "    ")):
            err.append(f"Línea {i}: conteo aproximado «{m.group(0)}» (R17).")
        m = TRUNC.search(line)
        if m:
            err.append(f"Línea {i}: ID truncado «{m.group(0)}» (R12).")
    head = {k: (re.search(rf"^> {k}:\s*(.+)$", md, re.M) or [None, None])[1] for k in ("Estado", "census_id", "Fecha y hora de ejecución", "Tipo de CENSO")}
    if head["Estado"] not in CAT["estado_censo"]:
        err.append(f"Encabezado: estado «{head['Estado']}» fuera de CAT-07.")
    if not head["census_id"] or not CID.match(head["census_id"].strip()):
        err.append(f"Encabezado: census_id «{head['census_id']}» inválido.")
    if not head["Fecha y hora de ejecución"] or not FECHA.match(head["Fecha y hora de ejecución"].strip()):
        err.append("Encabezado: fecha y hora deben ser ISO con zona horaria.")
    if head["Tipo de CENSO"] not in CAT["tipo_censo"]:
        err.append(f"Encabezado: tipo «{head['Tipo de CENSO']}» fuera de CAT-08.")
    for lbl in ("Correo de quien realiza el CENSO", "Correo del dueño/responsable del tablero"):
        m = re.search(rf"\*\*{re.escape(lbl)}:\*\*\s*(\S+)", md)
        if not m or not EMAIL.match(m.group(1)):
            err.append(f"Sección 0: falta un correo válido en «{lbl}» (R02).")
    T = {n: md_tables(secs[n][1]) for n in nums}
    for n, tabs in T.items():
        for hdr, rows in tabs:
            if "Estado de uso" in hdr:
                k = hdr.index("Estado de uso")
                for r in rows:
                    v = r[k] if k < len(r) else ""
                    # 6.2 resume el estado de las columnas de cada tabla de fecha: «En uso 3, Uso técnico 4» o «Uso técnico 7»
                    resumen = n == 6 and all(re.fullmatch(r"(.+) \d+", p) and re.fullmatch(r"(.+) \d+", p).group(1) in CAT["estado_uso"]
                                             for p in v.split(", "))
                    if v not in CAT["estado_uso"] and not resumen:
                        err.append(f"Sección {n}: estado de uso «{v}» fuera de CAT-02 (fila {r[0]}).")
            present = [c for c in CLASES if c in hdr]
            if present and "Estado de uso" in hdr and "column_id" in hdr:
                for r in rows:
                    vals = {c: r[hdr.index(c)] for c in present}
                    for c, v in vals.items():
                        if not re.fullmatch(r"\d+|NA|NV|P", v):
                            err.append(f"Sección 6: valor «{v}» en clase {c} de {r[1]} (use número, NA, NV o P).")
                    if r[hdr.index("Estado de uso")] == "Sin uso interno identificado":
                        bad = [c for c in OBLIGATORIAS if c in vals and vals[c] not in ("0", "NA")]
                        if bad:
                            err.append(f"Sección 6: {r[1]} está «Sin uso interno identificado» con clases {bad} no revisadas o con referencias (R22).")
    for hdr, rows in T.get(10, []):  # cada tarjeta lleva su interpretación (la IA no puede dejar ninguna en blanco)
        if "Interpretación funcional" in hdr and "visual_id" in hdr:
            k, kv, kt = hdr.index("Interpretación funcional"), hdr.index("visual_id"), hdr.index("Título") if "Título" in hdr else 0
            for r in rows:
                if k < len(r) and r[k].strip() in ("", "—", "-"):
                    err.append(f"Sección 10: la tarjeta {r[kv]} · {r[kt]} no tiene «Interpretación funcional».")
    for hdr, rows in T.get(16, []):
        if "Punto de revisión" not in hdr:
            continue
        ix = {h: i for i, h in enumerate(hdr)}
        for r in rows:
            g = lambda h: r[ix[h]] if h in ix and ix[h] < len(r) else ""  # noqa: E731
            for h, cat in (("Tipo", "tipo_hallazgo"), ("Prioridad", "prioridad"), ("Estado", "estado_punto"), ("Certeza", "certeza")):
                if g(h) not in CAT[cat]:
                    err.append(f"Sección 16 {r[0]}: {h} «{g(h)}» fuera de catálogo.")
            m = VERBOS.search(g("Punto de revisión"))
            if m:
                err.append(f"Sección 16 {r[0]}: verbo de cambio «{m.group(0)}» en el punto de revisión (R47).")
            if not re.match(r"^[HV]-A\d+$", r[0]):
                citas = sorted({x for c in r[1:] for x in re.findall(r"\b[HV]-A\d{2}\b", c)})
                if citas:
                    err.append(f"Sección 16 {r[0]}: cita {', '.join(citas)}; si es el mismo asunto, ajuste esa fila en vez de crear otra (R45).")
    if 17 in secs:
        lim = []
        for line in secs[17][1]:
            if line.startswith("## 17.2"):
                break
            m = re.match(r"^(\d+)\. (.*)$", line)
            if m:
                lim.append((int(m.group(1)), m.group(2)))
        std = lim[:LIM_ESTANDAR]
        for n_, txt in lim[LIM_ESTANDAR:]:
            if re.search(r"\b[HV]-A?\d{2}\b", txt):
                err.append(f"Sección 17.1, limitación {n_}: cita un hallazgo o vacío; los problemas del tablero van solo en la sección 16 (R49).")
            a_ = _palabras(txt)
            for m_, base in std:
                b_ = _palabras(base)
                if a_ and b_ and len(a_ & b_) / min(len(a_), len(b_)) >= 0.5:
                    warn.append(f"Sección 17.1, limitación {n_}: se parece a la limitación estándar {m_} "
                                f"(comparten: {', '.join(sorted(a_ & b_))}); si dice lo mismo, quítela (R49).")
                    break
    if 6 in secs and 14 in secs:  # R51: interpretación coherente con 6.1
        est, tb = {}, None
        for line in secs[6][1]:
            m = re.match(r"^### (.+?) \(\d+ columnas\)", line)
            if m:
                tb = m.group(1)
            elif tb and line.startswith("| ") and not line.startswith("| column_id") and not line.startswith("|---"):
                c = split_cells(line)
                if len(c) >= 15 and c[-2] in CAT["estado_uso"]:
                    est[f"{tb}[{c[1]}]"] = c[-2]
        for h, rows in md_tables(secs[14][1]):
            if "rule_id" not in h:
                continue
            for r in rows:
                m = re.match(r"^`?([^`\[]+\[[^\]]+\])`? \(6\.1\)", r[2])
                if not m or r[3] in ("—", ""):
                    continue
                ref = m.group(1)
                if est.get(ref) == "Sin uso interno identificado" and "sin uso" not in r[3].lower():
                    warn.append(f"Sección 14, {r[0]}: {ref} figura «Sin uso interno identificado» en 6.1, pero la interpretación no lo dice; "
                                "no describa un uso que el censo no encontró (R51).")
                if r[4].startswith("Encontrado") and "Inferido" not in r[4]:
                    warn.append(f"Sección 14, {r[0]}: la expresión de {ref} está en 6.1, pero su significado de negocio es Inferido; "
                                "use «Inferido» salvo que el PBIP lo documente (R51).")
    if pbip:
        inv = read_pbip(pbip)
        def comp(label, src, dst):
            src, dst = set(src), set(dst)
            if src - dst:
                err.append(f"Conciliación {label}: {len(src - dst)} en el PBIP sin registro en el documento: {sorted(src - dst)[:6]}")
            if dst - src:
                err.append(f"Conciliación {label}: {len(dst - src)} en el documento que no existen en el PBIP: {sorted(dst - src)[:6]}")
        comp("visuales", [v["visual_id"] for v in inv["visuales"]], col_values(T.get(9, []), "visual_id", "Tipo"))
        comp("páginas", [p["page_id"] for p in inv["paginas"]], col_values(T.get(8, []), "page_id", "Página"))
        auto_ids = [x.split("=", 1)[1] for s in col_values(T.get(6, []), "column_id por columna") for x in s.split("; ") if "=" in x]
        comp("columnas", [c["column_id"] for t in inv["tablas"] for c in t["columnas"]], col_values(T.get(6, []), "column_id") + auto_ids)
        comp("medidas", [m["measure_id"] for t in inv["tablas"] for m in t["medidas"]], col_values(T.get(7, []), "measure_id"))
        comp("tablas", [t["table_id"] for t in inv["tablas"]], col_values(T.get(5, []), "table_id") + col_values(T.get(6, []), "table_id"))
        comp("relaciones", [r["relationship_id"] for r in inv["relaciones"]], col_values(T.get(5, []), "relationship_id"))
        comp("bookmarks", [b["bookmark_id"] for b in inv["bookmarks"]], col_values(T.get(12, []), "bookmark_id", "Nombre"))
        comp("recursos", [r["resource_id"] for r in inv["recursos"]], col_values(T.get(13, []), "resource_id"))
        nf = len(col_values(T.get(11, []), "filter_id"))
        if nf != len(inv["filtros"]):
            err.append(f"Conciliación filtros: PBIP {len(inv['filtros'])}, documento {nf}.")
        ni = len(col_values(T.get(11, []), "Visual origen"))
        if ni != len(inv["interacciones"]):
            err.append(f"Conciliación interacciones: PBIP {len(inv['interacciones'])}, documento {ni}.")
        hu = cv.leer_huella(md)
        if hu and hu != cv.huella(pbip)[0]:
            err.append("Huella del PBIP distinta a la del censo: el tablero se modificó o se guardó después del borrador. "
                       "Guarde la versión y ejecute un censo nuevo (R53).")
    else:
        warn.append("Sin --pbip no se concilia contra la fuente; no use «Completado y validado».")
        if head["Estado"] == "Completado y validado":
            err.append("«Completado y validado» exige validar con --pbip.")
    if not cv.leer_huella(md):
        warn.append("El encabezado no tiene «Huella del PBIP» (censo anterior a v2.3): `vigencia` no podrá confirmarlo; "
                    "se agrega con `iniciar-validacion` o con un censo nuevo (R53).")
    mails = re.findall(r"\*\*Correo[^*]+:\*\*\s*(\S+)", md)
    mismo = len(mails) > 1 and mails[0].lower() == mails[1].lower()
    pend = []
    for hdr, rows in T.get(14, []):
        if "rule_id" not in hdr or "Validación del dueño" not in hdr:
            continue
        ix = {h: i for i, h in enumerate(hdr)}
        for r in rows:
            val, cer = r[ix["Validación del dueño"]], r[ix["Certeza"]]
            resp = r[ix["Respuesta del dueño"]] if "Respuesta del dueño" in ix else "—"
            if val not in CAT["estado_punto"] | {"No requerida"}:
                err.append(f"Sección 14, {r[0]}: «Validación del dueño» = «{val}» (use «No requerida» o un valor de CAT-11).")
            elif val == "No requerida" and "Inferido" in cer:
                err.append(f"Sección 14, {r[0]}: es Inferida y no puede ser «No requerida»; queda «Pendiente de validación» hasta que el dueño responda (R55).")
            if val in cv.RESUELTOS and resp in ("—", ""):
                err.append(f"Sección 14, {r[0]}: «{val}» sin respuesta del dueño registrada (R55).")
            if val == cv.PENDIENTE:
                pend.append((14, r[0], resp))
    for hdr, rows in T.get(16, []):
        if "Punto de revisión" not in hdr:
            continue
        ix = {h: i for i, h in enumerate(hdr)}
        for r in rows:
            est = r[ix["Estado"]]
            resp = r[ix["Respuesta del dueño"]] if "Respuesta del dueño" in ix else "—"
            if est in cv.RESUELTOS and resp in ("—", ""):
                err.append(f"Sección 16, {r[0]}: «{est}» sin respuesta del dueño registrada (R55).")
            if est == cv.PENDIENTE:
                pend.append((16, r[0], resp))
    tipo_ = head.get("Tipo de CENSO")
    delegada = "**Validación sin ser el dueño:** Sí" in md
    if tipo_ == "Validación" and not mismo and not delegada:
        err.append("Validación hecha por alguien que no es el dueño sin la aceptación registrada en la sección 0; "
                   "use `iniciar-validacion --acepta-validar-sin-ser-dueno` (R58).")
    if mismo or tipo_ == "Validación":
        sin = [f"{n}·{i}" for n, i, resp in pend if resp in ("—", "")]
        if sin:
            err.append(f"{'Quien realiza el censo es el dueño' if mismo else 'En una Validación'}: cada punto pendiente debe tener su respuesta o la constancia de que se "
                       f"preguntó (R55, R58). Sin respuesta: {', '.join(sin[:12])}{' …' if len(sin) > 12 else ''}")
    if head["Estado"] == "Completado y validado" and pend:
        err.append(f"«Completado y validado» exige que no queden puntos «Pendiente de validación» en 14 y 16 (R56); quedan {len(pend)}.")
    return err, warn, head


# =============================================================================================
# CLI
# =============================================================================================
LIM_ESTANDAR = 5  # limitaciones que escribe el script en 17.1
_STOP = {"para", "como", "esta", "este", "estos", "esas", "esos", "solo", "sobre", "entre", "desde", "pero", "porque", "queda",
         "sujeto", "directamente", "tablero", "censo"}


def _palabras(t):
    import unicodedata
    t = unicodedata.normalize("NFKD", t.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    return {w for w in re.findall(r"[a-z]{4,}", t) if w not in _STOP}


def need_emails(args):
    bad = [l for l, v in (("--correo-ejecutor", args.correo_ejecutor), ("--correo-dueno-tablero", args.correo_dueno_tablero))
           if not v or not EMAIL.match(v.strip())]
    if bad:
        print("CENSO BLOQUEADO (R02): faltan correos válidos en " + ", ".join(bad) + ".", file=sys.stderr)
        sys.exit(2)


def report(err, warn):
    for x in warn:
        print("ADVERTENCIA: " + x)
    for x in err:
        print("ERROR: " + x)
    print(f"Errores: {len(err)} · Advertencias: {len(warn)}")


def _rutas(md_path: Path):
    """Rutas del censo vigente, borradores, registro de cambios y archivo de versiones a partir de cualquier archivo del BI."""
    base = md_path.name.replace(" - censo.borrador.md", "").replace(" - censo.md", "")
    d = md_path.parent
    return {"bi": base, "vigente": d / f"{base} - censo.md", "borrador": d / f"{base} - censo.borrador.md",
            "cambios": d / f"{base} - cambios.md", "cambios_b": d / f"{base} - cambios.borrador.md",
            "versiones": d / "versiones", "historial": d / "historial-censos.md"}


def _ids(md):
    return set(re.findall(r"\b[0-9a-f]{20}\b|\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", md))


def _historial(hist: Path, valores: dict):
    hdr = ["census_id", "Fecha y hora de ejecución", "Tipo", "Versión analizada", "Huella del PBIP", "census_id anterior", "Alcance",
           "Correo ejecutor", "Correo dueño", "Estado", "Pendientes de validación", "Archivo", "Versión del ritual", "Validador", "Observaciones"]
    if hist.exists():
        for line in hist.read_text(encoding="utf-8").splitlines():
            if line.startswith("| census_id |"):
                hdr = split_cells(line)
                break
    else:
        hist.write_text("# Historial de ejecuciones del CENSO\n\nAppend-only (R38): no editar ni borrar filas.\n\n"
                        "| " + " | ".join(hdr) + " |\n|" + "|".join("---" for _ in hdr) + "|\n", encoding="utf-8")
    with hist.open("a", encoding="utf-8") as fh:
        fh.write("| " + " | ".join(cell(valores.get(h, "—")) for h in hdr) + " |\n")


def _dueno(md: str):
    m = re.search(r"\*\*Correo del dueño/responsable del tablero:\*\*\s*(\S+)", md)
    return m.group(1).strip().lower() if m else None


def _revisor(args, md: str):
    """Correo de quien revisa (R57). Devuelve (correo, rol)."""
    c = (getattr(args, "correo_revisor", None) or "").strip().lower()
    if not EMAIL.match(c):
        print("REVISIÓN BLOQUEADA (R57): indique el correo de quien revisa el censo con --correo-revisor.", file=sys.stderr)
        sys.exit(2)
    return c, ("dueño del tablero" if c == _dueno(md) else "no es el dueño")


def _log_revision(md_path: Path, correo: str, rol: str, comando: str, cid, resultado: str):
    """Agrega una fila a revisiones-censo.md de la carpeta del BI (append-only, R57). No registra en examples/."""
    if md_path.parent.name == "examples":
        return
    f = md_path.parent / "revisiones-censo.md"
    if not f.exists():
        f.write_text("# Registro de revisiones del CENSO\n\nAppend-only (R57): una fila por consulta o revisión de un censo de esta carpeta.\n\n"
                     "| Fecha y hora | Correo de quien revisa | Rol | Comando | census_id | Resultado |\n|---|---|---|---|---|---|\n", encoding="utf-8")
    with f.open("a", encoding="utf-8") as fh:
        fh.write("| " + " | ".join(cell(x) for x in (datetime.now().astimezone().isoformat(timespec="seconds"), correo, rol, comando,
                                                       cid or "—", resultado)) + " |\n")


def fichas_validacion(md: str):
    """Datos de cada punto «Pendiente de validación» (14 y 16), ordenados para presentarlos uno por uno (R59)."""
    secs, lines = md_sections(md), md.split("\n")
    def linea(rid):
        for k, l in enumerate(lines, 1):
            if l.startswith(f"| {rid} |"):
                return k
        return 0
    orden = {"Alta": 0, "Media": 2, "Baja": 3}
    out = []
    for hdr, rows in md_tables(secs.get(16, ("", []))[1]):
        if "Punto de revisión" not in hdr:
            continue
        g = lambda r, c: r[hdr.index(c)] if c in hdr else "—"  # noqa: E731
        for r in rows:
            if g(r, "Estado") != "Pendiente de validación":
                continue
            out.append((orden.get(g(r, "Prioridad"), 2), {
                "ID": r[0], "Sección": "16", "Línea": linea(r[0]), "Tipo": g(r, "Tipo"), "Categoría": g(r, "Categoría"),
                "Prioridad": g(r, "Prioridad"), "Qué se encontró": g(r, "Descripción concreta"),
                "Dónde": g(r, "Página y objeto") + (f" · objetos: {g(r, 'visual_id / object_id (con nombre)')}" if g(r, "visual_id / object_id (con nombre)") != "—" else ""),
                "Evidencia": g(r, "Evidencia exacta") + f" (certeza: {g(r, 'Certeza')})", "Qué depende de esto": g(r, "Objetos afectados y dependencias"),
                "Impacto": g(r, "Impacto"), "Qué hay que confirmar": g(r, "Punto de revisión")}))
    for hdr, rows in md_tables(secs.get(14, ("", []))[1]):
        if "rule_id" not in hdr or "Validación del dueño" not in hdr:
            continue
        for r in rows:
            if r[hdr.index("Validación del dueño")] != "Pendiente de validación":
                continue
            out.append((1, {"ID": r[0], "Sección": "14", "Línea": linea(r[0]), "Tipo": "Regla de negocio inferida", "Categoría": "Regla de negocio",
                            "Prioridad": "—", "Qué se encontró": r[1], "Dónde": r[2], "Evidencia": f"{r[2]} (certeza: {r[4]})",
                            "Qué depende de esto": "—", "Impacto": "Si la interpretación no es correcta, los cortes y KPIs que usan esta regla se leerían con otro significado.",
                            "Qué hay que confirmar": "¿Es correcta esta interpretación? " + r[3]}))
    return [x for _, x in sorted(out, key=lambda x: x[0])]


def main():
    ap = argparse.ArgumentParser(description=f"CENSO BI — ritual AI-DLC v{RITUAL}")
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("borrador")
    b.add_argument("--pbip", type=Path, required=True)
    b.add_argument("--salida", type=Path, required=True)
    b.add_argument("--version", required=True)
    b.add_argument("--tipo", required=True, choices=sorted(CAT["tipo_censo"]))
    b.add_argument("--census-anterior")
    b.add_argument("--pbip-guardado-confirmado", action="store_true",
                   help="Obligatorio en Actualización: el usuario confirmó que guardó el PBIP de la versión nueva en la ruta indicada (R54).")
    b.add_argument("--correo-ejecutor")
    b.add_argument("--correo-dueno-tablero")
    pe = sub.add_parser("pendientes")
    pe.add_argument("--markdown", type=Path, required=True)
    pe.add_argument("--correo-revisor", required=True, help="Correo de quien revisa (R57)")
    c = sub.add_parser("comparar")
    c.add_argument("--borrador", type=Path, required=True)
    c.add_argument("--origen", required=True,
                   help="Origen del cambio: «DLC de modificación <ID>», «DLC de depuración <ID>», «Validación con el dueño» o «No informado».")
    iv = sub.add_parser("iniciar-validacion")
    iv.add_argument("--markdown", type=Path, required=True, help="Censo vigente")
    iv.add_argument("--pbip", type=Path, required=True)
    iv.add_argument("--correo-revisor", required=True, help="Correo de quien inicia la validación (R57)")
    iv.add_argument("--acepta-validar-sin-ser-dueno", action="store_true",
                    help="La persona, sin ser el dueño, confirmó que conoce las respuestas y acepta iniciar la validación (R58)")
    gv = sub.add_parser("guia-validacion")
    gv.add_argument("--markdown", type=Path, required=True, help="Censo o borrador de validación")
    gv.add_argument("--correo-revisor", required=True, help="Correo de quien revisa (R57)")
    v = sub.add_parser("validar")
    v.add_argument("--markdown", type=Path, required=True)
    v.add_argument("--pbip", type=Path)
    v.add_argument("--correo-revisor", required=True, help="Correo de quien revisa (R57)")
    r = sub.add_parser("registrar")
    r.add_argument("--markdown", type=Path, required=True)
    r.add_argument("--pbip", type=Path, required=True)
    r.add_argument("--alcance", default="Censo completo del PBIP con censo.py")
    r.add_argument("--observaciones", default="")
    r.add_argument("--sin-diccionario", action="store_true",
                   help="No actualizar el diccionario de datos al registrar (solo para pruebas; R60)")
    vg = sub.add_parser("vigencia")
    vg.add_argument("--markdown", type=Path, required=True, help="Censo vigente")
    vg.add_argument("--versiones", type=Path, required=True, help="Carpeta 01_bi/01_versiones")
    vg.add_argument("--correo-revisor", required=True, help="Correo de quien revisa (R57)")
    i = sub.add_parser("inventario")
    i.add_argument("--pbip", type=Path, required=True)
    i.add_argument("--salida-json", type=Path, required=True)
    args = ap.parse_args()

    if args.cmd == "borrador":
        need_emails(args)
        if not args.pbip.is_dir() or not any(args.pbip.glob("*.pbip")):
            sys.exit(f"CENSO BLOQUEADO (R54): no hay un PBIP guardado en {args.pbip} (falta la carpeta o el archivo .pbip).")
        bi = args.pbip.name
        R_ = _rutas(args.salida / f"{bi} - censo.md")
        if args.tipo == "Validación":
            sys.exit("Una Validación no genera borrador: use `censo.py iniciar-validacion --markdown <censo vigente> --pbip <PBIP>` (R55).")
        if args.version in cv.CARPETAS_TRABAJO or args.pbip.parent.name in cv.CARPETAS_TRABAJO:
            sys.exit(f"CENSO BLOQUEADO (R54): «{args.pbip.parent.name}» es una copia de trabajo, no una versión del tablero. "
                     "Guarde el tablero terminado como versión nueva en 01_versiones/<versión>/<BI> y cense esa versión.")
        args.huella, args.huella_n = cv.huella(args.pbip)
        if args.tipo == "Inicial" and R_["vigente"].exists():
            sys.exit("Ya existe un censo de este BI: use --tipo Actualización (versión nueva del PBIP) o `iniciar-validacion` (mismo PBIP).")
        if args.tipo == "Actualización":
            if not R_["vigente"].exists():
                sys.exit("No hay censo vigente que actualizar: use --tipo Inicial.")
            if not args.pbip_guardado_confirmado:
                sys.exit(f"CENSO BLOQUEADO (R54): confirme con el usuario que guardó el PBIP de la versión «{args.version}» en {args.pbip} "
                         "y repita el comando con --pbip-guardado-confirmado.")
            if args.pbip.parent.name != args.version:
                sys.exit(f"CENSO BLOQUEADO (R54): la ruta del PBIP está en la carpeta «{args.pbip.parent.name}», pero --version es "
                         f"«{args.version}». Cada versión se guarda en 01_versiones/<versión>/<BI>.")
            vig = R_["vigente"].read_text(encoding="utf-8")
            if cv.cabecera(vig, "Versión analizada") == args.version:
                sys.exit(f"CENSO BLOQUEADO (R54): la versión «{args.version}» ya está censada. Si el PBIP cambió, guárdelo como una versión "
                         "nueva en 01_versiones; si no cambió, use `iniciar-validacion`.")
            if cv.leer_huella(vig) == args.huella:
                sys.exit("CENSO BLOQUEADO (R54): el PBIP de la versión nueva es idéntico al del censo vigente (misma huella). "
                         "Confirme que guardó los cambios en la ruta de la versión nueva.")
            args.census_anterior = args.census_anterior or cv.cabecera(vig, "census_id")
        inv = read_pbip(args.pbip)
        an = analyze(inv)
        now = datetime.now().astimezone()
        census_id = now.strftime("%Y%m%dT%H%M%S-") + (re.sub(r"[^a-z0-9]+", "-", bi.lower()).strip("-") or "bi")
        md = render(inv, an, args, census_id, now.isoformat(timespec="seconds"))
        args.salida.mkdir(parents=True, exist_ok=True)
        dst = R_["borrador"] if R_["vigente"].exists() else R_["vigente"]
        if dst.exists():
            sys.exit(f"Ya hay un borrador sin cerrar: {dst.name}. Ciérrelo con `registrar` o bórrelo a mano antes de generar otro.")
        dst.write_text(md, encoding="utf-8")
        print(f"Borrador escrito: {dst}")
        print(f"Tamaño: {len(md.encode()) // 1024} KB · {md.count(chr(10))} líneas · marcadores [IA] pendientes: {len(IA.findall(md))}")
        print(f"Objetos: {len(inv['visuales'])} visuales, {sum(len(t['columnas']) for t in inv['tablas'])} columnas, "
              f"{sum(len(t['medidas']) for t in inv['tablas'])} medidas, {len(inv['bookmarks'])} bookmarks, {len(inv['recursos'])} recursos.")
        if dst == R_["borrador"]:
            print(f"Siguiente paso: python scripts/censo.py comparar --borrador \"{dst}\" --origen \"...\"")
        else:
            print(f"Siguiente paso: python scripts/censo.py pendientes --markdown \"{dst}\"")
    elif args.cmd == "iniciar-validacion":
        R_ = _rutas(args.markdown)
        if R_["borrador"].exists():
            sys.exit(f"Ya hay un borrador sin cerrar: {R_['borrador'].name}.")
        md = R_["vigente"].read_text(encoding="utf-8")
        correo, rol = _revisor(args, md)
        dueno = _dueno(md)
        if rol != "dueño del tablero" and not args.acepta_validar_sin_ser_dueno:
            _log_revision(R_["vigente"], correo, rol, "iniciar-validacion", cv.cabecera(md, "census_id"), "Bloqueada: sin aceptación (R58)")
            sys.exit(f"VALIDACIÓN BLOQUEADA (R58): {correo} no es el dueño del tablero ({dueno}). Pregunte a la persona si conoce las "
                     "respuestas de los puntos pendientes y si acepta iniciar la validación sin ser el dueño; solo con su aceptación, "
                     "repita el comando con --acepta-validar-sin-ser-dueno.")
        hu, n_ = cv.huella(args.pbip)
        prev = cv.leer_huella(md)
        if prev and prev != hu:
            sys.exit("El PBIP cambió respecto al censo vigente (huella distinta): corresponde un censo de tipo Actualización, no una Validación (R53).")
        now = datetime.now().astimezone()
        cid_old = cv.cabecera(md, "census_id")
        cid = now.strftime("%Y%m%dT%H%M%S-") + cid_old.split("-", 1)[1]
        md = re.sub(r"^> Estado:.*$", "> Estado: [IA: valor de CAT-07 al cerrar la validación]", md, count=1, flags=re.M)
        md = re.sub(r"^> census_id:.*$", f"> census_id: {cid}", md, count=1, flags=re.M)
        md = re.sub(r"^> Fecha y hora de ejecución:.*$", f"> Fecha y hora de ejecución: {now.isoformat(timespec='seconds')}", md, count=1, flags=re.M)
        md = re.sub(r"^> Tipo de CENSO:.*$", "> Tipo de CENSO: Validación", md, count=1, flags=re.M)
        md = re.sub(r"^> Versión del ritual:.*$", f"> Versión del ritual: {RITUAL}", md, count=1, flags=re.M)
        md = re.sub(r"^- \*\*Correo de quien realiza el CENSO:\*\*.*$", f"- **Correo de quien realiza el CENSO:** {correo}", md, count=1, flags=re.M)
        if rol != "dueño del tablero":
            md = re.sub(r"^(- \*\*Correo del dueño/responsable del tablero:\*\*.*)$",
                        rf"\1\n- **Validación sin ser el dueño:** Sí — {correo} declaró conocer las respuestas y aceptó iniciar la validación "
                        rf"sin ser el dueño ({now.isoformat(timespec='seconds')}) (R58).", md, count=1, flags=re.M)
        if not prev:
            md = re.sub(r"^(> Versión analizada:.*\n>)$", rf"\1\n> Huella del PBIP: {hu} ({n_} archivos)\n>", md, count=1, flags=re.M)
        md = re.sub(r"^\| census_id \| [^|]+ \|$", f"| census_id | {cid} |", md, count=1, flags=re.M)
        md = re.sub(r"^\| census_id del censo anterior \| [^|]+ \|$", f"| census_id del censo anterior | {cid_old} |", md, count=1, flags=re.M)
        md = re.sub(r"(## 18\.2 Estado final\n\n)[\s\S]*?(?=\n# |\Z)", r"\1[IA: 1–3 frases que justifiquen el estado tras la validación con el dueño.]\n", md, count=1)
        R_["borrador"].write_text(md, encoding="utf-8")
        p = cv.pendientes_validacion(md, md_sections, md_tables)
        _log_revision(R_["vigente"], correo, rol, "iniciar-validacion", cid,
                      f"Validación iniciada por el dueño; {len(p)} puntos" if rol == "dueño del tablero"
                      else f"Validación iniciada sin ser el dueño (aceptada, R58); {len(p)} puntos")
        print(f"Quien valida: {correo} ({rol}{'; aceptó validar sin ser el dueño' if rol != 'dueño del tablero' else ''})")
        print(f"Borrador de validación: {R_['borrador']}")
        print(f"Puntos por validar con el dueño: {len(p)}")
        for x in p:
            print("  " + x)
        print(f"Siguiente paso: python scripts/censo.py guia-validacion --markdown \"{R_['borrador']}\" --correo-revisor \"{correo}\" "
              "y presentar los puntos uno por uno (R59). Al terminar:")
        print(f"python scripts/censo.py comparar --borrador \"{R_['borrador']}\" "
              "--origen \"Validación con el dueño\"")
    elif args.cmd == "comparar":
        R_ = _rutas(args.borrador)
        nue = args.borrador.read_text(encoding="utf-8")
        ant = R_["vigente"].read_text(encoding="utf-8")
        if cv.cabecera(nue, "Tipo de CENSO") != "Validación":
            nue, inf = cv.trasladar(ant, nue, md_sections, md_tables, cell, _ids(nue))
            args.borrador.write_text(nue, encoding="utf-8")
            for x in inf:
                print(x)
            guia = cv.guia_marcadores(ant, nue, IA)
            if guia:
                print("Marcadores de la IA: puede reutilizar el texto del censo vigente si los cambios no lo afectan:")
                for x in guia:
                    print("  " + x)
        bloque = cv.bloque_cambios(ant, nue, args.origen, md_sections, md_tables, cell, tabla)
        R_["cambios_b"].write_text(bloque, encoding="utf-8")
        nobj = len(cv.comparar_objetos(ant, nue, md_sections, md_tables))
        print(f"Bloque de cambios escrito: {R_['cambios_b'].name} ({nobj} objetos con cambios). Se agrega a «{R_['cambios'].name}» al registrar.")
    elif args.cmd == "pendientes":
        md = args.markdown.read_text(encoding="utf-8")
        correo, rol = _revisor(args, md)
        sec, n = "?", 0
        for k, line in enumerate(md.splitlines(), 1):
            m = re.match(r"^#{1,3} (.+)$", line)
            if m:
                sec = m.group(1)[:50]
            for x in IA.finditer(line):
                n += 1
                print(f"línea {k} · {sec} · {x.group(0)}")
        print(f"Marcadores pendientes: {n}")
        p = cv.pendientes_validacion(md, md_sections, md_tables)
        print(f"Puntos «Pendiente de validación» con el dueño: {len(p)}")
        for x in p:
            print("  " + x)
        _log_revision(args.markdown, correo, rol, "pendientes", cv.cabecera(md, "census_id"), f"{n} marcadores; {len(p)} puntos pendientes con el dueño")
    elif args.cmd == "guia-validacion":
        md = args.markdown.read_text(encoding="utf-8")
        correo, rol = _revisor(args, md)
        fx = fichas_validacion(md)
        print(f"Puntos por validar: {len(fx)} · orden: prioridad Alta, reglas inferidas, Media, Baja (R59).")
        print(f"Quien responde: {correo} ({rol}). Presente un punto a la vez con la plantilla de la guía de Kiro.\n")
        for n_, f in enumerate(fx, 1):
            print(f"=== Punto {n_} de {len(fx)} · {f['ID']} (sección {f['Sección']}, línea {f['Línea']}) · {f['Tipo']} · {f['Categoría']} · prioridad {f['Prioridad']}")
            for k in ("Qué se encontró", "Dónde", "Evidencia", "Qué depende de esto", "Impacto", "Qué hay que confirmar"):
                print(f"  {k}: {f[k]}")
            print()
        _log_revision(args.markdown, correo, rol, "guia-validacion", cv.cabecera(md, "census_id"), f"{len(fx)} puntos por presentar")
    elif args.cmd == "validar":
        md = args.markdown.read_text(encoding="utf-8")
        correo, rol = _revisor(args, md)
        err, warn, _ = validate(md, args.pbip)
        _log_revision(args.markdown, correo, rol, "validar" + (" --pbip" if args.pbip else ""), cv.cabecera(md, "census_id"),
                      f"{len(err)} errores, {len(warn)} advertencias")
        report(err, warn)
        pv = cv.pendientes_validacion(md, md_sections, md_tables)
        if pv and cv.cabecera(md, "Tipo de CENSO") != "Validación":
            print(f"NOTA: este comando revisa la estructura del documento; no es la validación con el dueño. Quedan {len(pv)} puntos "
                  "«Pendiente de validación»: si el usuario pidió validar el censo, inicie la validación con el dueño "
                  "(`iniciar-validacion` y luego `guia-validacion`, R55–R59).")
        sys.exit(1 if err else 0)
    elif args.cmd == "registrar":
        md = args.markdown.read_text(encoding="utf-8")
        err, warn, head = validate(md, args.pbip)
        R_ = _rutas(args.markdown)
        es_borrador = args.markdown.resolve() == R_["borrador"].resolve()
        if es_borrador and not R_["cambios_b"].exists():
            err.append("Falta el bloque de cambios: ejecute `censo.py comparar` antes de registrar (R52).")
        if es_borrador and R_["cambios_b"].exists() and \
                not R_["cambios_b"].read_text(encoding="utf-8").startswith(f"## {(head['census_id'] or '').strip()} ·"):
            err.append("El bloque de cambios corresponde a otro borrador: vuelva a ejecutar `censo.py comparar` (R52).")
        if R_["historial"].exists() and f"| {(head['census_id'] or '').strip()} |" in R_["historial"].read_text(encoding="utf-8"):
            err.append(f"El census_id {head['census_id']} ya está registrado; una ejecución se registra una sola vez (R38).")
        report(err, warn)
        if err:
            print("No se registró la ejecución (R42).")
            sys.exit(1)
        mails = re.findall(r"\*\*Correo[^*]+:\*\*\s*(\S+)", md)
        prev = re.search(r"\| census_id del censo anterior \| ([^|]+) \|", md)
        pend = cv.pendientes_validacion(md, md_sections, md_tables)
        if es_borrador:
            vig = R_["vigente"].read_text(encoding="utf-8")
            R_["versiones"].mkdir(exist_ok=True)
            arch = R_["versiones"] / f"{R_['bi']} - censo - {cv.cabecera(vig, 'census_id')}.md"
            R_["vigente"].replace(arch)
            args.markdown.replace(R_["vigente"])
            bloque = R_["cambios_b"].read_text(encoding="utf-8")
            R_["cambios_b"].unlink()
            print(f"Censo anterior archivado en {arch}")
        else:
            bloque = cv.bloque_cambios(None, md, "Censo inicial", md_sections, md_tables, cell, tabla)
        if not R_["cambios"].exists():
            R_["cambios"].write_text(f"# Registro de cambios entre versiones — {R_['bi']}\n\nAppend-only (R52): un bloque por ejecución "
                                     "registrada, del más antiguo al más reciente. El censo vigente (`" + R_["vigente"].name + "`) muestra "
                                     "solo el estado actual; los censos anteriores están en `versiones/`.\n\n", encoding="utf-8")
        with R_["cambios"].open("a", encoding="utf-8") as fh:
            fh.write("\n" + bloque.strip() + "\n")
        _historial(R_["historial"], {
            "census_id": head["census_id"], "Fecha y hora de ejecución": head["Fecha y hora de ejecución"], "Tipo": head["Tipo de CENSO"],
            "Versión analizada": cv.cabecera(md, "Versión analizada") or "—", "Huella del PBIP": cv.leer_huella(md) or "—",
            "census_id anterior": prev.group(1).strip() if prev else "—", "Alcance": args.alcance,
            "Correo ejecutor": mails[0] if mails else "—", "Correo dueño": mails[1] if len(mails) > 1 else "—", "Estado": head["Estado"],
            "Pendientes de validación": len(pend), "Archivo": R_["vigente"].name, "Versión del ritual": RITUAL,
            "Validador": f"0 errores, {len(warn)} advertencias ({datetime.now().astimezone().isoformat(timespec='seconds')})",
            "Observaciones": args.observaciones})
        print(f"Ejecución registrada en {R_['historial']}; cambios en {R_['cambios'].name}; censo vigente: {R_['vigente'].name}")
        if not args.sin_diccionario:
            actualizar_diccionario(R_["vigente"], mails[0] if mails else "")
    elif args.cmd == "vigencia":
        md = args.markdown.read_text(encoding="utf-8")
        correo, rol = _revisor(args, md)
        print(f"Revisa: {correo} ({rol})")
        R_ = _rutas(args.markdown)
        bi, ver = R_["bi"], cv.cabecera(md, "Versión analizada")
        vt = cv.vigencia_tablero(md, args.versiones, bi)
        motivos = list(vt["motivos"])
        print(f"BI: {bi} · versión censada: {ver} · versiones guardadas: {', '.join(vt['versiones']) or 'ninguna'}")
        if vt["trabajo"]:
            print("Nota: " + vt["trabajo"])
        if R_["borrador"].exists():
            motivos.append(f"Hay un borrador sin cerrar: {R_['borrador'].name}.")
        print("Vigencia: " + ("VIGENTE" if not motivos else "DESACTUALIZADO"))
        estado = cv.cabecera(md, "Estado")
        pend = cv.pendientes_validacion(md, md_sections, md_tables)
        if estado != "Completado y validado":
            motivos.append(f"Estado del censo: «{estado}»; el DLC exige «Completado y validado» (R56).")
        if pend:
            motivos.append(f"{len(pend)} puntos «Pendiente de validación» con el dueño (R56):")
        print("Aptitud para el DLC de modificación o depuración: " + ("APTO" if not motivos else "NO APTO"))
        vig_ = "VIGENTE" if not any(("versión más reciente" in x or "huella" in x or "borrador" in x) for x in motivos) else "DESACTUALIZADO"
        _log_revision(args.markdown, correo, rol, "vigencia", cv.cabecera(md, "census_id"), f"{vig_}; {'APTO' if not motivos else 'NO APTO'}")
        for x in motivos:
            print("  - " + x)
        for x in pend:
            print("      " + x)
        sys.exit(0 if not motivos else 1)
    elif args.cmd == "inventario":
        inv = read_pbip(args.pbip)
        args.salida_json.write_text(json.dumps(inv, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
        print(f"Inventario escrito en {args.salida_json}")


if __name__ == "__main__":
    main()
