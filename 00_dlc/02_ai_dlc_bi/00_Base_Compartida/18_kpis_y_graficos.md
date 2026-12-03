# 18. PREGUNTAS, KPIs Y ELECCIÓN DE GRÁFICOS

Versión: 1.2 (2026-12-02). Aplica en Creación y en Modificación cuando se agregan KPIs o gráficos.

Orden obligatorio: **primero qué quiere saber el cliente**, después los KPIs, después los gráficos. Ningún gráfico
se elige porque «se ve bien»: se elige por la pregunta que responde.

---

## 1. Qué quiere saber el cliente

Primero preguntar «¿Ya tienes un modelo, boceto o imagen de cómo te imaginas el tablero?» Si lo trae, la IA arma la propuesta a partir de él, ajustada al diseño corporativo, y liga cada pieza a una pregunta. Si no, el analista da las preguntas y la IA propone.

Antes de hablar de KPIs, preguntar y registrar en el levantamiento:

1. ¿Qué decisión va a tomar con este tablero? (ej.: «a qué centro reforzar con asesores»)
2. ¿Qué preguntas debe responder? Escribir cada una como pregunta (ej.: «¿cuántas cotizaciones se convierten en
   venta por mes?»).
3. ¿Quién lo va a mirar y cada cuánto? (gerencia mensual, operación diaria…)
4. ¿Contra qué se compara? (mes anterior, meta, otro centro, total)

Cada pregunta recibe un número (P1, P2…). Todo KPI y todo gráfico debe responder al menos una pregunta.

## 2. KPIs

Preguntar literalmente: **«¿Ya tienes definidos los KPIs o quieres que te proponga opciones a partir de los datos?»**

### 2.1 Si el analista los da

Registrar cada uno (nombre, fórmula, campos, granularidad, periodo, criterio de validación) y **verificar que se
puede calcular** con las columnas de la fuente. Si falta una columna, decirlo; no inventar el dato.

### 2.2 Si pide propuestas: analizar la base

La IA revisa la estructura de la fuente (ficha del diccionario, catálogo de Athena o encabezados del Excel) y el
**perfil de los datos** reales (regla 19 §5), y propone solo lo que **esas columnas permiten medir**:

| Si la fuente tiene… | KPI posible | Ejemplo |
|---|---|---|
| Un identificador (id, número de documento) | Conteo de registros únicos | Total de cotizaciones = conteo de `id_cotizacion` distintos |
| Una columna de estado o etapa | Conteo por estado y tasa (estado ÷ total) | % convertidas = convertidas ÷ total |
| Montos o cantidades | Suma, promedio, máximo | Valor total cotizado; ticket promedio |
| Dos fechas del mismo registro | Tiempo entre fechas (promedio, mediana) | Días promedio de cotización a venta |
| Una fecha | Variación contra el periodo anterior | Cotizaciones del mes vs. mes anterior (%) |
| Una categoría (centro, asesor, línea) | Participación (% del total) y ranking | % de cotizaciones por línea |
| Una meta (columna o valor dado por el analista) | Cumplimiento (real ÷ meta) | % de cumplimiento del mes |
| Una clasificación por rangos (fría/tibia/caliente, cuartiles) | Conteo y % por rango | Cotizaciones calientes = 3.231 (14,6 %) |

