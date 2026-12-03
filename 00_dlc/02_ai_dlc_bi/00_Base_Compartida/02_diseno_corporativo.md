# 02. DISEÑO CORPORATIVO

> Las secciones conservan su numeración 4.x (4.1 Header, 4.2 Segmentaciones… 4.17), que es la que citan las demás reglas (por ejemplo «diseño 4.2»).

Versión del estándar: V10.2 (decisiones del 2026-11-09 y del 2026-11-20).
Las medidas de posición y tamaño están en px del lienzo; los tamaños de letra se aplican en **pt con el mismo número**
(4.16). Posiciones exactas de cada elemento: `17_diccionario_formatos.md`. Elección de KPIs y gráficos:
`18_kpis_y_graficos.md`.

**Aplicación por proceso:** en **Creación** el estándar se aplica completo. En **Modificación** se conserva el diseño
existente y el estándar se aplica a lo que el cambio crea o rediseña con aprobación. En **Depuración** no se rediseña:
el estándar solo sirve para detectar inconsistencias que afecten la integridad o la lectura (ver
`03_Depuracion/01_Reglas_del_Proceso/controles_reforzados_depuracion.md`).

## 4.0 Lienzo y mesa de trabajo

- Página: 1280 × 720, ajuste `FitToPage`.
- Fondo de página: `#F6F6F5` (token `neutral-bg`).
- Fondo de secciones/contenedores: `#FFFFFF` (token `neutral-surface`).
- Orden vertical obligatorio:
  Header (con segmentaciones) → fila de KPI / datos relevantes → visualizaciones principales → detalle.
- Composición de referencia del mockup (referencia, no límite: la organización es flexible, sin cantidades máximas,
  `17_diccionario_formatos.md` sección 3):
  - fila de KPI: tarjetas del mismo tamaño;
  - visualizaciones principales: 3 contenedores iguales;
  - detalle: 2 contenedores (tabla/matriz u otro detalle).
- La grilla de Power BI del mockup reparte el alto en tres zonas: header, cuerpo y detalle.
  Se conserva la proporción entre páginas equivalentes.
- No ubicar visuales arbitrariamente: las posiciones las calcula el programa con las reglas de
  `17_diccionario_formatos.md` (secciones 2 y 3): KPI al centro, botones de navegación a la derecha, filas de gráficos
  según el volumen de datos y la página siempre de 1280 × 720.

## 4.1 Header

### Contenedor
- Tipo: rectángulo.
- Color: `#323131`.
- Alto: **156** (medido en los censos: 156–157; reemplaza el 155 anterior). Ancho: 1280 (todo el lienzo).
- La altura definida debe conservarse. Posición exacta de título, separador, última actualización, logo y
  segmentaciones: `17_diccionario_formatos.md`, sección 2. El separador va donde termina el título y la última
  actualización siempre pegada al separador, a la misma distancia.
- El header contiene: título, separador, última actualización, logo y la fila de segmentaciones (4.2).

### Título
- Fuente: Segoe UI, negrilla, 24 px, `#FFFFFF`.
- Alto: 60. Ancho: según los caracteres del título (`17_diccionario_formatos.md`, 2.1).
- Debe identificar claramente BI, módulo o sección.

### Separador
- Forma: rectángulo blanco (`#FFFFFF`) de 2 × 55, sin borde ni fondo (`17_diccionario_formatos.md`, 2). La «línea»
  vertical girada de Power BI se descartó: se veía gruesa y con un bloque gris (ensayo 2026-12-01).
- Ubicación: limitado a donde termina el título (5 px después), entre el título y el bloque de última actualización.

### Última actualización (estilo A)
- Etiqueta "Última actualización:": Segoe UI regular, 10 px, `#FFFFFF`, a la izquierda.
- Línea blanca delgada (226 × 1) debajo de la etiqueta.
- Valor (fecha y hora): Segoe UI negrilla, 12 px, `#FFFFFF`, centrado; formato `dd/MM/yyyy hh:mm:ss AM/PM`
  (se ve «01/12/2026 05:03:14 p. m.»).
- Bloque: alto 68, ancho 226, en y 7, siempre 15 px después del separador.
- El valor es la medida `Última Actualización` de la tabla auxiliar `Fecha De Actualización`
  (`DateTimeZone.SwitchZone(DateTimeZone.LocalNow(), -5, 0)`; patrón completo en `17_diccionario_formatos.md`, 2.3).

