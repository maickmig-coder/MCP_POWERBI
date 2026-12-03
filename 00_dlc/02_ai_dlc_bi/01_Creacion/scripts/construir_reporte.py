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

VERSION = "1.1.0"  # 1.1.0 (2026-12-02): organización flexible sin cantidades máximas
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
    "bookmark": f"{FAB}/item/report/definition/bookmark/2.1.0/schema.json",
    "bookmarks": f"{FAB}/item/report/definition/bookmarksMetadata/1.0.0/schema.json",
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
# "ninguno": solo cuando la fuente no tiene ninguna fecha y el analista lo decide en el levantamiento (2026-12-02);
# entonces no se exige el Calendario.
MODOS_FILTRO_FECHA = ("jerarquia", "separado", "ninguno")
EJE_TIEMPO = "Calendario[Mes Año]"  # lo que se pide en la especificación para un gráfico «por mes»
EJE_TIEMPO_NIVELES = ["Calendario[Año]", "Calendario[Mes Corto]"]  # cómo se dibuja en líneas y columnas (17 §6)
TABLA_CALENDARIO = "Calendario"
LOGO_POS = dict(x=1144, y=23, ancho=121, alto=29)  # medida de GC - Flotillas, imagen en «Ajustar» (decisión 2026-12-01)
# Organización flexible (decisión 2026-12-02): no hay cantidades máximas de filtros, KPI, botones ni gráficos; el
# programa acomoda las piezas y solo se detiene si algo no cabe sin verse saturado (17 §3).
# Ancho = 8 × L + 65, +16 por nivel extra de jerarquía (decisión 2026-12-01: con 7 × L + 40 la lista se cortaba).
# Filtros en una sola fila siempre que se pueda; una fila más (y 150, 225…) solo en casos atípicos, y el encabezado
# crece 75 por cada fila extra.
SEG = dict(x0=9, y=75, alto=69, separacion=6, paso_fila=75, minimo=110, maximo=220, fila=1262, tope_valor=30,
           px_por_caracter=8, margen=65, por_nivel=16)
CUERPO = dict(x0=14, x1=1266, abajo=706, separacion=9)  # márgenes de 14 a los lados y abajo (17 §1)
# KPI siempre al centro, repartidos a lo ancho del espacio libre (hasta x 1130 si hay botones de navegación).
KPI = dict(alto=80, ancho_min=120, separacion=9, x1_con_botones=1130)
# Botones de navegación (a otras páginas): siempre a la derecha, uno debajo del otro, sin límite de cantidad.
BOTON = dict(x=1144, ancho=124, alto=29, despues_header=10, paso=33)
NOTA = dict(alto=26, despues=4)  # texto auxiliar opcional (diseño 4.7: auxiliar 10, `#898C93`); sin relleno interno:
# con 22 de alto y el relleno de Power BI la letra salía cortada por abajo (ensayo 2026-12-02)
GRAF = dict(alto_min=180, ancho_min=300)  # por debajo se ve saturado: otra página o una vista con marcadores
# Vistas con marcadores (17 §3.2): botones encima del gráfico que cambian cuál se ve en ese mismo lugar.
# Ancho del botón = 8 × caracteres + 30 (mínimo 90); el gráfico queda 6 debajo de la fila de botones.
VISTA = dict(alto_boton=29, separacion=6, px_por_caracter=8, margen=30, ancho_min=90)
# Botones de vista DENTRO del gráfico, arriba a la derecha en la línea del título (gráficos; decisión 2026-12-02):
# más pequeños y el gráfico no pierde alto. Las tablas y matrices llevan la fila de botones encima (VISTA).
VISTA_DENTRO = dict(alto_boton=27, letra=10, separacion=5, px_por_caracter=8, margen=28, ancho_min=70, arriba=5,
                    derecha=8, px_titulo=9)
