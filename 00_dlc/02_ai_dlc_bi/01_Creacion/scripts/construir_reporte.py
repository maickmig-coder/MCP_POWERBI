#!/usr/bin/env python3
"""Construye desde cero el reporte PBIR de un tablero nuevo (regla 20).

Lee la especificación del tablero (`[BI] - especificacion.json`, en la raíz de la carpeta de trabajo) y escribe
el reporte completo: páginas, encabezado, segmentaciones, tarjetas de KPI, gráficos, botones, tema Nebula y logo,
con las posiciones de `17_diccionario_formatos.md` y los colores de `02_diseno_corporativo.md`.

No usa plantillas ni copia archivos de otros tableros. El modelo (tablas, medidas) lo hace el servidor de Power BI
(regla 19); este programa solo verifica que los campos que pide la especificación existan en el modelo.

Uso (desde la raíz MCP_POWERBI):
    python 00_dlc/02_ai_dlc_bi/01_Creacion/scripts/construir_reporte.py construir --bi "01_bi/01_versiones/01_ia/[BI]"

Códigos de salida: 0 ok · 2 error de uso o de la especificación · 3 Power BI Desktop abierto ·
4 el reporte tiene cambios hechos fuera de la especificación (se detiene para no borrarlos).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import shutil
import subprocess
import sys
import uuid
from pathlib import Path

VERSION = "1.0.0"
RAIZ = Path(__file__).resolve().parents[4]
LOGO = RAIZ / "00_dlc" / "02_ai_dlc_bi" / "00_fuentes" / "Logo_Nebula.png"
GUIA = RAIZ / "00_dlc" / "02_ai_dlc_bi" / "01_Creacion" / "guia" / "guia-filtros-y-formatos.md"

FAB = "https://developer.microsoft.com/json-schemas/fabric"
# Últimas versiones de esquema PUBLICADAS por Microsoft (regla 19 §4.2): se pueden validar; Desktop las sube al guardar.
ESQ = {
    "pbip": f"{FAB}/pbip/pbipProperties/1.0.0/schema.json",
    "platform": f"{FAB}/gitIntegration/platformProperties/2.0.0/schema.json",
    "pbir": f"{FAB}/item/report/definitionProperties/2.0.0/schema.json",
    "pbism": f"{FAB}/item/semanticModel/definitionProperties/1.0.0/schema.json",
    "version": f"{FAB}/item/report/definition/versionMetadata/1.0.0/schema.json",
    "report": f"{FAB}/item/report/definition/report/3.3.0/schema.json",
    "pages": f"{FAB}/item/report/definition/pagesMetadata/1.1.0/schema.json",
    "page": f"{FAB}/item/report/definition/page/2.1.0/schema.json",
    "visual": f"{FAB}/item/report/definition/visualContainer/2.13.0/schema.json",
}

# ---- Diseño V10.2 (02_diseno_corporativo.md) ------------------------------------------------------------------
FUENTE = "'''Segoe UI'', wf_segoe-ui_normal, helvetica, arial, sans-serif'"
C = {
    "header": "#323131", "texto": "#323131", "blanco": "#FFFFFF", "pagina": "#F6F6F5",
    "seg_fondo": "#474747", "seg_borde": "#323131", "accion": "#1A73E8", "linea": "#CDCDD1",
    "tabla_enc": "#B8D4F8", "etiqueta_fondo": "#F5F5FA", "texto3": "#898C93",
    "good": "#4B8435", "bad": "#B53737",
}
COLOR_KPI = {"neutro": C["texto"], "informativo": C["accion"], "positivo": C["good"], "negativo": C["bad"]}
DATA_COLORS = ["#1A73E8", "#8943A7", "#AE0A33", "#028AB0", "#E06806", "#1A73E8", "#8943A7", "#AE0A33"]

# ---- Diccionario de formatos (17_diccionario_formatos.md) ---------------------------------------------------
LIENZO = (1280, 720)
HEADER_ALTO = 156
TITULO = dict(x=10, y=7, alto=60, px_por_caracter=20, margen=20)  # ensayo: con 17 px/carácter el título se cortaba
SEPARADOR = dict(despues_titulo=5, y=14, ancho=2, alto=55)  # rectángulo blanco de 2 px (la línea girada se ve gruesa)
FECHA = dict(despues_separador=15, y=7, ancho=226, alto=68, x_max=909, linea_y=31, linea_alto=1)  # estilo A
# Filtro de fecha: siempre primero, en jerarquía Año → Mes → Día de la tabla Calendario estándar (regla 20)
# Año → Mes → Día en todos los meses, abierto hasta el mes (decisión 2026-12-01; «días solo en el mes actual» dejaba
# un «(En blanco)» bajo cada mes y se descartó).
FILTRO_FECHA = dict(titulo="Fecha", campos=["Calendario[Año]", "Calendario[Mes]", "Calendario[Día]"], abrir_hasta=1,
                    valor_mas_largo=10)  # «Septiembre»
# Alternativa que el analista puede pedir en el levantamiento (decisión 2026-12-02): tres filtros aparte, primeros en
# la fila. Se pide en la especificación con "filtro_fecha": "separado" (por defecto "jerarquia").
FILTROS_FECHA_SEPARADOS = [
    dict(titulo="Año", campos=["Calendario[Año]"], valor_mas_largo=4),
    dict(titulo="Mes", campos=["Calendario[Mes]"], valor_mas_largo=10),  # «Septiembre»
    dict(titulo="Día", campos=["Calendario[Día]"], valor_mas_largo=2),
]
MODOS_FILTRO_FECHA = ("jerarquia", "separado")
EJE_TIEMPO = "Calendario[Mes Año]"
LOGO_POS = dict(x=1144, y=23, ancho=121, alto=29)  # medida de GC - Flotillas, imagen en «Ajustar» (decisión 2026-12-01)
# Ancho = 8 × L + 65, +16 por nivel extra de jerarquía (decisión 2026-12-01: con 7 × L + 40 la lista se cortaba)
SEG = dict(x0=9, y=75, alto=69, separacion=6, minimo=110, maximo=220, fila=1262, max_cantidad=8, tope_valor=30,
           px_por_caracter=8, margen=65, por_nivel=16)
KPI = dict(y=165, alto=80, ancho=215, x0=14, x1=1130, separacion_max=40, separacion_min=9)
BOTON = dict(x=1144, ancho=124, alto=29, y0=166, paso=33)
GRAF = dict(filas={1: (252, 222), 2: (483, 223)}, columnas=[14, 434, 854], ancho=411, separacion=9)
# Ancho inicial de una segmentación sin datos (17 §4.1, paso 3)
POR_DEFECTO = [
    (("año", "anio", "trimestre"), 115), (("mes",), 130),
    (("centro", "asesor", "campaña", "campana", "marca", "modelo", "nombre", "cliente", "concesionario"), 180),
]
POR_DEFECTO_OTRO = 135

TIPOS_GRAFICO = {
    "lineas": "lineChart", "barras": "clusteredBarChart", "columnas": "clusteredColumnChart",
    "circular": "pieChart", "anillo": "donutChart", "tabla": "tableEx", "matriz": "pivotTable",
}


class ErrorEspecificacion(Exception):
    pass


# ---- Utilidades ------------------------------------------------------------------------------------------------
def lit(valor):
    """Literal de Power BI: texto entre comillas, números con D, booleanos en minúscula."""
    if isinstance(valor, bool):
        v = "true" if valor else "false"
    elif isinstance(valor, (int, float)):
        v = f"{valor}D"
    else:
        v = "'" + str(valor).replace("'", "''") + "'"
    return {"expr": {"Literal": {"Value": v}}}


def color(hexa):
    return {"solid": {"color": lit(hexa)}}


def props(**kw):
    return [{"properties": kw}]


def ident(*partes) -> str:
    """Identificador estable de 20 caracteres hexadecimales (mismo insumo → mismo id)."""
    return hashlib.sha1("|".join(map(str, partes)).encode("utf-8")).hexdigest()[:20]


def redondear5(n: float) -> int:
    return int(5 * round(n / 5))


def escribir_json(ruta: Path, obj) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    texto = json.dumps(obj, ensure_ascii=False, indent=2) + "\n"
    with open(ruta, "w", encoding="utf-8", newline="\n") as f:  # UTF-8 sin BOM, saltos LF (regla 19 §4.2)
        f.write(texto)


def campo(texto: str) -> tuple[str, str]:
    m = re.fullmatch(r"\s*(.+?)\s*\[\s*(.+?)\s*\]\s*", texto or "")
    if not m:
        raise ErrorEspecificacion(f"Campo mal escrito: «{texto}». Debe ser Tabla[Columna] o Tabla[Medida].")
    return m.group(1), m.group(2)


# ---- Modelo: qué columnas y medidas existen (lectura de TMDL) --------------------------------------------------
def _nombre_tmdl(s: str) -> str:
    s = s.strip()
    if s.startswith("'"):
        m = re.match(r"'((?:[^']|'')*)'", s)  # nombre entre comillas; '' es una comilla dentro del nombre
        return m.group(1).replace("''", "'")
    return re.split(r"\s|=", s, maxsplit=1)[0]


def leer_modelo(carpeta_modelo: Path) -> dict[str, dict[str, set]]:
    tablas: dict[str, dict[str, set]] = {}
    for f in sorted((carpeta_modelo / "definition" / "tables").glob("*.tmdl")):
        actual = None
        for linea in f.read_text(encoding="utf-8-sig").splitlines():
            m = re.match(r"^table\s+(.+)$", linea)
            if m:
                actual = _nombre_tmdl(m.group(1))
                tablas[actual] = {"columnas": set(), "medidas": set()}
                continue
            m = re.match(r"^\t(column|measure)\s+(.+)$", linea)
            if m and actual:
                tablas[actual]["columnas" if m.group(1) == "column" else "medidas"].add(_nombre_tmdl(m.group(2)))
    if not tablas:
        raise ErrorEspecificacion(f"No hay tablas en {carpeta_modelo}. Primero se arma el modelo con el servidor (regla 19 §3).")
    return tablas


class Modelo:
    def __init__(self, tablas):
        self.tablas = tablas

    def columna(self, texto):
        t, c = campo(texto)
        if c not in self.tablas.get(t, {}).get("columnas", set()):
            raise ErrorEspecificacion(f"La columna {t}[{c}] no existe en el modelo.")
        return t, c

    def medida(self, texto):
        t, m = campo(texto)
        if m not in self.tablas.get(t, {}).get("medidas", set()):
            raise ErrorEspecificacion(
                f"La medida {t}[{m}] no existe en el modelo. Los KPI y gráficos usan medidas (regla 19 §3.3).")
        return t, m


def proy_columna(t, c, activa=False):
    p = {"field": {"Column": {"Expression": {"SourceRef": {"Entity": t}}, "Property": c}},
         "queryRef": f"{t}.{c}", "nativeQueryRef": c}
    if activa:
        p["active"] = True
    return p


def proy_medida(t, m):
    return {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": t}}, "Property": m}},
            "queryRef": f"{t}.{m}", "nativeQueryRef": m}


# ---- Piezas -----------------------------------------------------------------------------------------------------
def contenedor(nombre, x, y, ancho, alto, z, visual, **extra):
    d = {"$schema": ESQ["visual"], "name": nombre,
         "position": {"x": round(x, 2), "y": round(y, 2), "z": z, "height": alto, "width": ancho, "tabOrder": z},
         "visual": visual}
    d.update(extra)
    return d


def sin_borde_ni_sombra():
    return {"border": props(show=lit(False)), "dropShadow": props(show=lit(False))}


def fondo_header(pid):
    v = {"visualType": "shape", "objects": {
        "shape": props(tileShape=lit("rectangle")),
        "rotation": props(shapeAngle={"expr": {"Literal": {"Value": "0L"}}}),
        "outline": props(show=lit(False)),
        "fill": [{"properties": {"fillColor": color(C["header"])}, "selector": {"id": "default"}}]},
        "visualContainerObjects": {**sin_borde_ni_sombra(), "background": props(show=lit(False))},
        "drillFilterOtherVisuals": True}
    return contenedor(ident(pid, "header"), 0, 0, LIENZO[0], HEADER_ALTO, 0, v, howCreated="InsertVisualButton")


def ancho_titulo(texto):
    return int(5 * math.ceil((TITULO["px_por_caracter"] * len(texto) + TITULO["margen"]) / 5))


def titulo(pid, texto):
    a = ancho_titulo(texto)
    v = {"visualType": "textbox", "objects": {"general": [{"properties": {"paragraphs": [{"textRuns": [
        {"value": texto, "textStyle": {"fontWeight": "bold", "fontSize": "24pt", "color": C["blanco"],
                                       "fontFamily": "Segoe UI"}}]}]}}]},
        "visualContainerObjects": {**sin_borde_ni_sombra(), "background": props(show=lit(False))},
        "drillFilterOtherVisuals": True}
    return contenedor(ident(pid, "titulo"), TITULO["x"], TITULO["y"], a, TITULO["alto"], 1000, v), a


def separador(pid, x):
    v = {"visualType": "shape", "objects": {
        "shape": props(tileShape=lit("rectangle")),
        "rotation": props(shapeAngle={"expr": {"Literal": {"Value": "0L"}}}),
        "outline": props(show=lit(False)),
        "fill": [{"properties": {"fillColor": color(C["blanco"])}, "selector": {"id": "default"}}]},
        "visualContainerObjects": {**sin_borde_ni_sombra(), "background": props(show=lit(False))},
        "drillFilterOtherVisuals": True}
    return contenedor(ident(pid, "separador"), x, SEPARADOR["y"], SEPARADOR["ancho"], SEPARADOR["alto"], 2000, v,
                      howCreated="InsertVisualButton")


def fecha_actualizacion(pid, x, medida):
    t, m = medida
    v = {"visualType": "card",
         "query": {"queryState": {"Values": {"projections": [proy_medida(t, m)]}}},
         "objects": {
             "labels": props(fontSize=lit(12), bold=lit(True), color=color(C["blanco"]), fontFamily=lit(FUENTE[1:-1]),
                             preserveWhitespace=lit(True)),
             "categoryLabels": props(show=lit(False)), "wordWrap": props(show=lit(True))},
         "visualContainerObjects": {
             "title": props(show=lit(True), text=lit("Última actualización:"), alignment=lit("left"),
                            fontSize=lit(10), bold=lit(False), fontColor=color(C["blanco"]),
                            fontFamily=lit(FUENTE[1:-1])),
             "background": props(show=lit(False)), **sin_borde_ni_sombra(),
             "visualHeader": props(show=lit(False)), "subTitle": props(show=lit(False))},
         "drillFilterOtherVisuals": True}
    return contenedor(ident(pid, "fecha"), x, FECHA["y"], FECHA["ancho"], FECHA["alto"], 4000, v)


def linea_fecha(pid, x):
    """Línea blanca delgada bajo la etiqueta «Última actualización:» (estilo A, decisión 2026-12-01)."""
    v = {"visualType": "shape", "objects": {
        "shape": props(tileShape=lit("rectangle")),
        "rotation": props(shapeAngle={"expr": {"Literal": {"Value": "0L"}}}),
        "outline": props(show=lit(False)),
        "fill": [{"properties": {"fillColor": color(C["blanco"])}, "selector": {"id": "default"}}]},
        "visualContainerObjects": {**sin_borde_ni_sombra(), "background": props(show=lit(False))},
        "drillFilterOtherVisuals": True}
    return contenedor(ident(pid, "linea_fecha"), x, FECHA["linea_y"], FECHA["ancho"], FECHA["linea_alto"], 4500, v,
                      howCreated="InsertVisualButton")


def logo(pid, nombre_recurso):
    v = {"visualType": "image", "objects": {
        "general": props(imageUrl={"expr": {"ResourcePackageItem": {
            "PackageName": "RegisteredResources", "PackageType": 1, "ItemName": nombre_recurso}}}),
        "imageScaling": props(imageScalingType=lit("Fit"))},
        "visualContainerObjects": {"border": props(show=lit(False)), "background": props(show=lit(False))},
        "drillFilterOtherVisuals": True}
    return contenedor(ident(pid, "logo"), LOGO_POS["x"], LOGO_POS["y"], LOGO_POS["ancho"], LOGO_POS["alto"], 3000, v,
                      howCreated="InsertVisualButton")


def ancho_guia() -> dict[str, int]:
    """Ancho promedio por título de filtro en la guía de creación (17 §4.1, paso 3)."""
    anchos = {}
    if GUIA.exists():
        dentro = False
        for linea in GUIA.read_text(encoding="utf-8").splitlines():
            if linea.startswith("### 2.1"):
                dentro = True
            elif linea.startswith("## ") and dentro:
                break
            elif dentro and linea.startswith("| ") and not linea.startswith("| Título") and not linea.startswith("|---"):
                celdas = [c.strip() for c in linea.strip("|").split("|")]
                if len(celdas) >= 3 and celdas[2].isdigit():
                    anchos[celdas[0].lower()] = int(celdas[2])
    return anchos


def ancho_segmentacion(s, guia) -> tuple[int, str]:
    titulo_s = s["titulo"]
    if s.get("valor_mas_largo"):
        largo = min(int(s["valor_mas_largo"]), SEG["tope_valor"])
        L = max(len(titulo_s), 5, largo)
        origen = f"datos (valor más largo {largo})"
    elif titulo_s.lower() in guia:
        return max(SEG["minimo"], min(SEG["maximo"], guia[titulo_s.lower()])), "promedio de la guía"
    else:
        base = POR_DEFECTO_OTRO
        for claves, ancho in POR_DEFECTO:
            if any(k in titulo_s.lower() for k in claves):
                base = ancho
                break
        return base, "valor por defecto (sin datos)"
    niveles_extra = len(s.get("columnas", [None])) - 1
    ancho = SEG["px_por_caracter"] * L + SEG["margen"] + SEG["por_nivel"] * niveles_extra
    return max(SEG["minimo"], min(SEG["maximo"], redondear5(ancho))), origen


def acomodar_fila(anchos: list[int]) -> list[int]:
    anchos = list(anchos)
    while sum(anchos) + SEG["separacion"] * (len(anchos) - 1) > SEG["fila"]:
        i = max(range(len(anchos)), key=lambda k: anchos[k])
        if anchos[i] <= SEG["minimo"]:
            raise ErrorEspecificacion("Las segmentaciones no caben en una fila: preguntar al analista (17 §4.1, paso 4).")
        anchos[i] = max(SEG["minimo"], anchos[i] - 5)
    return anchos


def expansion(cols, abrir_hasta):
    """Deja desplegados los primeros `abrir_hasta` niveles de una jerarquía (ej.: 1 = años abiertos mostrando meses)."""
    niveles = []
    for n, (t, c) in enumerate(cols):
        niveles.append({"queryRefs": [f"{t}.{c}"], "isCollapsed": n >= abrir_hasta,
                        "identityKeys": [{"Column": {"Expression": {"SourceRef": {"Entity": t}}, "Property": c}}]})
    return [{"roles": ["Values"], "levels": niveles, "root": {"isToggled": True}}]


def segmentacion(pid, i, x, ancho, cols, texto, abrir_hasta=0):
    """Segmentación oscura; con varias columnas queda en jerarquía (ej.: Año → Mes → Día)."""
    t, c = cols[0]
    v = {"visualType": "slicer",
         "query": {"queryState": {"Values": {"projections": [proy_columna(tt, cc, activa=True) for tt, cc in cols]}}},
         "objects": {
             "data": props(mode=lit("Dropdown")),
             "selection": props(singleSelect=lit(False), selectAllCheckboxEnabled=lit(True)),
             "header": props(show=lit(True), text=lit(texto), fontFamily=lit(FUENTE[1:-1]), textSize=lit(10),
                             bold=lit(True), fontColor=color(C["blanco"]), background=color(C["seg_fondo"]),
                             outlineStyle=lit(0)),
             "items": props(textSize=lit(12), fontFamily=lit(FUENTE[1:-1]), fontColor=color(C["blanco"]),
                            background=color(C["seg_fondo"]), padding=lit(1)),
             "general": props(outlineWeight=lit(1))},
         "visualContainerObjects": {
             "title": props(show=lit(False), text=lit(texto)),
             "background": props(show=lit(True), color=color(C["seg_fondo"]), transparency=lit(0)),
             "border": props(show=lit(True), color=color(C["seg_borde"]), radius=lit(6), width=lit(1)),
             "dropShadow": props(show=lit(False)),
             "padding": props(top=lit(6), bottom=lit(0), left=lit(0), right=lit(0))},
         "drillFilterOtherVisuals": True}
    if len(cols) > 1 and abrir_hasta:
        v["expansionStates"] = expansion(cols, abrir_hasta)
    return contenedor(ident(pid, "seg", t, c), x, SEG["y"], ancho, SEG["alto"], 7000 + i, v)


def posiciones_kpi(n):
    espacio = KPI["x1"] - KPI["x0"]
    ancho = KPI["ancho"]
    if n * ancho + (n - 1) * KPI["separacion_min"] > espacio:  # 6 tarjetas de 215 no caben (17 §3, corrección V11.3)
        ancho = int((espacio - (n - 1) * KPI["separacion_min"]) // n)
    sep = KPI["separacion_max"] if n == 1 else min(KPI["separacion_max"], (espacio - n * ancho) / (n - 1))
    total = n * ancho + (n - 1) * sep
    x = KPI["x0"] + (espacio - total) / 2
    return [(x + i * (ancho + sep), ancho) for i in range(n)]


def tarjeta_kpi(pid, i, x, ancho, med, texto, tono):
    t, m = med
    if tono not in COLOR_KPI:
        raise ErrorEspecificacion(f"Color de KPI «{tono}» no válido: {', '.join(COLOR_KPI)}.")
    v = {"visualType": "card",
         "query": {"queryState": {"Values": {"projections": [proy_medida(t, m)]}}},
         "objects": {
             "labels": props(fontSize=lit(16), bold=lit(True), color=color(COLOR_KPI[tono]),
                             fontFamily=lit(FUENTE[1:-1])),
             "categoryLabels": props(show=lit(False))},
         "visualContainerObjects": {
             "title": props(show=lit(True), text=lit(texto), alignment=lit("center"), fontSize=lit(10),
                            bold=lit(False), fontColor=color(C["texto"]), fontFamily=lit(FUENTE[1:-1])),
             "background": props(show=lit(True), color=color(C["blanco"]), transparency=lit(0)),
             "border": props(show=lit(True), color=color(C["blanco"]), radius=lit(6)),
             "dropShadow": props(show=lit(False)), "subTitle": props(show=lit(False)),
             "padding": props(top=lit(7))},
         "drillFilterOtherVisuals": True}
    return contenedor(ident(pid, "kpi", t, m, i), x, KPI["y"], ancho, KPI["alto"], 5000 + i, v)


def boton(pid, i, texto, destino_id, variante):
    estilos = {"menu": (C["accion"], None, C["blanco"]), "primario": (C["blanco"], C["accion"], C["accion"]),
               "texto": (None, None, C["accion"])}
    if variante not in estilos:
        raise ErrorEspecificacion(f"Variante de botón «{variante}» no válida: {', '.join(estilos)}.")
    fondo, borde, letra = estilos[variante]
    v = {"visualType": "actionButton", "objects": {
        "icon": [{"properties": {"shapeType": lit("blank")}, "selector": {"id": "default"}}],
        "outline": props(show=lit(False)),
        "text": [{"properties": {"show": lit(True)}},
                 {"properties": {"text": lit(texto), "fontColor": color(letra), "bold": lit(True),
                                 "fontSize": lit(12), "fontFamily": lit(FUENTE[1:-1])},
                  "selector": {"id": "default"}}],
        "fill": ([{"properties": {"show": lit(True)}},
                  {"properties": {"fillColor": color(fondo), "transparency": lit(0)}, "selector": {"id": "default"}}]
                 if fondo else props(show=lit(False)))},
        "visualContainerObjects": {
            "visualLink": props(show=lit(True), type=lit("PageNavigation"), navigationSection=lit(destino_id)),
            "border": props(show=lit(bool(borde)), color=color(borde or C["blanco"]), radius=lit(6)),
            "background": props(show=lit(False)), "dropShadow": props(show=lit(False))},
        "drillFilterOtherVisuals": True}
    return contenedor(ident(pid, "boton", i), BOTON["x"], BOTON["y0"] + i * BOTON["paso"], BOTON["ancho"],
                      BOTON["alto"], 6000 + i, v, howCreated="InsertVisualButton")


def marco_grafico(texto):
    return {
        "title": props(show=lit(True), text=lit(texto), alignment=lit("left"), fontSize=lit(14), bold=lit(True),
                       fontColor=color(C["texto"]), fontFamily=lit(FUENTE[1:-1]), titleWrap=lit(True)),
        "background": props(show=lit(True), color=color(C["blanco"]), transparency=lit(0)),
        "border": props(show=lit(False), radius=lit(0)),
        "dropShadow": props(show=lit(False)), "divider": props(show=lit(False)),
        "spacing": props(customizeSpacing=lit(True), spaceBelowTitle=lit(10), spaceAbovePlotArea=lit(0)),
        "subTitle": props(show=lit(False))}


def etiquetas_datos(**extra):
    return props(show=lit(True), fontSize=lit(10), color=color(C["texto"]), fontFamily=lit(FUENTE[1:-1]),
                 labelDisplayUnits=lit(1), enableBackground=lit(True), backgroundColor=color(C["etiqueta_fondo"]),
                 **extra)


def ejes():
    comun = dict(fontSize=lit(10), labelColor=color(C["texto"]), fontFamily=lit(FUENTE[1:-1]),
                 showAxisTitle=lit(False))
    return {"categoryAxis": props(show=lit(True), **comun), "valueAxis": props(show=lit(False), **comun)}


def leyenda(mostrar):
    return props(show=lit(mostrar), showTitle=lit(False), position=lit("Top"), fontSize=lit(10),
                 labelColor=color(C["texto"]))


def grafico(pid, g, modelo: Modelo, z):
    tipo = g.get("tipo")
    if tipo not in TIPOS_GRAFICO:
        raise ErrorEspecificacion(f"Tipo de gráfico «{tipo}» no válido: {', '.join(TIPOS_GRAFICO)}.")
    fila, col, span = int(g.get("fila", 1)), int(g.get("columna", 1)), int(g.get("columnas", 1))
    if fila not in GRAF["filas"] or not 1 <= col <= 3 or col + span - 1 > 3:
        raise ErrorEspecificacion(f"Gráfico «{g.get('titulo')}»: fila 1–2 y columnas 1–3 (17 §3).")
    y, alto = GRAF["filas"][fila]
    x = GRAF["columnas"][col - 1]
    ancho = GRAF["ancho"] * span + GRAF["separacion"] * (span - 1)
    medidas = [modelo.medida(m) for m in g.get("medidas", [])]
    if not medidas:
        raise ErrorEspecificacion(f"Gráfico «{g.get('titulo')}»: falta al menos una medida.")
    query, objetos = {}, {}
    vt = TIPOS_GRAFICO[tipo]
    if tipo in ("tabla",):
        cols = [modelo.columna(c) for c in g.get("columnas_tabla", [])]
        query["Values"] = {"projections": [proy_columna(t, c) for t, c in cols] + [proy_medida(t, m) for t, m in medidas]}
        objetos = {"columnHeaders": props(backColor=color(C["tabla_enc"]), fontColor=color(C["texto"]), bold=lit(True),
                                          fontSize=lit(10), fontFamily=lit(FUENTE[1:-1])),
                   "values": props(fontSize=lit(10), fontColorPrimary=color(C["texto"]),
                                   backColorPrimary=color(C["blanco"]), backColorSecondary=color(C["blanco"])),
                   "grid": props(gridHorizontal=lit(True), gridHorizontalColor=color(C["linea"]),
                                 gridVertical=lit(False)),
                   "total": props(totals=lit(True), bold=lit(True))}
    elif tipo == "matriz":
        filas = [modelo.columna(c) for c in g.get("filas_matriz", [])]
        columnas = [modelo.columna(c) for c in g.get("columnas_matriz", [])]
        if not filas:
            raise ErrorEspecificacion(f"Matriz «{g.get('titulo')}»: falta «filas_matriz».")
        query["Rows"] = {"projections": [proy_columna(t, c) for t, c in filas]}
        if columnas:
            query["Columns"] = {"projections": [proy_columna(t, c) for t, c in columnas]}
        query["Values"] = {"projections": [proy_medida(t, m) for t, m in medidas]}
        objetos = {"columnHeaders": props(backColor=color(C["tabla_enc"]), fontColor=color(C["texto"]), bold=lit(True),
                                          fontSize=lit(10)),
                   "rowHeaders": props(fontSize=lit(10), fontColor=color(C["texto"])),
                   "values": props(fontSize=lit(10), fontColorPrimary=color(C["texto"])),
                   "subTotals": props(rowSubtotals=lit(True))}
    else:
        cat = modelo.columna(g.get("categoria", ""))
        query["Category"] = {"projections": [proy_columna(*cat, activa=True)]}
        query["Y"] = {"projections": [proy_medida(t, m) for t, m in medidas]}
        if g.get("serie"):
            query["Series"] = {"projections": [proy_columna(*modelo.columna(g["serie"]))]}
        if tipo in ("circular", "anillo"):
            objetos = {"labels": etiquetas_datos(labelStyle=lit("Category, percent of total")),
                       "legend": leyenda(False)}
        else:
            objetos = {"labels": etiquetas_datos(), "legend": leyenda(len(medidas) > 1 or bool(g.get("serie"))),
                       **ejes()}
    estado = {"queryState": query}
    if tipo in ("barras", "columnas") and g.get("orden", "descendente") != "ninguno":
        t, m = medidas[0]
        estado["sortDefinition"] = {"sort": [{"field": proy_medida(t, m)["field"], "direction": "Descending"}],
                                    "isDefaultSort": False}
    elif tipo == "lineas":
        t, c = cat
        estado["sortDefinition"] = {"sort": [{"field": proy_columna(t, c)["field"], "direction": "Ascending"}],
                                    "isDefaultSort": False}
    v = {"visualType": vt, "query": estado, "objects": objetos, "visualContainerObjects": marco_grafico(g["titulo"]),
         "drillFilterOtherVisuals": True}
    return contenedor(ident(pid, "graf", fila, col, g["titulo"]), x, y, ancho, alto, z, v)


# ---- Tema y recursos --------------------------------------------------------------------------------------------
def tema():
    """Tema Nebula escrito desde cero con el diseño V10.2 (4.8, 4.9, 4.10, 4.15)."""
    return {
        "name": "Tema_1_BI_Nebula",
        "dataColors": DATA_COLORS,
        "foreground": C["texto"], "foregroundNeutralSecondary": C["texto"], "foregroundNeutralTertiary": C["texto3"],
        "background": C["blanco"], "backgroundLight": C["pagina"], "backgroundNeutral": C["linea"],
        "tableAccent": C["tabla_enc"], "good": C["good"], "bad": C["bad"], "neutral": C["texto3"],
        "maximum": DATA_COLORS[0], "center": C["linea"], "minimum": "#E8F1FD",
        "textClasses": {
            "callout": {"fontSize": 16, "fontFace": "Segoe UI", "color": C["texto"]},
            "title": {"fontSize": 14, "fontFace": "Segoe UI", "color": C["texto"]},  # familia única (diseño 4.7);
            "header": {"fontSize": 12, "fontFace": "Segoe UI", "color": C["texto"]},  # la negrilla la ponen las piezas
            "label": {"fontSize": 10, "fontFace": "Segoe UI", "color": C["texto"]},
        },
        "visualStyles": {
            "page": {"*": {"background": [{"color": {"solid": {"color": C["pagina"]}}, "transparency": 0}],
                           "outspace": [{"color": {"solid": {"color": C["pagina"]}}}]}},
            "*": {"*": {"background": [{"show": True, "color": {"solid": {"color": C["blanco"]}}, "transparency": 0}],
                        "dropShadow": [{"show": False}]}},
        },
    }


# ---- Construcción -----------------------------------------------------------------------------------------------
def desktop_abierto(nombre: str) -> bool:
    """True si Power BI Desktop tiene abierto ESTE tablero (el título de la ventana es el nombre del PBIP).
    Si no se pueden leer los títulos, se asume abierto cuando hay cualquier Power BI Desktop en ejecución."""
    if sys.platform != "win32":
        return False
    r = subprocess.run(["powershell", "-NoProfile", "-Command",
                        "Get-Process PBIDesktop -ErrorAction SilentlyContinue | ForEach-Object { $_.MainWindowTitle }"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        t = subprocess.run(["tasklist", "/FI", "IMAGENAME eq PBIDesktop.exe", "/NH"], capture_output=True, text=True)
        return "PBIDesktop.exe" in t.stdout
    titulos = [t.strip() for t in r.stdout.splitlines() if t.strip()]
    return any(t == nombre or t.startswith(nombre + " ") or t == "" for t in titulos)


def huella(carpeta: Path) -> str:
    h = hashlib.sha256()
    for f in sorted(p for p in carpeta.rglob("*") if p.is_file() and ".pbi" not in p.parts):
        h.update(str(f.relative_to(carpeta)).replace("\\", "/").encode())
        h.update(f.read_bytes().replace(b"\r\n", b"\n"))
    return h.hexdigest()[:16]


def construir(bi: Path, forzar: bool) -> list[str]:
    nombre = bi.name
    espec_ruta = bi / f"{nombre} - especificacion.json"
    if not espec_ruta.exists():
        raise ErrorEspecificacion(f"No existe la especificación: {espec_ruta}")
    espec = json.loads(espec_ruta.read_text(encoding="utf-8-sig"))
    carpeta_modelo, carpeta_rep = bi / f"{nombre}.SemanticModel", bi / f"{nombre}.Report"
    modelo = Modelo(leer_modelo(carpeta_modelo))
    manifiesto_ruta = bi / f"{nombre} - construccion.json"
    definicion = carpeta_rep / "definition"
    if definicion.exists() and not forzar:
        anterior = json.loads(manifiesto_ruta.read_text(encoding="utf-8")) if manifiesto_ruta.exists() else {}
        if anterior.get("huella_reporte") != huella(carpeta_rep):
            raise CambiosFuera("El reporte tiene cambios que no vienen de la especificación (hechos en Power BI o a mano). "
                               "Pasarlos a la especificación antes de reconstruir, o usar --forzar si se aceptan perderlos.")
    fecha = espec.get("fecha_actualizacion", "Fecha De Actualización[Última Actualización]")
    medida_fecha = modelo.medida(fecha)
    guia = ancho_guia()
    notas = []

    paginas = espec.get("paginas") or []
    if not paginas:
        raise ErrorEspecificacion("La especificación no tiene páginas.")
    ids = {p["nombre"]: ident(nombre, "pagina", p["nombre"]) for p in paginas}

    # Archivos base del proyecto (solo si faltan: el logicalId no cambia entre construcciones)
    if not (bi / f"{nombre}.pbip").exists():
        escribir_json(bi / f"{nombre}.pbip", {"$schema": ESQ["pbip"], "version": "1.0",
                                              "artifacts": [{"report": {"path": f"{nombre}.Report"}}],
                                              "settings": {"enableAutoRecovery": True}})
    for tipo, carpeta in (("SemanticModel", carpeta_modelo), ("Report", carpeta_rep)):
        if not (carpeta / ".platform").exists():
            escribir_json(carpeta / ".platform", {"$schema": ESQ["platform"],
                                                  "metadata": {"type": tipo, "displayName": nombre},
                                                  "config": {"version": "2.0", "logicalId": str(uuid.uuid4())}})
    if not (carpeta_modelo / "definition.pbism").exists():
        escribir_json(carpeta_modelo / "definition.pbism", {"$schema": ESQ["pbism"], "version": "4.2", "settings": {}})
    escribir_json(carpeta_rep / "definition.pbir", {"$schema": ESQ["pbir"], "version": "4.0",
                                                    "datasetReference": {"byPath": {"path": f"../{nombre}.SemanticModel"}}})

    # Reporte: se reescribe completo desde la especificación
    if definicion.exists():
        shutil.rmtree(definicion)
    recursos = carpeta_rep / "StaticResources" / "RegisteredResources"
    if recursos.exists():
        shutil.rmtree(recursos)
    recursos.mkdir(parents=True)
    escribir_json(recursos / "Tema_1_BI_Nebula.json", tema())
    if not LOGO.exists():
        raise ErrorEspecificacion(f"Falta el logo oficial: {LOGO}. Informar y pedirlo; no sustituirlo.")
    shutil.copyfile(LOGO, recursos / "Logo_Nebula.png")
    escribir_json(definicion / "version.json", {"$schema": ESQ["version"], "version": "2.0.0"})
    version_tema = {"visual": "2.13.0", "report": "3.3.0", "page": "2.1.0"}
    escribir_json(definicion / "report.json", {
        "$schema": ESQ["report"],
        "themeCollection": {"customTheme": {"name": "Tema_1_BI_Nebula.json", "reportVersionAtImport": version_tema,
                                            "type": "RegisteredResources"}},
        "resourcePackages": [{"name": "RegisteredResources", "type": "RegisteredResources", "items": [
            {"name": "Tema_1_BI_Nebula.json", "path": "Tema_1_BI_Nebula.json", "type": "CustomTheme"},
            {"name": "Logo_Nebula.png", "path": "Logo_Nebula.png", "type": "Image"}]}],
        "settings": {"useStylableVisualContainerHeader": True, "exportDataMode": "AllowSummarized",
                     "defaultDrillFilterOtherVisuals": True, "allowChangeFilterTypes": True,
                     "useEnhancedTooltips": True, "useDefaultAggregateDisplayName": True}})
    escribir_json(definicion / "pages" / "pages.json", {"$schema": ESQ["pages"], "pageOrder": list(ids.values()),
                                                         "activePageName": ids[paginas[0]["nombre"]]})

    for p in paginas:
        pid = ids[p["nombre"]]
        carpeta_p = definicion / "pages" / pid
        escribir_json(carpeta_p / "page.json", {
            "$schema": ESQ["page"], "name": pid, "displayName": p["nombre"], "displayOption": "FitToPage",
            "height": LIENZO[1], "width": LIENZO[0],
            "objects": {"background": props(color=color(C["pagina"]), transparency=lit(0))}})
        piezas = [fondo_header(pid)]
        texto_titulo = p.get("titulo") or p["nombre"]
        v_titulo, a = titulo(pid, texto_titulo)
        x_sep = TITULO["x"] + a + SEPARADOR["despues_titulo"]
        x_fecha = x_sep + FECHA["despues_separador"]  # 15 px después del separador (17 §2)
        if x_fecha > FECHA["x_max"]:
            raise ErrorEspecificacion(f"Título «{texto_titulo}» muy largo: proponer un título corto al analista (17 §2.1).")
        piezas += [v_titulo, separador(pid, x_sep), fecha_actualizacion(pid, x_fecha, medida_fecha),
                   linea_fecha(pid, x_fecha), logo(pid, "Logo_Nebula.png")]

        modo_fecha = espec.get("filtro_fecha", "jerarquia")
        if modo_fecha not in MODOS_FILTRO_FECHA:
            raise ErrorEspecificacion(f"«filtro_fecha» debe ser {' o '.join(MODOS_FILTRO_FECHA)} (17 §4.2).")
        try:
            if modo_fecha == "jerarquia":
                segs = [{"columnas": [modelo.columna(c) for c in FILTRO_FECHA["campos"]], "titulo": FILTRO_FECHA["titulo"],
                         "valor_mas_largo": FILTRO_FECHA["valor_mas_largo"], "abrir_hasta": FILTRO_FECHA["abrir_hasta"]}]
            else:
                segs = [{"columnas": [modelo.columna(c) for c in f["campos"]], "titulo": f["titulo"],
                         "valor_mas_largo": f["valor_mas_largo"]} for f in FILTROS_FECHA_SEPARADOS]
        except ErrorEspecificacion as e:
            raise ErrorEspecificacion(f"{e} Todo tablero lleva la tabla Calendario estándar (regla 20) para el filtro de fecha.")
        for s in p.get("segmentaciones", []):
            segs.append({**s, "columnas": [modelo.columna(s["campo"])]})
        if len(segs) > SEG["max_cantidad"]:
            raise ErrorEspecificacion(f"Página «{p['nombre']}»: más de {SEG['max_cantidad']} filtros; preguntar al analista.")
        anchos, origenes = zip(*[ancho_segmentacion(s, guia) for s in segs]) if segs else ((), ())
        anchos = acomodar_fila(list(anchos))
        x = SEG["x0"]
        for i, (s, ancho, origen) in enumerate(zip(segs, anchos, origenes)):
            piezas.append(segmentacion(pid, i, x, ancho, s["columnas"], s["titulo"], s.get("abrir_hasta", 0)))
            notas.append(f"{p['nombre']} · filtro «{s['titulo']}»: ancho {ancho} ({origen})")
            x += ancho + SEG["separacion"]

        kpis = p.get("kpis", [])
        if len(kpis) > 6:
            raise ErrorEspecificacion(f"Página «{p['nombre']}»: máximo 6 KPI en la fila (17 §3).")
        for i, (k, (xk, ak)) in enumerate(zip(kpis, posiciones_kpi(len(kpis)))):
            piezas.append(tarjeta_kpi(pid, i, xk, ak, modelo.medida(k["medida"]), k["titulo"], k.get("color", "neutro")))

        for i, b in enumerate(p.get("botones", [])[:3]):
            if b["pagina"] not in ids:
                raise ErrorEspecificacion(f"Botón «{b['texto']}»: la página «{b['pagina']}» no existe en la especificación.")
            piezas.append(boton(pid, i, b["texto"], ids[b["pagina"]], b.get("variante", "menu")))

        ocupadas = set()
        for i, g in enumerate(p.get("graficos", [])):
            celdas = {(int(g.get("fila", 1)), c) for c in range(int(g.get("columna", 1)),
                                                               int(g.get("columna", 1)) + int(g.get("columnas", 1)))}
            if celdas & ocupadas:
                raise ErrorEspecificacion(f"Gráfico «{g.get('titulo')}» se monta sobre otro (fila/columna repetida).")
            ocupadas |= celdas
            if g.get("tipo") == "lineas" and campo(g.get("categoria", "x[x]")) != campo(EJE_TIEMPO):
                notas.append(f"AVISO {p['nombre']} · «{g.get('titulo')}»: los gráficos de tiempo usan {EJE_TIEMPO} "
                             "(«Enero 2026»); confirmar con el analista si es otra cosa.")
            piezas.append(grafico(pid, g, modelo, 8000 + i))

        for v in piezas:
            escribir_json(carpeta_p / "visuals" / v["name"] / "visual.json", v)

    escribir_json(manifiesto_ruta, {"programa": f"construir_reporte.py v{VERSION}", "especificacion": espec_ruta.name,
                                    "huella_reporte": huella(carpeta_rep)})
    return notas


class CambiosFuera(Exception):
    pass


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap =argparse.ArgumentParser(description="Construye desde cero el reporte PBIR de un tablero nuevo (regla 20).")
    sub = ap.add_subparsers(dest="comando", required=True)
    c = sub.add_parser("construir")
    c.add_argument("--bi", required=True, help="Carpeta de trabajo: 01_bi/01_versiones/01_ia/[Nombre exacto BI]")
    c.add_argument("--forzar", action="store_true", help="Reconstruir aunque el reporte tenga cambios hechos fuera")
    a = ap.parse_args(argv)
    bi = Path(a.bi)
    if not bi.is_absolute():
        bi = (Path.cwd() / bi).resolve()
    if "01_ia" not in bi.parts:
        print("ERROR: solo se construye en la carpeta de trabajo 01_ia (nunca en una versión guardada).")
        return 2
    if desktop_abierto(bi.name):
        print(f"DETENIDO: «{bi.name}» está abierto en Power BI Desktop. Ciérralo antes de que la IA escriba archivos (regla 19 §2).")
        return 3
    try:
        notas = construir(bi, a.forzar)
    except CambiosFuera as e:
        print(f"DETENIDO: {e}")
        return 4
    except (ErrorEspecificacion, KeyError, json.JSONDecodeError) as e:
        print(f"ERROR: {e}")
        return 2
    print(f"OK: reporte construido en {bi.name}")
    for n in notas:
        print(f"  - {n}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