### Logo
- Se usa **únicamente el logo Nebula**, como en el mockup corporativo.
- Fuente oficial: `MCP_POWERBI\00_dlc\02_ai_dlc_bi\00_fuentes\Logo_Nebula.png`
- Ubicación: parte superior derecha del header, 121 × 29 en x 1144, y 23, escala «Ajustar» (`17_diccionario_formatos.md` 2.2).
- Archivo de alta resolución (320 × 71); el de 160 × 36 se veía borroso y quedó como respaldo sin uso.
- No agregar logos de marca (CasaToro, Motorysa u otros) en un BI nuevo (decisión del equipo, 2026-11-20: solo Nebula).
- No sustituirlo ni moverlo de lado. Si la fuente no está disponible, informar y solicitar la fuente o autorización.

## 4.2 Segmentaciones (estilo oscuro — vigente)

Estilo decidido: segmentación tipo **desplegable oscuro**, dentro del header.

| Propiedad | Valor |
|---|---|
| Tipo | Desplegable (dropdown) |
| Alto | 69 |
| Ancho | Según los caracteres del dato, entre 110 y 220 (regla en `17_diccionario_formatos.md`, 4.1; la IA lo calcula) |
| Fondo del contenedor | `#474747` |
| Borde | `#323131` |
| Esquinas | Radio **6** (decisión 4.17-6, igual que las 52 segmentaciones censadas) |
| Encabezado (nombre del campo) | Segoe UI negrilla, 10 px, `#FFFFFF` |
| Texto del selector y de los valores | Segoe UI regular, 12 px, `#FFFFFF` |
| Fondo de la lista de valores | `#474747` |

Sustituye la versión anterior de selector blanco (fondo `#FFFFFF`, texto `#323131`, borde `#CDCDD1`).
Esa variante no debe usarse en versiones oficiales.

### Jerarquía de orden

1. Año
2. Mes
3. Campaña
4. Categoría
5. Centro
6. Tipificación
7. Fuente
8. Gestión Leads

Reglas:
- solo ordenar los filtros presentes;
- los faltantes se omiten;
- no crear un filtro faltante solo por cumplir la jerarquía;
- los adicionales van después de los estándar;
- el título debe corresponder al campo real;
- no repetir el mismo campo en dos segmentaciones de la misma página.

Nota: esta jerarquía proviene del dominio Leads. En otros dominios se usa el orden genérico (4.17-5):
**tiempo** (año, trimestre, mes) → **organización** (empresa, centro, región, asesor) → **negocio** (marca, línea,
categoría, campaña) → **específicos** del tablero.

**Filtro de fecha (siempre, decisión 2026-12-01):** primero en la fila, en jerarquía Año → Mes → Día, abierto hasta
el mes; si el analista lo pide en el levantamiento, Año, Mes y Día como tres filtros aparte (`17_diccionario_formatos.md`
4.2). Por eso «Año» y «Mes» de la jerarquía de arriba y el «tiempo» del orden genérico **ya están cubiertos**: no se
proponen como filtros sueltos; otro corte de tiempo (trimestre) va solo si el analista lo pide.

Qué filtros lleva un tablero lo decide el analista. La IA propone filtros que **existan en la fuente** y sean útiles
para las preguntas del tablero, apoyándose en los filtros más usados de los censos
(`01_Creacion/guia/guia-filtros-y-formatos.md`, sección 3).

## 4.3 Botones

Regla común a todas las variantes: texto Segoe UI negrilla 12 px; **radio 6 px**; azul de acción `#1A73E8`.
El radio de 4 px queda descartado y no debe aparecer en ninguna versión oficial.

| Variante | Fondo | Borde | Texto / ícono | Uso |
|---|---|---|---|---|
| Primario | `#FFFFFF` | `#1A73E8` | `#1A73E8` | Acción principal dentro del cuerpo (ej.: "Por convertir") |
| Menú | `#1A73E8` | — | `#FFFFFF` | Navegación entre páginas o secciones |
| Texto (enlace) | Sin relleno | — | `#1A73E8` | Acción secundaria de bajo peso visual |

Botón de solo ícono: misma variante y colores que su versión con texto (ej.: primario = ícono `#1A73E8` sobre `#FFFFFF` con borde `#1A73E8`; menú = ícono `#FFFFFF` sobre `#1A73E8`).

Nota de control: la anotación del mockup que indica texto `#FFFFFF` en el botón primario es un error del mockup;
el dibujo y los tableros de referencia muestran texto azul sobre blanco.

## 4.4 Gráficos