# Ancho inicial de una segmentación sin datos (17 §4.1, paso 3)
POR_DEFECTO = [
    (("año", "anio", "trimestre"), 115), (("mes",), 145),  # mes: «Septiembre» (10) con 8 × L + 65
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


def fondo_header(pid, alto=HEADER_ALTO):
    v = {"visualType": "shape", "objects": {
        "shape": props(tileShape=lit("rectangle")),
        "rotation": props(shapeAngle={"expr": {"Literal": {"Value": "0L"}}}),
        "outline": props(show=lit(False)),
        "fill": [{"properties": {"fillColor": color(C["header"])}, "selector": {"id": "default"}}]},
        "visualContainerObjects": {**sin_borde_ni_sombra(), "background": props(show=lit(False))},
        "drillFilterOtherVisuals": True}
    return contenedor(ident(pid, "header"), 0, 0, LIENZO[0], alto, 0, v, howCreated="InsertVisualButton")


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


def _ocupa(anchos) -> int:
    return sum(anchos) + SEG["separacion"] * (len(anchos) - 1)


def acomodar_filtros(anchos: list[int]) -> list[tuple[int, int, int]]:
    """Posición (x, y, ancho) de cada filtro (17 §4.1, paso 4).
    1) Una sola fila siempre que se pueda: si no caben, se angosta primero el más ancho, de 5 en 5, sin bajar de 110.
    2) Solo si aun así no caben (caso atípico), pasan a filas siguientes con su ancho calculado, en el mismo orden."""
    angostos = list(anchos)
    while angostos and _ocupa(angostos) > SEG["fila"]:
        i = max(range(len(angostos)), key=lambda k: angostos[k])
        if angostos[i] <= SEG["minimo"]:
            break
        angostos[i] = max(SEG["minimo"], angostos[i] - 5)
    if not angostos or _ocupa(angostos) <= SEG["fila"]:
        filas = [angostos]
    else:
        filas, actual = [], []
        for a in anchos:
            if actual and _ocupa(actual + [a]) > SEG["fila"]:
                filas.append(actual)
                actual = []
            actual.append(a)
        filas.append(actual)
    pos = []
    for n, fila in enumerate(filas):
        x = SEG["x0"]
        for a in fila:
            pos.append((x, SEG["y"] + n * SEG["paso_fila"], a))
            x += a + SEG["separacion"]
    return pos


def alto_header(filas_filtros: int) -> int:
    """156 con una fila de filtros; +75 por cada fila extra (17 §2)."""
    return HEADER_ALTO + SEG["paso_fila"] * max(0, filas_filtros - 1)


def repartir(espacio: float, pesos: list[float], separacion: float) -> list[tuple[float, float]]:
    """Reparte un espacio en piezas proporcionales a sus pesos, con separación pareja: [(desplazamiento, tamaño)]."""
    util = espacio - separacion * (len(pesos) - 1)
    total, d, salida = sum(pesos), 0.0, []
    for p in pesos:
        t = util * p / total
        salida.append((round(d, 2), round(t, 2)))
        d += t + separacion
    return salida


def expansion(cols, abrir_hasta):
    """Deja desplegados los primeros `abrir_hasta` niveles de una jerarquía (ej.: 1 = años abiertos mostrando meses)."""
    niveles = []
    for n, (t, c) in enumerate(cols):
        niveles.append({"queryRefs": [f"{t}.{c}"], "isCollapsed": n >= abrir_hasta,
                        "identityKeys": [{"Column": {"Expression": {"SourceRef": {"Entity": t}}, "Property": c}}]})
    return [{"roles": ["Values"], "levels": niveles, "root": {"isToggled": True}}]


def segmentacion(pid, i, x, y, ancho, cols, texto, abrir_hasta=0):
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
    # Sincronizado en todas las páginas: los filtros del mismo campo comparten grupo, así lo que se elige en una página
    # se mantiene en las demás (decisión 2026-12-02, 17 §4).
    v["syncGroup"] = {"groupName": "Filtro " + " > ".join(f"{tt}.{cc}" for tt, cc in cols),
                      "fieldChanges": True, "filterChanges": True}
    return contenedor(ident(pid, "seg", t, c), x, y, ancho, SEG["alto"], 7000 + i, v)


def posiciones_kpi(n, y0, x1, x0=CUERPO["x0"]):
    """KPI al centro, repartidos a lo ancho de x 14 a `x1` con separación 9 (17 §3).
    Si con todos en una fila quedarían de menos de 120, pasan a una fila más (repartidos parejo)."""
    if not n:
        return []
    espacio = x1 - x0
    por_fila = max(1, int((espacio + KPI["separacion"]) // (KPI["ancho_min"] + KPI["separacion"])))
    filas = math.ceil(n / por_fila)
    base, extra = divmod(n, filas)
    pos, i = [], 0
    for f in range(filas):
        m = base + (1 if f < extra else 0)
        y = y0 + f * (KPI["alto"] + KPI["separacion"])
        for dx, ancho in repartir(espacio, [1] * m, KPI["separacion"]):
            pos.append((x0 + dx, y, ancho))
            i += 1
    return pos


def nota(pid, texto, y):
    """Texto auxiliar opcional: aclaraciones de reglas de negocio o fuente de los datos (diseño 4.7, `#898C93`)."""
    v = {"visualType": "textbox", "objects": {"general": [{"properties": {"paragraphs": [{"textRuns": [
        {"value": texto, "textStyle": {"fontSize": "10pt", "color": C["texto3"], "fontFamily": "Segoe UI"}}]}]}}]},
        "visualContainerObjects": {**sin_borde_ni_sombra(), "background": props(show=lit(False)),
                                   "padding": props(top=lit(0), bottom=lit(0), left=lit(0), right=lit(0))},
        "drillFilterOtherVisuals": True}
    return contenedor(ident(pid, "nota"), CUERPO["x0"], y, CUERPO["x1"] - CUERPO["x0"], NOTA["alto"], 4800, v)


VALOR_KPI = {"completo": 1, "resumido": 0}  # unidades de Power BI: 1 = ninguna (12.493); 0 = automáticas (12 mil, 1,2 mil M)


def tarjeta_kpi(pid, i, x, y, ancho, med, texto, tono, valor="completo"):
    t, m = med
    if tono not in COLOR_KPI:
        raise ErrorEspecificacion(f"Color de KPI «{tono}» no válido: {', '.join(COLOR_KPI)}.")
    if valor not in VALOR_KPI:
        raise ErrorEspecificacion(f"KPI «{texto}»: «valor» debe ser {' o '.join(VALOR_KPI)} (17 §5).")
    v = {"visualType": "card",
         "query": {"queryState": {"Values": {"projections": [proy_medida(t, m)]}}},
         "objects": {
             "labels": props(fontSize=lit(16), bold=lit(True), color=color(COLOR_KPI[tono]),
                             fontFamily=lit(FUENTE[1:-1]), labelDisplayUnits=lit(VALOR_KPI[valor])),
             "categoryLabels": props(show=lit(False))},
         "visualContainerObjects": {
             "title": props(show=lit(True), text=lit(texto), alignment=lit("center"), fontSize=lit(10),
                            bold=lit(False), fontColor=color(C["texto"]), fontFamily=lit(FUENTE[1:-1])),
             "background": props(show=lit(True), color=color(C["blanco"]), transparency=lit(0)),
             "border": props(show=lit(True), color=color(C["blanco"]), radius=lit(6)),
             "dropShadow": props(show=lit(False)), "subTitle": props(show=lit(False)),
             "padding": props(top=lit(7))},
         "drillFilterOtherVisuals": True}
    return contenedor(ident(pid, "kpi", t, m, i), x, y, ancho, KPI["alto"], 5000 + i, v)


def boton(pid, i, texto, destino_id, variante, y, x=BOTON["x"], ancho=BOTON["ancho"], marcador=None, clave="boton",
          z=None, alto=BOTON["alto"], letra=12):
    """Botón de navegación a otra página o, con `marcador`, botón de vista que aplica ese marcador."""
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
                                 "fontSize": lit(letra), "fontFamily": lit(FUENTE[1:-1])},
                  "selector": {"id": "default"}}],
        "fill": ([{"properties": {"show": lit(True)}},
                  {"properties": {"fillColor": color(fondo), "transparency": lit(0)}, "selector": {"id": "default"}}]
                 if fondo else props(show=lit(False)))},
        "visualContainerObjects": {
            "visualLink": (props(show=lit(True), type=lit("Bookmark"), bookmark=lit(marcador)) if marcador else
                           props(show=lit(True), type=lit("PageNavigation"), navigationSection=lit(destino_id))),
            "border": props(show=lit(bool(borde)), color=color(borde or C["blanco"]), radius=lit(6)),
            "background": props(show=lit(False)), "dropShadow": props(show=lit(False))},
        "drillFilterOtherVisuals": True}
    return contenedor(ident(pid, clave, i), x, y, ancho, alto, z if z is not None else 6000 + i, v,
                      howCreated="InsertVisualButton")


