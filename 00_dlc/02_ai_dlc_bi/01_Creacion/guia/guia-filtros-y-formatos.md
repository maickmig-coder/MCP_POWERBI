# Guía de filtros y formatos — Creación de tableros

> guia_id: 20261201T212457-guia-creacion · generada 2026-12-01T21:24:57-05:00 · script v1.0.0
> Huella de los censos: b1204c22046c4c61
> Censos usados: GC - Flotillas (20261113T213106-gc-flotillas, versión 00_original), GC - Leads MG (20261120T143932-gc-leads-mg, versión 00_original), GC - Usados (20261124T184949-gc-usados, versión 00_original)

**No se edita a mano.** La genera `guia_creacion.py generar` al iniciar cada creación (disparador «actualiza guía de creación»). Mide los tableros censados: es **referencia**, no regla. Las reglas están en `00_Base_Compartida/17_diccionario_formatos.md` (formatos) y en el levantamiento (filtros que decide el analista).

**Avisos**

- GC - Flotillas: censo en estado «Completado pendiente de validación»; sus medidas sirven de referencia, pero el dueño aún no lo validó.
- GC - Leads MG: censo en estado «Completado pendiente de validación»; sus medidas sirven de referencia, pero el dueño aún no lo validó.
- GC - Usados: censo en estado «Completado pendiente de validación»; sus medidas sirven de referencia, pero el dueño aún no lo validó.

## 1. Encabezado medido

Una fila por tablero (página visible principal). Medidas en píxeles del lienzo; tamaño de letra en pt.

| Tablero | Página | Banner (ancho×alto) | Título | Separador | Última actualización | Campo de la fecha | Logos (cantidad · primero) |
|---|---|---|---|---|---|---|---|
| GC - Flotillas | Dashboard_Empresas | 1280×157 | x 14 · 162×54 · 24.0 pt | x 177 y 22 · 15×42 | x 199 y 17 · 207×51 | Fecha De Actualización[Fecha De Actualización] | 2 · x 1028 y 27 · 121×29 |
| GC - Leads MG | General | 1280×156 | x 10 · 502×60 · 24.0 pt | x 130 y 14 · 22×55 | x 153 y 7 · 226×68 | Parametros[Parametro] | 1 · x 1144 y 26 · 120×22 |
| GC - Usados | Comparativa  | 1299×157 | x 10 · 499×58 · 24.0 pt | x 500 y 16 · 16×42 | x 517 y 16 · 214×52 | FECHA ACTUALIZACIÓN[Fecha] | 1 · x 1164 y 16 · 88×45 |

Alto promedio del encabezado: **157** (mín. 156, máx. 157).

## 2. Segmentaciones en el encabezado

- Segmentaciones medidas: **121** en 3 tablero(s).
- Alto promedio: **70** (mín. 65, máx. 71).
- Ancho promedio: **145** (mín. 99, máx. 218).
- Radio de esquinas encontrado: **6**.
- Tamaño de texto (título / valores, pt): 10 / 10, 11 / 11.

### 2.1 Ancho de referencia por filtro

Promedio del ancho usado en los tableros para filtros con el mismo título visible. Creación lo usa como ancho inicial cuando aún no conoce el valor más largo del dato (regla de `17_diccionario_formatos.md`, 4).