Para cada propuesta presentar: pregunta que responde (P#), nombre, qué mide, fórmula en palabras, columnas que usa,
granularidad, filtros o periodo y limitaciones (nulos, duplicados, significado dudoso). Todas quedan
**Pendiente** hasta que el analista las apruebe. Si el significado de una columna no está claro, se pregunta; no se
supone.

## 3. Gráficos: uno por tipo de pregunta

Preguntar: **«¿Ya sabes qué gráficos quieres o te propongo según las preguntas?»** Aunque el analista los defina,
la IA revisa que cada uno sea el adecuado para su pregunta y, si no lo es, lo advierte con la alternativa.

| Tipo de pregunta | Gráfico | Cómo se muestra |
|---|---|---|
| ¿Cuánto es? (un valor) | **Tarjeta** (fila de KPI) | Valor grande; color por significado (diseño 4.6) |
| ¿Cómo va contra la meta? | **Tarjeta con objetivo** o medidor | Real, meta y % de cumplimiento |
| ¿Cómo evoluciona en el tiempo? | **Líneas** | Eje `Calendario[Mes Año]` («Ene 26»), en orden cronológico (no alfabético) y nunca la fecha suelta (`20_construccion_de_piezas.md` §3); etiquetas de valor si hay 12 puntos o menos |
| ¿Qué parte del total es cada uno? (participación, distribución, **cuartiles**, rangos, segmentos) | **Circular (pie)** o **anillo (donut)** | Etiquetas con **categoría y porcentaje**; máximo 6 porciones (el resto se agrupa en «Otros»); de mayor a menor |
| ¿Quién está primero? (ranking, comparar muchas categorías) | **Barras horizontales** | Ordenadas de mayor a menor, etiquetas de valor, top 10 con desplazamiento si hay más |
| ¿Cómo se comparan pocas categorías en el tiempo? | **Columnas agrupadas** | Máximo 4 series |
| ¿Cómo cambia la composición en el tiempo? | **Columnas 100 % apiladas** | Etiquetas en % |
| ¿Volumen y tasa juntos? | **Combinado línea y columnas** | Columnas = cantidad; línea = % en eje secundario (solo con aprobación) |
| ¿Por qué etapas pasa y dónde se pierde? | **Embudo** | Etapas en orden del proceso, % respecto a la primera |
| ¿Cómo se distribuyen los valores? (tiempos, montos) | **Columnas por rangos** (histograma) | Rangos de igual tamaño, definidos con el analista |
| ¿Hay relación entre dos medidas? | **Dispersión** | Un punto por categoría |
| ¿Dónde ocurre? | **Mapa** | Solo si hay columnas geográficas válidas |
| ¿Cuál es el detalle? | **Tabla** | Números a la derecha, totales en negrilla |
| ¿Cómo se cruzan dos categorías? | **Matriz** | Filas y columnas con totales |

**Gráficos que el programa arma hoy** (`construir_reporte.py`): tarjeta, líneas, barras, columnas, circular, anillo,
tabla y matriz. La IA propone siempre el **más adecuado y fácil de leer entre esos**. Los demás de la tabla (meta o
medidor, columnas 100 % apiladas, combinado, embudo, histograma, dispersión, mapa), y la tarjeta con imagen, el botón
de solo ícono y la tarjeta de KPI con ícono del diseño, **aún no están disponibles**: se agregan al programa cuando
un tablero lo necesite, probándolos en Power BI. Mientras tanto, si una pregunta los pediría, la IA lo dice y
propone el disponible más cercano.

### 3.1 Reglas que siempre se cumplen

- **KPI por tema:** cada página agrupa los KPI de su tema (ej.: «Resumen clientes» con todos los de clientes). No hay
  cantidad máxima: van al centro, repartidos a lo ancho (17 §3); un tablero rara vez necesita muchos.
- **Orden automático:** si el eje es tiempo (columna del `Calendario`), orden cronológico; si es un ranking, de
  mayor a menor por la medida (17 §6).

- Un circular **no** se usa con más de 6 porciones, con valores negativos ni para mostrar tiempo; en esos casos van
  barras.
- Un circular o anillo siempre muestra **porcentajes**; una barra siempre muestra el **valor**.
- El título del gráfico dice lo que muestra (ej.: «Cotizaciones por línea»). Un título que promete otra cosa es un
  error (el censo lo marca con la regla R65).
- Sin efectos 3D ni ejes dobles sin aprobación; colores según la paleta (diseño 4.8) y el mismo color para el mismo
  concepto en todo el tablero.
- La ubicación sigue `17_diccionario_formatos.md` (sección 3): organización flexible, sin cantidades máximas, según
  el volumen de datos de cada gráfico (3.1). Si no cabe todo sin verse saturado, se reparte en varias páginas, en
  vistas con marcadores o en las dos (3.2).

## 4. Ejemplo de referencia: «Cotizaciones»

| Pregunta | KPI / gráfico | Por qué |
|---|---|---|
| ¿Cuántas cotizaciones hay y de qué temperatura? | Tarjetas: Total, Frías, Tibias, Calientes | Valores únicos; color por significado |
| ¿Cómo evolucionan por mes? | Líneas por mes | Tiempo |
| ¿Qué participación tiene cada línea / gama / fuente? | Circular o anillo con % | Partes de un total, pocas categorías |
| ¿Qué centro y qué asesor cotizan más? | Barras horizontales ordenadas | Ranking con muchas categorías |

## 5. Registro

Cada KPI y gráfico queda en el levantamiento con: pregunta (P#), propuesta o definición del analista, decisión
(Aprobado / Rechazado / Pendiente) y correo de quien decidió. Solo se construye lo aprobado.