BOTON_VISTA_PAGINA = dict(x=14, ancho=124)  # a la izquierda de los KPI, uno debajo del otro (en prueba, ensayo)


def marcador(pid, pagina, nombre, texto, objetivos, visibles, tipo_de):
    contenedores = {}
    for n in objetivos:
        estado = {"visualType": tipo_de[n]}
        if n not in visibles:
            estado["display"] = {"mode": "hidden"}
        contenedores[n] = {"singleVisual": estado}
    return {"$schema": ESQ["bookmark"], "displayName": f"{pagina} · {texto}", "name": nombre,
            "options": {"applyOnlyToTargetVisuals": True, "targetVisualNames": objetivos, "suppressData": True},
            "explorationState": {"version": "1.3", "activeSection": pid,
                                 "sections": {pid: {"visualContainers": contenedores}}}}


def vistas_pagina(pid, pagina, vp, modelo, y_botones, y_cuerpo):
    """Vistas de hoja completa (en prueba): botones a la izquierda de los KPI, uno debajo del otro; cada botón muestra
    su propio grupo de filas de gráficos y oculta los de las demás vistas. Filtros y KPI no cambian."""
    if len(vp) < 2:
        raise ErrorEspecificacion(f"Página «{pagina}»: «vistas_pagina» necesita al menos 2 vistas.")
    textos = [v.get("boton") for v in vp]
    if not all(textos) or len(set(textos)) != len(textos):
        raise ErrorEspecificacion(f"Página «{pagina}»: cada vista de página lleva un «boton» con texto distinto.")
    marcadores_n = [ident(pid, "marcador_pagina", t) for t in textos]
    grupos, activos, inactivos, por_defecto = [], [], [], []
    marcadores_internos, grupos_internos = [], []
    for k, v in enumerate(vp):
        piezas_k = []
        for i, (g, xg, yg, ag, hg) in enumerate(posiciones_graficos(v.get("graficos", []), y_cuerpo,
                                                                     f"{pagina} · {textos[k]}")):
            g2 = {**g, "columna": f"vp{k}-{g.get('columna', i)}"}
            if g.get("vistas"):
                # Un gráfico con sus propias vistas dentro de una vista de hoja: su marcador solo cambia ese gráfico;
                # el marcador de la hoja lo deja en su primera opción (es una «foto» de la hoja).
                pz, lm, gr = vistas(pid, pagina, g2, modelo, 20000 + 200 * k + 40 * i, xg, yg, ag, hg)
                piezas_k += pz
                marcadores_internos += lm
                grupos_internos.append(gr)
            else:
                piezas_k.append(grafico(pid, g2, modelo, 9500 + 50 * k + i, xg, yg, ag, hg))
        grupos.append(piezas_k)
        por_defecto.append({pz["name"] for pz in piezas_k if not pz.get("isHidden")})
        yb = y_botones + k * BOTON["paso"]
        activos.append(boton(pid, k, textos[k], None, "menu", yb, x=BOTON_VISTA_PAGINA["x"],
                             ancho=BOTON_VISTA_PAGINA["ancho"], marcador=marcadores_n[k], clave="vista-pagina-on",
                             z=6500 + k))
        inactivos.append(boton(pid, k, textos[k], None, "primario", yb, x=BOTON_VISTA_PAGINA["x"],
                               ancho=BOTON_VISTA_PAGINA["ancho"], marcador=marcadores_n[k], clave="vista-pagina-off",
                               z=6500 + k))
    for k in range(len(vp)):
        if k:
            activos[k]["isHidden"] = True
            for pz in grupos[k]:
                pz["isHidden"] = True
        else:
            inactivos[k]["isHidden"] = True
    piezas = [pz for gr in grupos for pz in gr] + activos + inactivos
    objetivos = [pz["name"] for pz in piezas]
    tipo_de = {pz["name"]: pz["visual"]["visualType"] for pz in piezas}
    lista = []
    for k, t in enumerate(textos):
        visibles = por_defecto[k] | {activos[k]["name"]} | \
                   {inactivos[j]["name"] for j in range(len(vp)) if j != k}
        lista.append(marcador(pid, pagina, marcadores_n[k], t, objetivos, visibles, tipo_de))
    grupo = {"name": ident(pid, "grupo_vistas_pagina"), "displayName": f"{pagina} · vistas de página",
             "children": marcadores_n}
    return piezas, lista + marcadores_internos, [grupo] + grupos_internos