| Propiedad | Valor |
|---|---|
| Fondo | `#FFFFFF` |
| Esquinas | 0 px |
| Título | Segoe UI negrilla, 14 px, `#323131` |
| Espacio entre título y área del gráfico | 10 px |
| Ejes, categorías y leyendas | Segoe UI regular, 10 px, `#323131` |
| Etiquetas de datos | Segoe UI regular, 10 px, texto `#323131`, fondo `#F5F5FA` |

El tipo se selecciona según la pregunta que responde (tabla completa y reglas en `18_kpis_y_graficos.md`):
- evolución temporal → líneas;
- ranking o comparación → barras horizontales ordenadas;
- proporción, participación, cuartiles o rangos → pie/donut con categoría y porcentaje (máximo 6 porciones);
- KPI → tarjeta;
- detalle → tabla;
- cruce → matriz.

## 4.5 Cards (tarjeta con imagen)

- Fondo `#FFFFFF`; radio 6 px.
- Composición: imagen o ilustración arriba (con esquinas redondeadas) y botón de acción abajo (variante menú, 4.3).

## 4.6 Datos relevantes / KPI

| Propiedad | Valor |
|---|---|
| Fondo | `#FFFFFF` |
| Radio | 6 px |
| Nombre del dato | Segoe UI regular, 10 px, `#323131` |
| Valor | Segoe UI negrilla, 16 px, `#323131` por defecto |
| Ícono / ilustración | Por defecto sin ícono (4.17-7); si el analista lo pide, a la izquierda y con el tamaño que indique |

El color del valor puede cambiar según lo que comunique:
- neutro → `#323131`;
- informativo → `#1A73E8`;
- positivo / negativo → tokens de feedback (4.9) en tono 700 (`#4B8435` / `#B53737`), que cumplen el contraste de 4.12.

## 4.7 Tipografía general

Familia única: Segoe UI (en el tema: `'Segoe UI', wf_segoe-ui_normal, helvetica, arial, sans-serif`).

| Nivel | Tamaño | Uso |
|---|---|---|
| H1 | 28–32 px | Título principal del tablero o página |
| H2 | 20–24 px | Secciones importantes (el título del header usa 24 px) |
| H3 | 16–18 px | Encabezados de gráficos o tarjetas cuando no aplica la regla de 4.4 |
| KPI | 14–16 px | Valores clave (el estándar de 4.6 usa 16 px) |
| Etiquetas | 12–14 px | Descripciones, leyendas, etiquetas |
| Auxiliar | 10–12 px | Notas, fuentes de datos, información de soporte |

Cuando un componente tiene una especificación propia (4.1–4.6), esa especificación prevalece sobre la tabla general.

## 4.8 Paleta de datos (dataColors del tema)

Orden obligatorio, igual al tema `Tema_1_BI_Nebula` usado en producción:

| Posición | Token | Hex | Familia |
|---:|---|---|---|
| 1 | `blue-500` | `#1A73E8` | Principal |
| 2 | `violet-500` | `#8943A7` | Secundario |
| 3 | `red-500` | `#AE0A33` | Secundario |
| 4 | `teal-500` | `#028AB0` | Secundario |
| 5 | `orange-500` | `#E06806` | Secundario |
| 6 | `blue-500` | `#1A73E8` | Repite posición 1 (ver 4.17) |
| 7 | `violet-500` | `#8943A7` | Repite posición 2 (ver 4.17) |
| 8 | `red-500` | `#AE0A33` | Repite posición 3 (ver 4.17) |

Nota de nombres: el mockup llama "blue" tanto a `#1A73E8` como a `#028AB0`.
En este estándar la segunda familia se llama **teal** para evitar confusiones.

### Escalas 50–900 (tonos y variaciones)

Usar tonos de una misma familia para niveles o series de un mismo concepto, en lugar de mezclar familias.

| Tono | blue | violet | red | teal | orange |
|---|---|---|---|---|---|
| 50 | `#E8F1FD` | `#F3ECF6` | `#F7E7EB` | `#E6F3F7` | `#FCF0E6` |
| 100 | `#B8D4F8` | `#DAC5E4` | `#E6B3C0` | `#B1DBE7` | `#F5D0B2` |
| 200 | `#96BFF4` | `#C9A9D7` | `#DA8EA1` | `#8BC9DB` | `#F1BA8C` |
| 300 | `#66A1F0` | `#B081C4` | `#C95B76` | `#55B1CA` | `#EA9A58` |
| 400 | `#488FED` | `#A169B9` | `#BE3B5C` | `#35A1C0` | `#E68638` |
| 500 | `#1A73E8` | `#8943A7` | `#AE0A33` | `#028AB0` | `#E06806` |
| 600 | `#1869D3` | `#7D3D98` | `#9E092E` | `#027EA0` | `#CC5F05` |
| 700 | `#1252A5` | `#613077` | `#7C0724` | `#01627D` | `#9F4A04` |
| 800 | `#0E3F80` | `#4B255C` | `#60061C` | `#014C61` | `#7B3903` |
| 900 | `#0B3061` | `#3A1C46` | `#490415` | `#013A4A` | `#5E2C03` |

