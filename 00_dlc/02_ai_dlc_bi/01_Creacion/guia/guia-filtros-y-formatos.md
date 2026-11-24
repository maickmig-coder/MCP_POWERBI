# Guía de filtros y formatos — Creación de tableros

> guia_id: 20261120T162439-guia-creacion · generada 2026-11-20T16:24:39-05:00 · script v1.0.0
> Huella de los censos: 14b0286e5edc368f
> Censos usados: GC - Flotillas (20261113T213106-gc-flotillas, versión 00_original), GC - Leads MG (20261120T143932-gc-leads-mg, versión 00_original)

**No se edita a mano.** La genera `guia_creacion.py generar` al iniciar cada creación (disparador «actualiza guía de creación»). Mide los tableros censados: es **referencia**, no regla. Las reglas están en `00_Base_Compartida/17_diccionario_formatos.md` (formatos) y en el levantamiento (filtros que decide el analista).

**Avisos**

- GC - Flotillas: censo en estado «Completado pendiente de validación»; sus medidas sirven de referencia, pero el dueño aún no lo validó.
- GC - Leads MG: censo en estado «Completado pendiente de validación»; sus medidas sirven de referencia, pero el dueño aún no lo validó.

## 1. Encabezado medido

Una fila por tablero (página visible principal). Medidas en píxeles del lienzo; tamaño de letra en pt.

| Tablero | Página | Banner (ancho×alto) | Título | Separador | Última actualización | Campo de la fecha | Logos (cantidad · primero) |
|---|---|---|---|---|---|---|---|
| GC - Flotillas | Dashboard_Empresas | 1280×157 | x 14 · 162×54 · 24.0 pt | x 177 y 22 · 15×42 | x 199 y 17 · 207×51 | Fecha De Actualización[Fecha De Actualización] | 2 · x 1028 y 27 · 121×29 |
| GC - Leads MG | General | 1280×156 | x 10 · 502×60 · 24.0 pt | x 130 y 14 · 22×55 | x 153 y 7 · 226×68 | Parametros[Parametro] | 1 · x 1144 y 26 · 120×22 |

Alto promedio del encabezado: **156** (mín. 156, máx. 157).

## 2. Segmentaciones en el encabezado

- Segmentaciones medidas: **52** en 2 tablero(s).
- Alto promedio: **68** (mín. 65, máx. 70).
- Ancho promedio: **155** (mín. 109, máx. 218).
- Radio de esquinas encontrado: **6**.
- Tamaño de texto (título / valores, pt): 10 / 10, 11 / 11.

### 2.1 Ancho de referencia por filtro

Promedio del ancho usado en los tableros para filtros con el mismo título visible. Creación lo usa como ancho inicial cuando aún no conoce el valor más largo del dato (regla de `17_diccionario_formatos.md`, 4).

| Título visible | Usos | Ancho promedio | Mín. | Máx. | Alto | Campos (Tabla[columna]) |
|---|---|---|---|---|---|---|
| Año | 7 | 117 | 109 | 127 | 68 | Calendario[Año], Entregas Totales[año] |
| Centro | 7 | 181 | 162 | 194 | 68 | Entregas Totales[Centro], Entregas Totales[Región], General[centro2] |
| Fuente | 5 | 148 | 148 | 148 | 70 | General[Fuente], General[Gestión] |
| Campaña | 4 | 165 | 165 | 165 | 70 | General[campaing_name] |
| Categoria | 4 | 135 | 135 | 135 | 70 | General[category_name] |
| Mes | 4 | 130 | 130 | 130 | 70 | Calendario[NombreMes] |
| (sin título) | 4 | 169 | 169 | 169 | 70 | General[tipificacion] |
| Trimestre | 4 | 164 | 162 | 170 | 66 | Entregas Totales[Q] |
| Gama | 3 | 170 | 170 | 170 | 65 | Entregas Totales[Gama] |
| Gestión Leads | 3 | 148 | 148 | 148 | 70 | General[Gestión] |
| Marca | 3 | 197 | 157 | 218 | 65 | Entregas Totales[Marca] |
| Tecnología | 2 | 162 | 162 | 163 | 66 | Entregas Totales[combustible] |
| Combustible | 1 | 163 | 163 | 163 | 66 | Entregas Totales[combustible] |
| Convenio | 1 | 162 | 162 | 162 | 67 | Entregas Totales[procedenciadetalle] |

## 3. Filtros más usados en los tableros

Sirve para **proponer** filtros al analista (el analista decide). Un filtro cuenta una vez por tablero.

| Filtro (título visible) | Tableros | Cuáles |
|---|---|---|
| Año | 2 | GC - Flotillas, GC - Leads MG |
| Centro | 2 | GC - Flotillas, GC - Leads MG |
| Campaña | 1 | GC - Leads MG |
| Categoria | 1 | GC - Leads MG |
| Combustible | 1 | GC - Flotillas |
| Convenio | 1 | GC - Flotillas |
| Fuente | 1 | GC - Leads MG |
| Gama | 1 | GC - Flotillas |
| General[tipificacion] | 1 | GC - Leads MG |
| Gestión Leads | 1 | GC - Leads MG |
| Marca | 1 | GC - Flotillas |
| Mes | 1 | GC - Leads MG |
| Tecnología | 1 | GC - Flotillas |
| Trimestre | 1 | GC - Flotillas |

**Mismo campo con títulos distintos** (no copiar en un tablero nuevo: el título debe corresponder al campo):

| Tablero | Campo | Títulos usados |
|---|---|---|
| GC - Flotillas | Entregas Totales[combustible] | Combustible, Tecnología |
| GC - Leads MG | General[Gestión] | Fuente, Gestión Leads |

## 4. Tipos de gráfico usados (páginas visibles y ocultas, visuales no ocultos)

| Gráfico | Tipo técnico | Cantidad | Tableros |
|---|---|---|---|
| Tarjeta | card | 23 | GC - Flotillas, GC - Leads MG |
| Tabla | tableEx | 4 | GC - Flotillas, GC - Leads MG |
| Circular (pie) | pieChart | 4 | GC - Flotillas, GC - Leads MG |
| Combinado línea y columnas | lineClusteredColumnComboChart | 3 | GC - Flotillas |
| Matriz | pivotTable | 3 | GC - Leads MG |
| Barras horizontales | clusteredBarChart | 3 | GC - Leads MG |
| Líneas | lineChart | 3 | GC - Leads MG |

La elección del gráfico para un tablero nuevo sigue `00_Base_Compartida/18_kpis_y_graficos.md`; esta tabla solo muestra qué se ha usado.