def vistas(pid, pagina, g, modelo, z0, x, y, ancho, alto):
    """Un lugar del cuerpo con varias vistas (17 §3.2): botones arriba, un gráfico por vista en el mismo lugar y un
    marcador por vista que muestra su gráfico y oculta los demás, sin tocar los filtros (suppressData).
    Cada botón tiene dos versiones en el mismo lugar: activa (azul lleno) e inactiva (blanca con borde)."""
    vs = g.get("vistas") or []
    if len(vs) < 2:
        raise ErrorEspecificacion(f"Página «{pagina}»: «vistas» necesita al menos 2 vistas, cada una con su «boton».")
    textos = [v.get("boton") for v in vs]
    if not all(textos) or len(set(textos)) != len(textos):
        raise ErrorEspecificacion(f"Página «{pagina}»: cada vista lleva un «boton» con texto distinto.")
    # Gráficos: botones dentro, arriba a la derecha. Tablas y matrices: fila de botones encima (aprobado en el ensayo).
    modo = g.get("botones_vista") or ("arriba" if any(v.get("tipo") in ("tabla", "matriz") for v in vs) else "dentro")
    if modo not in ("dentro", "arriba"):
        raise ErrorEspecificacion(f"Página «{pagina}»: «botones_vista» debe ser dentro o arriba (17 §3.2).")
    P = VISTA_DENTRO if modo == "dentro" else VISTA
    anchos = [max(P["ancho_min"], int(5 * math.ceil((P["px_por_caracter"] * len(t) + P["margen"]) / 5)))
              for t in textos]
    total_botones = sum(anchos) + P["separacion"] * (len(anchos) - 1)
    if modo == "dentro":
        titulo_mas_largo = max(len(v.get("titulo", "")) for v in vs)
        if titulo_mas_largo * P["px_titulo"] + 16 + total_botones + P["derecha"] > ancho:
            raise ErrorEspecificacion(f"Página «{pagina}»: los botones de vista ({', '.join(textos)}) chocan con el título "
                                      "del gráfico: títulos o botones más cortos, o más ancho para ese lugar (17 §3.2).")
        y_graf, alto_graf = y, alto
        y_boton, bx = y + P["arriba"], x + ancho - P["derecha"] - total_botones
    else:
        if total_botones > ancho:
            raise ErrorEspecificacion(f"Página «{pagina}»: los botones de vista ({', '.join(textos)}) no caben encima del "
                                      "gráfico: textos más cortos o más ancho para ese lugar (17 §3.2).")
        y_graf = y + P["alto_boton"] + P["separacion"]
        alto_graf = round(alto - P["alto_boton"] - P["separacion"], 2)
        y_boton, bx = y, x
    if alto_graf < GRAF["alto_min"]:
        raise ErrorEspecificacion(f"Página «{pagina}»: con los botones de vista el gráfico queda de {alto_graf:.0f} de "
                                  f"alto (mínimo {GRAF['alto_min']}): darle más alto a esa fila (17 §3.2).")
    clave = f"{g.get('fila', 1)}-{g.get('columna', 0)}"
    marcadores = [ident(pid, "marcador", clave, t) for t in textos]
    piezas, graficos_v, activos, inactivos = [], [], [], []
    for k, v in enumerate(vs):
        vis = grafico(pid, {**v, "fila": g.get("fila", 1), "columna": f"{clave}-vista-{k}"}, modelo, z0 + k,
                      x, y_graf, ancho, alto_graf)
        graficos_v.append(vis)
    for k, (t, a) in enumerate(zip(textos, anchos)):
        act = boton(pid, k, t, None, "menu", y_boton, x=bx, ancho=a, marcador=marcadores[k], clave=f"vista-on-{clave}",
                    z=z0 + 10 + k, alto=P["alto_boton"], letra=P.get("letra", 12))
        ina = boton(pid, k, t, None, "primario", y_boton, x=bx, ancho=a, marcador=marcadores[k],
                    clave=f"vista-off-{clave}", z=z0 + 10 + k, alto=P["alto_boton"], letra=P.get("letra", 12))
        activos.append(act)
        inactivos.append(ina)
        bx += a + P["separacion"]
    # Estado inicial = primera vista
    for k in range(len(vs)):
        if k:
            graficos_v[k]["isHidden"] = True
            activos[k]["isHidden"] = True
        else:
            inactivos[k]["isHidden"] = True
    piezas = graficos_v + activos + inactivos
    objetivos = [p["name"] for p in piezas]
    tipo_de = {p["name"]: p["visual"]["visualType"] for p in piezas}
    lista = []
    for k, t in enumerate(textos):
        visibles = {graficos_v[k]["name"], activos[k]["name"]} | {inactivos[j]["name"] for j in range(len(vs)) if j != k}
        contenedores = {}
        for n in objetivos:
            estado = {"visualType": tipo_de[n]}
            if n not in visibles:
                estado["display"] = {"mode": "hidden"}
            contenedores[n] = {"singleVisual": estado}
        lista.append({"$schema": ESQ["bookmark"], "displayName": f"{pagina} · {t}", "name": marcadores[k],
                      "options": {"applyOnlyToTargetVisuals": True, "targetVisualNames": objetivos,
                                  "suppressData": True},
                      "explorationState": {"version": "1.3", "activeSection": pid,
                                           "sections": {pid: {"visualContainers": contenedores}}}})
    grupo = {"name": ident(pid, "grupo_vistas", clave), "displayName": f"{pagina} · vistas {clave}",
             "children": marcadores}
    return piezas, lista, grupo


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