| Título visible | Usos | Ancho promedio | Mín. | Máx. | Alto | Campos (Tabla[columna]) |
|---|---|---|---|---|---|---|
| Marca | 12 | 124 | 99 | 218 | 69 | Entregas Totales[Marca], LinkTable[Marca] |
| Centro | 11 | 175 | 161 | 194 | 69 | Entregas Totales[Centro], Entregas Totales[Región], General[centro2], LinkTable[Centro] |
| Tecnología | 11 | 141 | 136 | 163 | 69 | Entregas Totales[combustible], LinkTable[Tecnología] |
| Combustible | 10 | 151 | 147 | 163 | 70 | Entregas Totales[combustible], LinkTable[Combustible] |
| Departamento | 9 | 151 | 151 | 151 | 71 | LinkTable[Departamento Final] |
| Fecha | 9 | 146 | 140 | 148 | 71 | Calendario[Año] |
| Línea | 9 | 105 | 105 | 105 | 71 | LinkTable[Gama] |
| Año | 7 | 117 | 109 | 127 | 68 | Calendario[Año], Entregas Totales[año] |
| Fuente | 5 | 148 | 148 | 148 | 70 | General[Fuente], General[Gestión] |
| Campaña | 4 | 165 | 165 | 165 | 70 | General[campaing_name] |
| Categoria | 4 | 135 | 135 | 135 | 70 | General[category_name] |
| Mes | 4 | 130 | 130 | 130 | 70 | Calendario[NombreMes] |
| (sin título) | 4 | 169 | 169 | 169 | 70 | General[tipificacion] |
| Trimestre | 4 | 164 | 162 | 170 | 66 | Entregas Totales[Q] |
| Gama | 3 | 170 | 170 | 170 | 65 | Entregas Totales[Gama] |
| Gestión Leads | 3 | 148 | 148 | 148 | 70 | General[Gestión] |
| Segmento | 3 | 169 | 169 | 169 | 71 | LinkTable[Segmento] |
| Rango | 2 | 213 | 213 | 213 | 70 | entregas_totales[Rango Valor #] |
| Recurrencia | 2 | 144 | 135 | 154 | 70 | Tercero[Recurrencia] |
| Tipo | 2 | 151 | 151 | 151 | 71 | LinkTable[Tipo] |
| Tipo/Genero | 2 | 125 | 125 | 125 | 71 | Tercero[Tipo Tercero] |
| Convenio | 1 | 162 | 162 | 162 | 67 | Entregas Totales[procedenciadetalle] |

## 3. Filtros más usados en los tableros

Sirve para **proponer** filtros al analista (el analista decide). Un filtro cuenta una vez por tablero.

| Filtro (título visible) | Tableros | Cuáles |
|---|---|---|
| Centro | 3 | GC - Flotillas, GC - Leads MG, GC - Usados |
| Año | 2 | GC - Flotillas, GC - Leads MG |
| Combustible | 2 | GC - Flotillas, GC - Usados |
| Marca | 2 | GC - Flotillas, GC - Usados |
| Tecnología | 2 | GC - Flotillas, GC - Usados |
| Campaña | 1 | GC - Leads MG |
| Categoria | 1 | GC - Leads MG |
| Convenio | 1 | GC - Flotillas |
| Departamento | 1 | GC - Usados |
| Fecha | 1 | GC - Usados |
| Fuente | 1 | GC - Leads MG |
| Gama | 1 | GC - Flotillas |
| General[tipificacion] | 1 | GC - Leads MG |
| Gestión Leads | 1 | GC - Leads MG |
| Línea | 1 | GC - Usados |
| Mes | 1 | GC - Leads MG |
| Rango | 1 | GC - Usados |
| Recurrencia | 1 | GC - Usados |
| Segmento | 1 | GC - Usados |
| Tipo | 1 | GC - Usados |
| Tipo/Genero | 1 | GC - Usados |
| Trimestre | 1 | GC - Flotillas |

**Mismo campo con títulos distintos** (no copiar en un tablero nuevo: el título debe corresponder al campo):

| Tablero | Campo | Títulos usados |
|---|---|---|
| GC - Flotillas | Entregas Totales[combustible] | Combustible, Tecnología |
| GC - Leads MG | General[Gestión] | Fuente, Gestión Leads |

## 4. Tipos de gráfico usados (páginas visibles y ocultas, visuales no ocultos)

| Gráfico | Tipo técnico | Cantidad | Tableros |
|---|---|---|---|
| Tarjeta | card | 82 | GC - Flotillas, GC - Leads MG, GC - Usados |
| Combinado línea y columnas | lineClusteredColumnComboChart | 16 | GC - Flotillas, GC - Usados |
| Matriz | pivotTable | 13 | GC - Leads MG, GC - Usados |
| Barras horizontales | clusteredBarChart | 11 | GC - Leads MG, GC - Usados |
| Circular (pie) | pieChart | 10 | GC - Flotillas, GC - Leads MG, GC - Usados |
| Columnas | clusteredColumnChart | 8 | GC - Usados |
| Tabla | tableEx | 4 | GC - Flotillas, GC - Leads MG |
| Líneas | lineChart | 4 | GC - Leads MG, GC - Usados |
| Mapa Azure | azureMap | 4 | GC - Usados |

La elección del gráfico para un tablero nuevo sigue `00_Base_Compartida/18_kpis_y_graficos.md`; esta tabla solo muestra qué se ha usado.
