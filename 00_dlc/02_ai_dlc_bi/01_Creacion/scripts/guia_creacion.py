#!/usr/bin/env python3
"""Guía de filtros y formatos para Creación (AI-DLC de tableros).

Lee los censos de 02_censo y, de cada uno, el PBIP de la versión que ese censo describe (solo lectura) para medir:
encabezado, «Última actualización», logo, segmentaciones (campo, título visible, ancho, alto, radio, tamaño de
texto), filtros más usados y tipos de gráfico. Escribe una guía en Markdown que Creación usa como referencia de
formatos (17_diccionario_formatos.md) y de filtros sugeridos.

No modifica censos, versiones ni el diccionario de datos. No lee datos (los PBIP no los contienen).

Uso (desde la raíz MCP_POWERBI):
    python 00_dlc/02_ai_dlc_bi/01_Creacion/scripts/guia_creacion.py generar \
        --censos 02_censo --versiones 01_bi/01_versiones --salida 00_dlc/02_ai_dlc_bi/01_Creacion/guia
    python 00_dlc/02_ai_dlc_bi/01_Creacion/scripts/guia_creacion.py estado  (mismos argumentos)

Códigos de salida: 0 ok / al día · 10 desactualizada (estado) · 11 sin guía (estado) · 2 error de argumentos.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import statistics as st
import sys
import unicodedata
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

VERSION = "1.0.0"
TZ = timezone(timedelta(hours=-5))
ARCHIVO = "guia-filtros-y-formatos.md"
GRAFICOS = {
    "lineChart": "Líneas", "areaChart": "Área", "stackedAreaChart": "Área apilada",
    "clusteredBarChart": "Barras horizontales", "barChart": "Barras horizontales apiladas",
    "clusteredColumnChart": "Columnas", "columnChart": "Columnas apiladas",
    "hundredPercentStackedBarChart": "Barras 100 %", "hundredPercentStackedColumnChart": "Columnas 100 %",
    "lineClusteredColumnComboChart": "Combinado línea y columnas", "lineStackedColumnComboChart": "Combinado línea y columnas apiladas",
    "pieChart": "Circular (pie)", "donutChart": "Anillo (donut)", "funnel": "Embudo", "treemap": "Mapa de árbol",
    "waterfallChart": "Cascada", "scatterChart": "Dispersión", "gauge": "Medidor",
    "card": "Tarjeta", "cardVisual": "Tarjeta (nueva)", "multiRowCard": "Tarjeta de varias filas", "kpi": "KPI",
    "tableEx": "Tabla", "pivotTable": "Matriz", "map": "Mapa", "filledMap": "Mapa coropletas", "azureMap": "Mapa Azure",
}


# ---------------------------------------------------------------------------------------------- utilidades
def norm(s: str | None) -> str:
    s = unicodedata.normalize("NFKD", (s or "").strip().lower())
    return "".join(c for c in s if not unicodedata.combining(c))


def lit(obj, *ruta):
    """Valor literal de objects/visualContainerObjects (primer elemento de cada lista)."""
    o = obj
    for p in ruta:
        if isinstance(o, list):
            o = o[0] if o else None
        if not isinstance(o, dict):
            return None
        o = o.get(p)
    try:
        v = o["expr"]["Literal"]["Value"]
    except (TypeError, KeyError):
        return None
    if isinstance(v, str):
        if len(v) >= 2 and v[0] == v[-1] == "'":
            return v[1:-1]
        m = re.fullmatch(r"(-?[0-9.]+)[DL]", v)
        if m:
            n = float(m.group(1))
            return int(n) if n.is_integer() else n
    return v


def cabecera(md: str, clave: str) -> str | None:
    m = re.search(rf"^> {re.escape(clave)}:\s*(.+)$", md, re.M)
    return m.group(1).strip() if m else None


def campos(visual: dict) -> list[str]:
    salida = []
    for rol in (visual.get("query", {}).get("queryState", {}) or {}).values():
        for p in rol.get("projections", []):
            f = p.get("field", {})
            for tipo in ("Column", "Measure", "Aggregation", "HierarchyLevel"):
                if tipo in f:
                    x = f[tipo]
                    if tipo == "Aggregation":
                        x = x.get("Expression", {}).get("Column", {})
                    ent = x.get("Expression", {}).get("SourceRef", {}).get("Entity", "?")
                    salida.append(f"{ent}[{x.get('Property', x.get('Level', '?'))}]")
    return salida


def censos_vigentes(censos: Path) -> list[Path]:
    """Un censo por tablero: «<carpeta>/<carpeta> - censo.md» (igual que el diccionario de datos)."""
    return sorted(p for p in censos.glob("*/* - censo.md") if p.name == f"{p.parent.name} - censo.md")


def huella_censos(censos: Path) -> str:
    h = hashlib.sha256()
    for md in censos_vigentes(censos):
        h.update(md.relative_to(censos).as_posix().encode())
        h.update(md.read_bytes())
    return h.hexdigest()[:16]


# ---------------------------------------------------------------------------------------------- lectura
def leer_tablero(nombre: str, censo_md: str, versiones: Path) -> dict:
    version = cabecera(censo_md, "Versión analizada")
    t = {"bi": nombre, "census_id": cabecera(censo_md, "census_id"), "estado": cabecera(censo_md, "Estado"),
         "version": version, "paginas": [], "segmentaciones": [], "graficos": defaultdict(int), "aviso": None}
    pbip = versiones / (version or "") / nombre
    paginas = sorted(pbip.glob("*.Report/definition/pages/*/page.json"))
    if not version or not paginas:
        t["aviso"] = f"No se encontró el PBIP de la versión {version} en {versiones.as_posix()}."
        return t
    for pj in paginas:
        page = json.loads(pj.read_text(encoding="utf-8"))
        ancho_pag = page.get("width", 1280)
        p = {"pagina": page.get("displayName", pj.parent.name), "oculta": page.get("visibility") == "HiddenInViewMode",
             "banner": None, "titulo": None, "actualizacion": None, "separador": None, "logos": []}
        visuales = []
        for vj in sorted(pj.parent.glob("visuals/*/visual.json")):
            d = json.loads(vj.read_text(encoding="utf-8"))
            v = d.get("visual")
            if not v:
                continue
            pos = {k: round(d.get("position", {}).get(k, 0)) for k in ("x", "y", "width", "height")}
            visuales.append((d, v, pos))
        # banner: forma rectangular que cubre ≥ 80 % del ancho desde arriba
        for d, v, pos in visuales:
            if v.get("visualType") == "shape" and pos["y"] <= 5 and pos["width"] >= 0.8 * ancho_pag:
                if not p["banner"] or pos["height"] > p["banner"]["height"]:
                    p["banner"] = pos
        alto_banner = p["banner"]["height"] if p["banner"] else 0
        for d, v, pos in visuales:
            tipo = v.get("visualType")
            oculto = d.get("isHidden", False)
            dentro = alto_banner and pos["y"] < alto_banner
            if tipo in ("slicer", "advancedSlicerVisual"):
                o, c = v.get("objects", {}), v.get("visualContainerObjects", {})
                titulo = lit(o, "header", "properties", "text") or (
                    lit(c, "title", "properties", "text") if lit(c, "title", "properties", "show") is not False else None)
                cs = campos(v)
                t["segmentaciones"].append({
                    "pagina": p["pagina"], "campo": cs[0] if cs else "?", "titulo": titulo, **pos,
                    "radio": lit(c, "border", "properties", "radius"),
                    "texto_titulo": lit(o, "header", "properties", "textSize"),
                    "texto_valores": lit(o, "items", "properties", "textSize"),
                    "modo": lit(o, "data", "properties", "mode"), "en_banner": bool(dentro), "oculto": oculto})
            elif dentro and tipo == "textbox" and not p["titulo"]:
                tam = re.findall(r'"fontSize":\s*"([0-9.]+)pt"', json.dumps(v))
                p["titulo"] = {**pos, "pt": float(tam[0]) if tam else None}
            elif dentro and tipo in ("card", "cardVisual") and not p["actualizacion"]:
                p["actualizacion"] = {**pos, "campo": ", ".join(campos(v))}
            elif dentro and tipo == "shape" and pos is not p["banner"] and pos["width"] < 40:
                p["separador"] = pos
            elif dentro and tipo == "image":
                p["logos"].append(pos)
            elif not dentro and not oculto and tipo in GRAFICOS:
                t["graficos"][tipo] += 1
        t["paginas"].append(p)
    return t


# ---------------------------------------------------------------------------------------------- salida
def tabla(enc, filas):
    if not filas:
        return "_Sin registros._\n"
    out = ["| " + " | ".join(enc) + " |", "|" + "|".join("---" for _ in enc) + "|"]
    out += ["| " + " | ".join("—" if x in (None, "") else str(x) for x in f) + " |" for f in filas]
    return "\n".join(out) + "\n"


def prom(vals):
    vals = [x for x in vals if isinstance(x, (int, float))]
    return round(st.mean(vals)) if vals else None


def generar(censos: Path, versiones: Path, salida: Path) -> int:
    tableros = []
    for md in censos_vigentes(censos):
        nombre = md.parent.name
        tableros.append(leer_tablero(nombre, md.read_text(encoding="utf-8"), versiones))
    if not tableros:
        print("ERROR: no hay censos en", censos)
        return 2
    ahora = datetime.now(TZ)
    gid = ahora.strftime("%Y%m%dT%H%M%S") + "-guia-creacion"
    L = [f"# Guía de filtros y formatos — Creación de tableros\n",
         f"> guia_id: {gid} · generada {ahora.isoformat(timespec='seconds')} · script v{VERSION}",
         f"> Huella de los censos: {huella_censos(censos)}",
         "> Censos usados: " + ", ".join(f"{t['bi']} ({t['census_id']}, versión {t['version']})" for t in tableros),
         "",
         "**No se edita a mano.** La genera `guia_creacion.py generar` al iniciar cada creación (disparador «actualiza "
         "guía de creación»). Mide los tableros censados: es **referencia**, no regla. Las reglas están en "
         "`00_Base_Compartida/17_diccionario_formatos.md` (formatos) y en el levantamiento (filtros que decide el analista).",
         ""]
    avisos = [f"- {t['bi']}: {t['aviso']}" for t in tableros if t["aviso"]]
    avisos += [f"- {t['bi']}: censo en estado «{t['estado']}»; sus medidas sirven de referencia, pero el dueño aún no lo validó."
               for t in tableros if t["estado"] and "validado" not in norm(t["estado"]).replace("pendiente de validacion", "")]
    if avisos:
        L += ["**Avisos**", ""] + avisos + [""]

    # 1. Encabezado
    L += ["## 1. Encabezado medido", "",
          "Una fila por tablero (página visible principal). Medidas en píxeles del lienzo; tamaño de letra en pt.", ""]
    filas = []
    for t in tableros:
        ps = [p for p in t["paginas"] if p["banner"]]
        if not ps:
            continue
        p = next((x for x in ps if not x["oculta"]), ps[0])
        b, ti, ua, se = p["banner"], p["titulo"] or {}, p["actualizacion"] or {}, p["separador"] or {}
        logo = p["logos"][0] if p["logos"] else {}
        filas.append([t["bi"], p["pagina"], f"{b['width']}×{b['height']}",
                      f"x {ti.get('x')} · {ti.get('width')}×{ti.get('height')} · {ti.get('pt')} pt" if ti else None,
                      f"x {se.get('x')} y {se.get('y')} · {se.get('width')}×{se.get('height')}" if se else None,
                      f"x {ua.get('x')} y {ua.get('y')} · {ua.get('width')}×{ua.get('height')}" if ua else None,
                      ua.get("campo"),
                      f"{len(p['logos'])} · x {logo.get('x')} y {logo.get('y')} · {logo.get('width')}×{logo.get('height')}" if logo else None])
    L.append(tabla(["Tablero", "Página", "Banner (ancho×alto)", "Título", "Separador", "Última actualización",
                    "Campo de la fecha", "Logos (cantidad · primero)"], filas))
    altos = [int(f[2].split("×")[1]) for f in filas]
    if altos:
        L += [f"Alto promedio del encabezado: **{prom(altos)}** (mín. {min(altos)}, máx. {max(altos)}).", ""]

    # 2. Segmentaciones
    segs = [s for t in tableros for s in t["segmentaciones"] if s["en_banner"] and not s["oculto"]]
    L += ["## 2. Segmentaciones en el encabezado", ""]
    if segs:
        radios = sorted({str(s["radio"]) for s in segs})
        L += [f"- Segmentaciones medidas: **{len(segs)}** en {len({(t['bi']) for t in tableros if t['segmentaciones']})} tablero(s).",
              f"- Alto promedio: **{prom(s['height'] for s in segs)}** (mín. {min(s['height'] for s in segs)}, máx. {max(s['height'] for s in segs)}).",
              f"- Ancho promedio: **{prom(s['width'] for s in segs)}** (mín. {min(s['width'] for s in segs)}, máx. {max(s['width'] for s in segs)}).",
              f"- Radio de esquinas encontrado: **{', '.join(radios)}**.",
              f"- Tamaño de texto (título / valores, pt): {', '.join(sorted({f'{s['texto_titulo']} / {s['texto_valores']}' for s in segs}))}.",
              ""]
        grupos = defaultdict(list)
        for s in segs:
            grupos[norm(s["titulo"]) or norm(s["campo"].split("[")[-1].rstrip("]"))].append(s)
        L += ["### 2.1 Ancho de referencia por filtro", "",
              "Promedio del ancho usado en los tableros para filtros con el mismo título visible. Creación lo usa como "
              "ancho inicial cuando aún no conoce el valor más largo del dato (regla de `17_diccionario_formatos.md`, 4).", ""]
        filas = []
        for k, ss in sorted(grupos.items(), key=lambda kv: (-len(kv[1]), kv[0])):
            titulos = sorted({s["titulo"] or "(sin título)" for s in ss})
            filas.append([", ".join(titulos), len(ss), prom(s["width"] for s in ss), min(s["width"] for s in ss),
                          max(s["width"] for s in ss), prom(s["height"] for s in ss),
                          ", ".join(sorted({s["campo"] for s in ss}))])
        L.append(tabla(["Título visible", "Usos", "Ancho promedio", "Mín.", "Máx.", "Alto", "Campos (Tabla[columna])"], filas))

    # 3. Filtros más usados
    L += ["## 3. Filtros más usados en los tableros", "",
          "Sirve para **proponer** filtros al analista (el analista decide). Un filtro cuenta una vez por tablero.", ""]
    por_filtro = defaultdict(set)
    for t in tableros:
        for s in t["segmentaciones"]:
            if not s["oculto"]:
                por_filtro[s["titulo"] or s["campo"]].add(t["bi"])
    filas = [[k, len(v), ", ".join(sorted(v))] for k, v in sorted(por_filtro.items(), key=lambda kv: (-len(kv[1]), norm(kv[0])))]
    L.append(tabla(["Filtro (título visible)", "Tableros", "Cuáles"], filas))
    inconsist = []
    for t in tableros:
        por_campo = defaultdict(set)
        for s in t["segmentaciones"]:
            por_campo[s["campo"]].add(s["titulo"] or "(sin título)")
        inconsist += [[t["bi"], c, ", ".join(sorted(v))] for c, v in por_campo.items() if len(v) > 1]
    if inconsist:
        L += ["**Mismo campo con títulos distintos** (no copiar en un tablero nuevo: el título debe corresponder al campo):", "",
              tabla(["Tablero", "Campo", "Títulos usados"], inconsist)]

    # 4. Gráficos
    L += ["## 4. Tipos de gráfico usados (páginas visibles y ocultas, visuales no ocultos)", ""]
    total = defaultdict(int)
    for t in tableros:
        for k, n in t["graficos"].items():
            total[k] += n
    filas = [[GRAFICOS.get(k, k), k, n, ", ".join(t["bi"] for t in tableros if t["graficos"].get(k))]
             for k, n in sorted(total.items(), key=lambda kv: -kv[1])]
    L.append(tabla(["Gráfico", "Tipo técnico", "Cantidad", "Tableros"], filas))
    L += ["La elección del gráfico para un tablero nuevo sigue `00_Base_Compartida/18_kpis_y_graficos.md`; esta tabla solo "
          "muestra qué se ha usado.", ""]

    salida.mkdir(parents=True, exist_ok=True)
    (salida / ARCHIVO).write_text("\n".join(L), encoding="utf-8", newline="\n")
    print(f"OK: guía generada {gid} → {(salida / ARCHIVO).as_posix()} ({len(tableros)} censo(s), {len(segs)} segmentaciones)")
    return 0


def estado(censos: Path, salida: Path) -> int:
    f = salida / ARCHIVO
    if not f.exists():
        print("ESTADO: SIN_GUIA")
        return 11
    m = re.search(r"^> Huella de los censos:\s*(\S+)", f.read_text(encoding="utf-8"), re.M)
    if not m or m.group(1) != huella_censos(censos):
        print("ESTADO: DESACTUALIZADA (cambió algún censo)")
        return 10
    print("ESTADO: AL_DIA")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("comando", choices=["generar", "estado"])
    ap.add_argument("--censos", default="02_censo")
    ap.add_argument("--versiones", default="01_bi/01_versiones")
    ap.add_argument("--salida", default="00_dlc/02_ai_dlc_bi/01_Creacion/guia")
    a = ap.parse_args(argv)
    censos, versiones, salida = Path(a.censos), Path(a.versiones), Path(a.salida)
    if not censos.is_dir():
        print("ERROR: no existe la carpeta de censos", censos)
        return 2
    return generar(censos, versiones, salida) if a.comando == "generar" else estado(censos, salida)


if __name__ == "__main__":
    sys.exit(main())