def entero(n):
    """Literal entero de Power BI (sufijo L), como lo escribe Desktop para el alto máximo del eje."""
    return {"expr": {"Literal": {"Value": f"{int(n)}L"}}}


# Etiquetas del eje completas, sin «…» (decisión 2026-12-02, ensayo): el eje puede ocupar hasta el 50 % del gráfico
# («Alto máximo» en Power BI) y, en el eje de tiempo, cada mes tiene ancho para «Ene 26» (mes corto del Calendario):
# 12 meses caben en un gráfico de media fila.
EJE = dict(alto_maximo=50, ancho_mes=45)


def ejes(eje_tiempo=False):
    comun = dict(fontSize=lit(10), labelColor=color(C["texto"]), fontFamily=lit(FUENTE[1:-1]),
                 showAxisTitle=lit(False))
    cat = dict(show=lit(True), maxMarginFactor=entero(EJE["alto_maximo"]), **comun)
    if eje_tiempo:
        cat["preferredCategoryWidth"] = lit(EJE["ancho_mes"])
        # Sin concatenar: mes arriba y año abajo, una vez por grupo (con concatenar, Power BI ponía «2026 / Ene»).
        cat["concatenateLabels"] = lit(False)
    return {"categoryAxis": props(**cat), "valueAxis": props(show=lit(False), **comun)}