## 4.9 Colores de feedback (estado)

Reservados para estados, alertas y KPI críticos; no usarlos como colores de serie.

| Tono | success (green) | error (red-feedback) |
|---|---|---|
| 50 | `#F0F8ED` | `#FFEDED` |
| 100 | `#D1EAC7` | `#FFC8C8` |
| 200 | `#BADFAC` | `#FFAEAE` |
| 300 | `#9BD186` | `#FF8888` |
| 400 | `#88C86F` | `#FF7171` |
| 500 | `#6ABA4B` | `#FF4E4E` |
| 600 | `#60A944` | `#E84747` |
| 700 | `#4B8435` | `#B53737` |
| 800 | `#3A6629` | `#8C2B2B` |
| 900 | `#2D4E20` | `#6B2121` |

Nota de nombres: el mockup llama "orange" a la familia de error; en este estándar se llama **red-feedback**
para no confundirla con `orange` (4.8).

Daltonismo: no depender solo de rojo/verde para diferenciar estados; acompañar con ícono, signo (+/−) o texto.

## 4.10 Neutrales y colores secundarios

| Token | Hex | Uso | Nivel en el tema (Advanced) |
|---|---|---|---|
| `neutral-text` | `#323131` | Texto principal, títulos de gráficos, header | Primer nivel |
| `neutral-text-3` | `#898C93` | Texto de tercer nivel, anotaciones | Tercer nivel |
| `neutral-line` | `#CDCDD1` | Líneas de división, bordes suaves, cuadrícula | Cuarto nivel |
| `neutral-dark-bg` | `#474747` | Fondo de segmentaciones | — |
| `neutral-bg` | `#F6F6F5` | Fondo de página | Fondo secundario |
| `neutral-surface` | `#FFFFFF` | Fondo de visuales, tarjetas y secciones | Fondo |
| `table-header` | `#B8D4F8` | Encabezado de tablas (= `blue-100`) | — |
| `label-bg` | `#F5F5FA` | Fondo de etiquetas de datos | — |

## 4.11 Principios de uso del color

Basados en la guía de Microsoft (Fluent) adoptada por la compañía. Los hex de ejemplo de esa guía
(`#0078D4`, `#107C10`, `#F7630C`, `#16C60C`, `#D83B01`, `#FFB900`, `#F3F3F3`, `#333333`) **no** son colores corporativos y no se usan.

- Entre 5 y 8 colores activos por tablero, organizados en:
  - primario (1–2): `blue-500` y una variación de su escala;
  - secundarios (2–3): `violet`, `red`, `teal`, `orange`;
  - estado (feedback): `success` y `error` (ver 4.17 sobre advertencia);
  - neutros (1–2): 4.10.
- Mismo concepto → mismo color en todo el tablero.
- Los colores de estado se reservan para métricas críticas, alertas y mensajes clave.
- Para series de un mismo concepto, usar tonos de una misma familia (claro → oscuro).
- Evitar el exceso de colores saturados.

## 4.12 Contraste y accesibilidad

- Texto normal: contraste mínimo 4.5:1 con su fondo.
- Texto grande (≥ 24 px regular o ≥ 18.66 px negrilla): mínimo 3:1.
- El valor de un KPI (16 px negrilla) **no** es texto grande: requiere 4.5:1.

Contraste sobre `#FFFFFF` de los colores 500, tomado del mockup:

| Token | Contraste | Texto normal | Solo gráficos / texto grande |
|---|---:|---|---|
| `blue-500` | 4.51 | Cumple | Cumple |
| `violet-500` | 6.13 | Cumple | Cumple |
| `red-500` | 7.26 | Cumple | Cumple |
| `teal-500` | 3.99 | No cumple | Cumple |
| `orange-500` | 3.41 | No cumple | Cumple |
| `success-500` | 2.40 | No cumple | No cumple |
| `red-feedback-500` | 3.25 | No cumple | Cumple |

