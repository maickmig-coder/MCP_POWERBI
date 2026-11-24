# 17. DICCIONARIO DE FORMATOS — POSICIONES Y MEDIDAS EXACTAS

Versión: 1.0 (2026-11-20). Complementa `02_diseno_corporativo.md` (colores, letras, estilos): aquí van **dónde va
cada cosa y de qué tamaño**, para que todos los tableros nuevos queden iguales sin que la IA tenga que decidirlo.

Origen de cada medida:
- **Modelo del header** entregado por el equipo (título → separador → última actualización → logos a la derecha).
- **Tablero de referencia «Cotizaciones»**: composición del cuerpo (fila de KPI, botones, 2 filas × 3 gráficos).
- **Censos**: alto del encabezado, segmentaciones y tarjetas, medidos por `guia_creacion.py` en
  `01_Creacion/guia/guia-filtros-y-formatos.md` (se regenera al iniciar cada creación).

Unidades: posiciones y tamaños en píxeles del lienzo de Power BI (1280 × 720); tamaños de letra en **pt**, con el
mismo número del diseño (decisión 4.17-1: así lo usan los tableros censados).

---

## 1. Lienzo

| Elemento | Valor |
|---|---|
| Página | 1280 × 720, ajuste `FitToPage`, fondo `#F6F6F5` |
| Margen lateral del cuerpo | 14 |
| Separación entre contenedores | 9 |

## 2. Encabezado (igual en todas las páginas)

```text
 x:0                                                                                              x:1280
 ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ y:0
 │  Título del tablero        │  Última actualización:                                [logo Nebula]│
 │  (24 pt negrilla)          │  30/10/2026 10:52:39 a. m.                                         │
 │ ┌────────┐┌──────┐┌───────────┐┌──────────┐┌────────┐ …                                         │ y:75
 │ │ Año    ││ Mes  ││ Centro    ││ Marca    ││ Estado │   (segmentaciones oscuras, alto 69)        │
 │ └────────┘└──────┘└───────────┘└──────────┘└────────┘                                           │ y:144
 └──────────────────────────────────────────────────────────────────────────────────────────────────┘ y:156
```

| Elemento | x | y | Ancho | Alto | Formato |
|---|---:|---:|---:|---:|---|
| Fondo (rectángulo) | 0 | 0 | 1280 | **156** | `#323131`, sin borde. Alto medido en los censos (156–157) |
| Título (cuadro de texto) | 10 | 7 | **A** (regla 2.1) | 60 | Segoe UI negrilla 24, `#FFFFFF`, alineado a la izquierda y al centro vertical |
| Separador (línea vertical) | **S = 10 + A + 5** | 14 | 10 | 55 | Línea `#FFFFFF`, remate plano, girada 90° |
| Última actualización (tarjeta) | **S + 15** | 7 | 226 | 68 | Etiqueta «Última actualización:» Segoe UI 10 regular; valor Segoe UI negrilla 12; ambos `#FFFFFF`; fondo transparente; alineado a la izquierda |
| Logo Nebula (imagen) | 1144 | 26 | 120 | 22 | `00_fuentes\Logo_Nebula.png`, sin fondo |
| Fila de segmentaciones | desde 9 | 75 | según regla 4 | 69 | Estilo oscuro (sección 4) |

**El separador se limita a donde termina el título** y la «Última actualización» va **siempre pegada al separador**
(15 px después, y 7), con la misma distancia en todas las páginas y todos los tableros. Patrón del censo de
GC - Leads MG (título → separador en x 130 → fecha en x 153).

### 2.1 Ancho del título (A)

- `A = 17 × caracteres del título + 10`, redondeado hacia arriba a múltiplos de 5 (17 px por carácter a 24 pt negrilla).
  Ejemplo: «Cotizaciones» (12 caracteres) → A = 215 → separador en x 230 → fecha en x 245.
- Si el tablero tiene varias páginas, el título puede ser el nombre de la página (ej.: «Cotizaciones», «Detalle»).
  Cada página calcula su propio A; la fecha queda siempre a la misma distancia de su separador.
- Límite: la tarjeta de la fecha no puede pasar de x 909 (debe terminar antes del logo con 9 px de aire), es decir
  títulos de hasta ~40 caracteres. Si es más largo, la IA **propone al analista un título corto** (el nombre completo
  queda en el nombre del archivo y de la página). No se reduce la letra.

### 2.2 Logo

Se usa **solo el logo Nebula**, en x 1144 (decisión del equipo, 2026-11-20). Los espacios de logo en gris del modelo
del header no se usan: no se agregan logos de marca (CasaToro, Motorysa u otros) en ningún tablero nuevo.

### 2.3 Fecha de la última actualización

Tabla auxiliar del modelo, igual en todos los tableros nuevos (patrón tomado de los censos de GC - Leads MG y
GC - Flotillas):

| Elemento | Valor |
|---|---|
| Tabla | `Fecha De Actualización` (carga habilitada, sin relaciones) |
| Columna | `Fecha De Actualización`, tipo fecha y hora con zona |
| Consulta | `let Origen = DateTimeZone.SwitchZone(DateTimeZone.LocalNow(), -5, 0), Tabla = #table(type table [#"Fecha De Actualización" = datetimezone], {{Origen}}) in Tabla` |
| Tarjeta | Campo `Min(Fecha De Actualización[Fecha De Actualización])`, formato `dd/MM/yyyy hh:mm:ss tt` |