def leyenda(mostrar):
    return props(show=lit(mostrar), showTitle=lit(False), position=lit("Top"), fontSize=lit(10),
                 labelColor=color(C["texto"]))


def posiciones_graficos(graficos, y0, pagina) -> list[tuple[dict, float, float, float, float]]:
    """Cuerpo flexible (17 §3): cada `fila` lleva los gráficos que tenga, repartidos a lo ancho según `columnas`
    (peso; 1 por defecto) y en el orden de `columna`; las filas se reparten parejo el alto que queda hasta y 706.
    Se detiene si un gráfico quedaría más pequeño que 300 × 180 (se vería saturado)."""
    if not graficos:
        return []
    filas: dict[int, list[tuple[int, int, dict]]] = {}
    for orden, g in enumerate(graficos):
        try:
            f, c, peso = int(g.get("fila", 1)), int(g.get("columna", orden + 1)), float(g.get("columnas", 1))
        except (TypeError, ValueError):
            raise ErrorEspecificacion(f"Gráfico «{g.get('titulo')}»: «fila», «columna» y «columnas» son números.")
        if f < 1 or peso <= 0:
            raise ErrorEspecificacion(f"Gráfico «{g.get('titulo')}»: «fila» desde 1 y «columnas» mayor que 0.")
        filas.setdefault(f, []).append((c, orden, g))
    alto_total = CUERPO["abajo"] - y0
    tramos = repartir(alto_total, [1] * len(filas), CUERPO["separacion"])
    salida = []
    for (dy, alto), f in zip(tramos, sorted(filas)):
        fila = sorted(filas[f])
        if alto < GRAF["alto_min"]:
            raise ErrorEspecificacion(
                f"Página «{pagina}»: con {len(filas)} filas de gráficos cada una queda de {alto:.0f} de alto (mínimo "
                f"{GRAF['alto_min']}): se vería saturado. Pasar gráficos a otra página o a una vista con marcadores (17 §3).")
        anchos = repartir(CUERPO["x1"] - CUERPO["x0"], [float(g.get("columnas", 1)) for _, _, g in fila],
                          CUERPO["separacion"])
        for (dx, ancho), (_, _, g) in zip(anchos, fila):
            if ancho < GRAF["ancho_min"]:
                raise ErrorEspecificacion(
                    f"Página «{pagina}», fila {f}: «{g.get('titulo')}» queda de {ancho:.0f} de ancho (mínimo "
                    f"{GRAF['ancho_min']}): se vería saturado. Pasar gráficos a otra fila, página o vista (17 §3).")
            salida.append((g, CUERPO["x0"] + dx, y0 + dy, ancho, alto))
    return salida