Tonos que sí cumplen como texto sobre blanco: `teal-600` (4.67), `orange-700` (6.08),
`success-700` (4.52), `red-feedback-700` (5.89).
Los valores de KPI con color de estado usan el tono **700** (decisión 4.17-4). La IA advierte el incumplimiento de
contraste cuando un texto use un color marcado "No cumple".

## 4.13 Leyendas, tablas y navegación

### Leyendas
- posición consistente; colores de paleta; orden de series consistente; nombres claros.

### Tablas
- Encabezado: fondo `#B8D4F8`, texto `#323131`, negrilla.
- Cuerpo: fondo `#FFFFFF`, líneas `#CDCDD1`, alineación consistente (números a la derecha).
- Totales: negrilla y separación clara.

### Navegación
- Botones variante menú (4.3); mismo estilo, tamaño y posición en páginas equivalentes; orden lógico.

## 4.14 Consistencia entre páginas

Los elementos repetidos conservan posición relativa, tamaño, estilo, color, nombre y función:
header, título, última actualización, logo, segmentaciones, KPI, botones, leyendas, tablas y elementos recurrentes.

## 4.15 Theme JSON

- Tema corporativo: `Tema_1_BI_Nebula`. En un BI nuevo **se escribe desde cero** con los valores de este estándar
  (lo hace el programa de la regla 20); no se copia el archivo de los BI existentes (decisión 2026-12-01).
- Valores mínimos que debe contener el tema:
  - `dataColors` en el orden de 4.8;
  - `foreground` `#323131`, `foregroundNeutralTertiary` `#898C93`, `background` `#FFFFFF`,
    `backgroundLight` `#F6F6F5`, `tableAccent` `#B8D4F8`;
  - `good` `#4B8435`, `bad` `#B53737` (tono 700, decisión 4.17-4). El `Tema_1_BI_Nebula` de los tableros actuales
    trae `#6ABA4B` / `#FF4E4E`: esos valores no pasan a los BI nuevos;
  - familia tipográfica Segoe UI;
  - fondo de página `#F6F6F5`; fondo de visuales `#FFFFFF`.
- Las capturas de "Customize theme" del material de referencia son de un tutorial externo: sus valores
  (radio 5 px, verde del panel de filtros, etc.) **no** son estándar corporativo.
- El tema no reemplaza las reglas de layout, jerarquía, dependencias ni validaciones.

## 4.16 Unidades px y pt

El mockup usa px; Power BI formatea texto en pt (1 pt = 1.333 px a 96 ppp).
Equivalencias de referencia: 10 px ≈ 7.5 pt, 12 px = 9 pt, 14 px ≈ 10.5 pt, 16 px = 12 pt, 24 px = 18 pt.
Regla de aplicación (4.17-1, decidida por evidencia): **el número del diseño se aplica tal cual en pt**
(título 24 pt, fecha 12 pt, etiqueta 10 pt), como ya lo hacen los tableros censados. Las posiciones y tamaños de
los contenedores sí son px del lienzo.

## 4.17 Decisiones pendientes

| # | Tema | Opciones | Estado |
|---:|---|---|---|
| 1 | Unidades | Aplicar el número tal cual en pt / convertir px → pt | **Decidida (2026-11-20):** tal cual en pt, como los tableros censados |
| 2 | dataColors 6–8 repiten 1–3 | Mantener / sustituir por tonos 300 o 700 de las familias | Pendiente |
| 3 | Color de advertencia (estado intermedio) | `orange-500` / otra familia / no usar | Pendiente |
| 4 | Tono para valores KPI de feedback | 500 (no cumple contraste) / 700 (cumple) | **Decidida (2026-11-20, equipo):** 700, como pide el diseño |
| 5 | Jerarquía de filtros fuera de Leads | Genérica (tiempo → organización → negocio → específicos) / una por dominio | **Decidida (2026-11-20):** genérica; el analista decide qué filtros van (4.2) |
| 6 | Radio de esquinas de segmentaciones | Valor exacto | **Decidida (2026-11-20):** 6, igual que todas las segmentaciones censadas |
| 7 | Tamaño del ícono en Datos relevantes | Valor exacto | **Por defecto sin ícono**; si el analista pide ícono, se pregunta el tamaño |

Mientras una decisión esté pendiente (2 y 3), la IA no la resuelve por su cuenta: la pregunta en el levantamiento
o registra el supuesto aplicado.

## Ruta oficial actual del logo

`MCP_POWERBI\00_dlc\02_ai_dlc_bi\00_fuentes\Logo_Nebula.png`

Esta ruta reemplaza cualquier ruta anterior registrada en versiones previas del AI-DLC.