La fecha se calcula al actualizar el tablero (hora de Colombia, UTC−5). No necesita conexión ni credenciales.

## 3. Cuerpo de la página (referencia «Cotizaciones»)

```text
 y:165  [KPI 1] [KPI 2] [KPI 3] [KPI 4] …                           [Botón 1]
                                                                     [Botón 2]
 y:252  [ Gráfico 1        ] [ Gráfico 2        ] [ Gráfico 3        ]
 y:483  [ Gráfico 4        ] [ Gráfico 5        ] [ Gráfico 6        ]
 y:706
```

| Zona | Posición y tamaño | Regla |
|---|---|---|
| Fila de KPI | y 165, alto 80; hasta 6 tarjetas de 215 de ancho | Mismo tamaño; centradas en el espacio x 14–1130; separación pareja |
| Botones de navegación | x 1144, ancho 124, alto 29; y 166 y 199 | Variante menú o primario (diseño 4.3), radio 6 |
| Gráficos, fila 1 | y 252, alto 222 | 3 columnas de 411: x 14, 434, 854 |
| Gráficos, fila 2 | y 483, alto 223 | Mismas columnas |
| Alternativa de detalle | Fila 2 con 2 contenedores de 621 (x 14 y 644) o una tabla de 824 + un gráfico de 419 | Cuando la página necesita tabla o matriz de detalle |

Otra composición solo con decisión aprobada y registrada en el levantamiento.

## 4. Segmentaciones (filtros del header)

| Propiedad | Valor | Origen |
|---|---|---|
| Alto | **69** | Diseño; censos 65–70 (promedio 68) |
| Radio de esquinas | **6** | Las 52 segmentaciones censadas usan 6 (decisión 4.17-6) |
| Fondo / borde | `#474747` / `#323131` | Diseño 4.2 |
| Título (nombre del filtro) | Segoe UI negrilla 10, `#FFFFFF` | Diseño 4.2 |
| Valores | Segoe UI regular 12, `#FFFFFF`, lista sobre `#474747` | Diseño 4.2 |
| Modo | Desplegable, selección múltiple, «Seleccionar todo» visible | Censos |
| Separación entre segmentaciones | 6 | Censos |

### 4.1 Ancho según los caracteres (la IA lo calcula sola)

1. **L** = cantidad de caracteres del texto más largo entre: el título del filtro, «Todas» (5) y el valor más largo del dato.
2. **Ancho = 7 × L + 40**, redondeado al múltiplo de 5 más cercano, con mínimo **110** y máximo **220**.
3. Cómo se conoce el valor más largo:
   - **Con el tablero abierto y actualizado por el analista** (servidor de modelado conectado): medirlo con
     `MAXX(VALUES(Tabla[columna]), LEN(Tabla[columna]))`; si pasa de 30 caracteres se usa 30 (el desplegable corta
     el resto con «…»).
   - **En simulación o sin datos:** usar el «ancho promedio» del mismo filtro en la guía
     (`guia-filtros-y-formatos.md`, 2.1); si no está, usar: año o trimestre 115, mes 130, filtros de pocas
     palabras (estado, categoría, tipo) 135, nombres (centro, asesor, campaña, marca, modelo) 180.
   - Al tener datos, se recalcula con el paso 1.
4. **Que quepan en una fila:** suma de anchos + 6 × (cantidad − 1) ≤ 1262. Si no caben, se reduce primero el más
   ancho (nunca por debajo de 110). Si aun así no caben, o hay más de 8 filtros, se pregunta al analista cuáles van a
   otra página o al panel de filtros.
5. Se alinean a la izquierda desde x 9 y en el orden de la jerarquía (diseño 4.2). No se estiran para llenar la fila.

Ejemplo: Año → L = 5 → 75 → **110**; Centro con «VW-Bta-P. Aranda» (16) → 152 → **150**; Asesor con 28
caracteres → 236 → **220**.

## 5. Tarjetas de KPI

| Propiedad | Valor |
|---|---|
| Tamaño | 215 × 80, radio 6, fondo `#FFFFFF` |
| Nombre del dato | Segoe UI regular 10, `#323131`, arriba |
| Valor | Segoe UI negrilla 16; color según diseño 4.6 (neutro, informativo o feedback tono 700) |
| Ícono | Por defecto **sin ícono** (como «Cotizaciones»). Si el analista pide ícono, se pregunta el tamaño (4.17-7) |

## 6. Gráficos

Fondo `#FFFFFF`, esquinas 0, título Segoe UI negrilla 14 `#323131` alineado a la izquierda, 10 px entre título y
gráfico, ejes y leyendas Segoe UI 10, etiquetas de datos Segoe UI 10 sobre `#F5F5FA` (diseño 4.4). Qué gráfico usar
para cada pregunta: `18_kpis_y_graficos.md`.

## 7. Cómo se mantiene este diccionario

- Las medidas fijas (secciones 2–6) cambian solo por decisión del equipo, registrada en
  `01_Creacion/04_Control_de_Versiones/`.
- Los promedios de referencia (anchos por filtro, filtros más usados) se regeneran solos con
  `guia_creacion.py generar` al iniciar cada creación; nunca se editan a mano.
- Si un censo nuevo muestra un patrón distinto (por ejemplo, otro alto de encabezado), la IA lo informa como
  propuesta; no cambia este documento por su cuenta.