def grafico(pid, g, modelo: Modelo, z, x, y, ancho, alto):
    tipo = g.get("tipo")
    if tipo not in TIPOS_GRAFICO:
        raise ErrorEspecificacion(f"Tipo de gráfico «{tipo}» no válido: {', '.join(TIPOS_GRAFICO)}.")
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
        if tipo in ("lineas", "columnas") and cat == campo(EJE_TIEMPO):
            # Eje de tiempo en dos niveles, abiertos los dos (decisión 2026-12-02, ensayo): meses cortos arriba
            # (Ene, Feb…) y el año debajo, una vez por grupo. Así ninguna etiqueta se corta ni se parte distinto.
            niveles = [modelo.columna(n) for n in EJE_TIEMPO_NIVELES]
            query["Category"] = {"projections": [proy_columna(*n, activa=True) for n in niveles]}
            cat = niveles[0]  # orden cronológico por Año; los meses siguen el orden de su columna (Número Mes)
        else:
            query["Category"] = {"projections": [proy_columna(*cat, activa=True)]}
        query["Y"] = {"projections": [proy_medida(t, m) for t, m in medidas]}
        if g.get("serie"):
            query["Series"] = {"projections": [proy_columna(*modelo.columna(g["serie"]))]}
        if tipo in ("circular", "anillo"):
            objetos = {"labels": etiquetas_datos(labelStyle=lit("Category, percent of total")),
                       "legend": leyenda(False)}
        else:
            objetos = {"labels": etiquetas_datos(), "legend": leyenda(len(medidas) > 1 or bool(g.get("serie"))),
                       **ejes(eje_tiempo=cat[0] == TABLA_CALENDARIO and tipo in ("lineas", "columnas"))}
    estado = {"queryState": query}
    # Orden automático según lo que se ve (decisión 2026-12-02; 17 §6):
    # - eje de tiempo (columna del Calendario) → orden cronológico (las columnas de texto se ordenan por su columna de orden);
    # - ranking (barras o columnas por otra categoría) → de mayor a menor por la medida.
    if tipo in ("lineas", "barras", "columnas"):
        t, c = cat
        if t == TABLA_CALENDARIO or tipo == "lineas":
            estado["sortDefinition"] = {"sort": [{"field": proy_columna(t, c)["field"], "direction": "Ascending"}],
                                        "isDefaultSort": False}
        else:
            tm, m = medidas[0]
            estado["sortDefinition"] = {"sort": [{"field": proy_medida(tm, m)["field"], "direction": "Descending"}],
                                        "isDefaultSort": False}
    v = {"visualType": vt, "query": estado, "objects": objetos, "visualContainerObjects": marco_grafico(g["titulo"]),
         "drillFilterOtherVisuals": True}
    return contenedor(ident(pid, "graf", g.get("fila", 1), g.get("columna", z), g["titulo"]), x, y, ancho, alto, z, v)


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

    marcadores, grupos_marcadores = [], []
    for p in paginas:
        pid = ids[p["nombre"]]
        carpeta_p = definicion / "pages" / pid
        escribir_json(carpeta_p / "page.json", {
            "$schema": ESQ["page"], "name": pid, "displayName": p["nombre"], "displayOption": "FitToPage",
            "height": LIENZO[1], "width": LIENZO[0],
            "objects": {"background": props(color=color(C["pagina"]), transparency=lit(0))}})
        piezas = []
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
            elif modo_fecha == "ninguno":
                segs = []
                notas.append(f"AVISO {p['nombre']} · sin filtro de fecha («filtro_fecha»: «ninguno»): confirmar que la "
                             "fuente no tiene fecha y que el analista lo decidió en el levantamiento (17 §4.2).")
            else:
                segs = [{"columnas": [modelo.columna(c) for c in f["campos"]], "titulo": f["titulo"],
                         "valor_mas_largo": f["valor_mas_largo"]} for f in FILTROS_FECHA_SEPARADOS]
        except ErrorEspecificacion as e:
            raise ErrorEspecificacion(f"{e} Todo tablero lleva la tabla Calendario estándar (regla 20) para el filtro de fecha.")
        for s in p.get("segmentaciones", []):
            segs.append({**s, "columnas": [modelo.columna(s["campo"])]})
        anchos, origenes = zip(*[ancho_segmentacion(s, guia) for s in segs]) if segs else ((), ())
        posiciones = acomodar_filtros(list(anchos))
        filas_filtros = len({y for _, y, _ in posiciones}) or 1
        for i, (s, (x, y, ancho), origen) in enumerate(zip(segs, posiciones, origenes)):
            piezas.append(segmentacion(pid, i, x, y, ancho, s["columnas"], s["titulo"], s.get("abrir_hasta", 0)))
            notas.append(f"{p['nombre']} · filtro «{s['titulo']}»: ancho {ancho} ({origen})")
        if filas_filtros > 1:
            notas.append(f"AVISO {p['nombre']} · los filtros no caben en una fila: quedan en {filas_filtros} filas y el "
                         "encabezado crece (caso atípico). Confirmar con el analista o pasar filtros al panel de filtros "
                         "u otra página (17 §4.1).")
        h_header = alto_header(filas_filtros)
        piezas.insert(0, fondo_header(pid, h_header))

        # Franja de KPI y botones de navegación, debajo del encabezado (17 §3)
        y_franja = h_header + CUERPO["separacion"]
        fondo_franja = y_franja
        botones = p.get("botones", [])
        for i, b in enumerate(botones):
            if b["pagina"] not in ids:
                raise ErrorEspecificacion(f"Botón «{b['texto']}»: la página «{b['pagina']}» no existe en la especificación.")
            yb = h_header + BOTON["despues_header"] + i * BOTON["paso"]
            piezas.append(boton(pid, i, b["texto"], ids[b["pagina"]], b.get("variante", "menu"), yb))
            fondo_franja = max(fondo_franja, yb + BOTON["alto"])
        x1_kpi = KPI["x1_con_botones"] if botones else CUERPO["x1"]
        vp = p.get("vistas_pagina") or []
        if vp and p.get("graficos"):
            raise ErrorEspecificacion(f"Página «{p['nombre']}»: con «vistas_pagina» los gráficos van dentro de cada vista.")
        x0_kpi = BOTON_VISTA_PAGINA["x"] + BOTON_VISTA_PAGINA["ancho"] + CUERPO["x0"] if vp else CUERPO["x0"]
        if vp:  # botones de vista de página a la izquierda: reservan su alto en la franja
            fondo_franja = max(fondo_franja, h_header + BOTON["despues_header"] + len(vp) * BOTON["paso"] - 4)
        for i, (k, (xk, yk, ak)) in enumerate(zip(p.get("kpis", []), posiciones_kpi(len(p.get("kpis", [])), y_franja, x1_kpi, x0_kpi))):
            piezas.append(tarjeta_kpi(pid, i, xk, yk, ak, modelo.medida(k["medida"]), k["titulo"], k.get("color", "neutro"),
                                      k.get("valor", "completo")))
            fondo_franja = max(fondo_franja, yk + KPI["alto"])
        y_cuerpo = fondo_franja + CUERPO["separacion"] if fondo_franja > y_franja else y_franja

        if p.get("nota"):
            piezas.append(nota(pid, str(p["nota"]), y_cuerpo))
            y_cuerpo += NOTA["alto"] + NOTA["despues"]

        if vp:
            piezas_v, lista_m, grupos_v = vistas_pagina(pid, p["nombre"], vp, modelo,
                                                        h_header + BOTON["despues_header"], y_cuerpo)
            piezas += piezas_v
            marcadores += lista_m
            grupos_marcadores += grupos_v
        for i, (g, xg, yg, ag, hg) in enumerate(posiciones_graficos(p.get("graficos", []), y_cuerpo, p["nombre"])):
            if g.get("vistas"):
                piezas_v, lista_m, grupo = vistas(pid, p["nombre"], g, modelo, 9000 + 40 * i, xg, yg, ag, hg)
                piezas += piezas_v
                marcadores += lista_m
                grupos_marcadores.append(grupo)
                continue
            if g.get("tipo") == "lineas" and campo(g.get("categoria", "x[x]")) != campo(EJE_TIEMPO):
                notas.append(f"AVISO {p['nombre']} · «{g.get('titulo')}»: los gráficos de tiempo usan {EJE_TIEMPO} "
                             "(«Ene 26»); confirmar con el analista si es otra cosa.")
            if (g.get("tipo") in ("lineas", "columnas") and campo(g.get("categoria", "x[x]"))[0] == TABLA_CALENDARIO
                    and ag < 12 * EJE["ancho_mes"] + 60):
                notas.append(f"AVISO {p['nombre']} · «{g.get('titulo')}»: con {ag:.0f} de ancho caben unos "
                             f"{int((ag - 60) // EJE['ancho_mes'])} meses con su nombre completo; con más aparece una "
                             "barra de desplazamiento. Si el periodo tiene más meses, darle más ancho (17 §6).")
            piezas.append(grafico(pid, g, modelo, 8000 + i, xg, yg, ag, hg))

        for v in piezas:
            escribir_json(carpeta_p / "visuals" / v["name"] / "visual.json", v)

    if marcadores:  # vistas con marcadores (17 §3.2): un grupo por lugar del cuerpo
        for m in marcadores:
            escribir_json(definicion / "bookmarks" / f"{m['name']}.bookmark.json", m)
        escribir_json(definicion / "bookmarks" / "bookmarks.json", {"$schema": ESQ["bookmarks"],
                                                                     "items": grupos_marcadores})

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
