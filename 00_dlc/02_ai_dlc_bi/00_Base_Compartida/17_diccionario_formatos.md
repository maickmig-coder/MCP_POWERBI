# 17. DICCIONARIO DE FORMATOS — POSICIONES Y MEDIDAS EXACTAS

Versión: 1.1 (2026-12-01). Complementa `02_diseno_corporativo.md` (colores, letras, estilos): aquí van **dónde va
cada cosa y de qué tamaño**, para que todos los tableros nuevos queden iguales sin que la IA tenga que decidirlo.
Las medidas están escritas en el programa `01_Creacion/scripts/construir_reporte.py` (regla 20), que arma el reporte
desde cero; si una medida cambia aquí, cambia también allá.

Origen de cada medida:
- **Modelo del header** entregado por el equipo (título → separador → última actualización → logo a la derecha).
- **Tablero de referencia «Cotizaciones»**: composición del cuerpo (fila de KPI, botones, 2 filas × 3 gráficos).
- **Censos**: alto del encabezado, segmentaciones y tarjetas, medidos por `guia_creacion.py` en
  `01_Creacion/guia/guia-filtros-y-formatos.md` (se regenera al iniciar cada creación).
- **Ensayo «Ensayo MCP» (borrado; se conserva en el historial de git, commit `07bf5e5`) (2026-12-01)**: medidas corregidas al verlas en Power BI y aprobadas por el equipo
  (título, separador, «Última actualización», logo, ancho de filtros, filtro de fecha). Ningún tablero nuevo depende
  de otro tablero ni de una versión guardada: las medidas quedan escritas aquí y en el programa.

Unidades: posiciones y tamaños en píxeles del lienzo de Power BI (1280 × 720); tamaños de letra en **pt**, con el
mismo número del diseño (decisión 4.17-1: así lo usan los tableros censados).

---

## 1. Lienzo

| Elemento | Valor |
|---|---|
| Página | 1280 × 720, ajuste `FitToPage` («Ajustar a la página»), fondo `#F6F6F5` |
| Margen lateral del cuerpo | 14 |
| Separación entre contenedores | 9 |

El zoom que muestra Power BI Desktop (75 %, 53 %…) no se guarda en el archivo: depende del tamaño de la ventana y de
los paneles abiertos. Al publicar, la página se ajusta a la pantalla por `FitToPage`, igual que los tableros censados.

## 2. Encabezado (igual en todas las páginas)

```text
 x:0                                                                                              x:1280
 ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ y:0
 │  Título del tablero  │ Última actualización:                                        [logo Nebula]│
 │  (24 pt negrilla)    │ ─────────────────────                                                     │
 │                      │   01/12/2026 05:03:14 p. m.                                               │
 │ ┌──────────┐┌──────────┐┌───────────┐┌──────────┐ …                                               │ y:75
 │ │ Fecha    ││ Categoría││ Centro    ││ Marca    │   (segmentaciones oscuras, alto 69)              │
 │ └──────────┘└──────────┘└───────────┘└──────────┘                                                 │ y:144
 └──────────────────────────────────────────────────────────────────────────────────────────────────┘ y:156
```

| Elemento | x | y | Ancho | Alto | Formato |
|---|---:|---:|---:|---:|---|
| Fondo (rectángulo) | 0 | 0 | 1280 | **156** | `#323131`, sin borde. Alto medido en los censos (156–157) |
| Título (cuadro de texto) | 10 | 7 | **A** (2.1) | 60 | Segoe UI negrilla 24, `#FFFFFF`, alineado a la izquierda |
| Separador (rectángulo) | **S = 10 + A + 5** | 14 | **2** | 55 | Relleno `#FFFFFF`, sin borde ni fondo. No se usa la «línea» girada: Power BI la dibuja gruesa y con un bloque gris |
| Última actualización (tarjeta) | **F = S + 15** | 7 | 226 | 68 | Estilo A (2.3): etiqueta «Última actualización:» Segoe UI 10 regular a la izquierda; valor Segoe UI negrilla 12 centrado; ambos `#FFFFFF`; fondo transparente |
| Línea bajo la etiqueta | F | 31 | 226 | 1 | Rectángulo `#FFFFFF` (estilo A) |
| Logo Nebula (imagen) | 1144 | 23 | **121** | **29** | `00_fuentes\Logo_Nebula.png` (alta resolución, 320 × 71), escala **«Ajustar»**, sin fondo |
| Fila de segmentaciones | desde 9 | 75 | según 4.1 | 69 | Estilo oscuro (sección 4); la primera es siempre el filtro de fecha (4.2) |

**El separador se limita a donde termina el título** y la «Última actualización» va **siempre pegada al separador**
(15 px después, y 7), con la misma distancia en todas las páginas y todos los tableros.

### 2.1 Ancho del título (A)

- `A = 20 × caracteres del título + 20`, redondeado hacia arriba a múltiplos de 5. En el ensayo, con 17 px por
  carácter, «Ensayo MCP» se cortaba; con 20 px se ve completo.
  Ejemplo: «Cotizaciones» (12 caracteres) → A = 260 → separador en x 275 → fecha en x 290.
- Si el tablero tiene varias páginas, el título puede ser el nombre de la página (ej.: «Cotizaciones», «Detalle»).
  Cada página calcula su propio A; la fecha queda siempre a la misma distancia de su separador.
- Límite: la tarjeta de la fecha no puede pasar de x 909 (debe terminar antes del logo), es decir títulos de hasta
  ~42 caracteres. Si es más largo, la IA **propone al analista un título corto** (el nombre completo queda en el
  nombre del archivo y de la página). No se reduce la letra.

### 2.2 Logo

Se usa **solo el logo Nebula**, 121 × 29 en x 1144, y 23, con escala «Ajustar» (decisión del equipo, 2026-12-01;
medida de GC - Flotillas). El archivo oficial es el de **alta resolución (320 × 71)**; el anterior de 160 × 36 se veía
borroso y quedó como `00_fuentes\Logo_Nebula_160x36_anterior.png` (no se usa). Los espacios de logo en gris del
modelo del header no se usan: no se agregan logos de marca (CasaToro, Motorysa u otros) en ningún tablero nuevo.

### 2.3 Última actualización (estilo A)

Decisión del equipo (2026-12-01), tomando como **referencia visual** el encabezado de los tableros del equipo; el
estilo queda escrito aquí y no depende de ningún otro tablero:

| Parte | Formato |
|---|---|
| Etiqueta | «Última actualización:», título de la tarjeta, Segoe UI 10 regular, `#FFFFFF`, a la izquierda |
| Línea | Rectángulo blanco de 226 × 1 en y 31, debajo de la etiqueta |
| Valor | Segoe UI negrilla 12, `#FFFFFF`, centrado (la tarjeta de Power BI centra el valor) |

Tabla y medida del modelo, iguales en todos los tableros nuevos (las crea el servidor de Power BI, regla 19):

| Elemento | Valor |
|---|---|
| Tabla | `Fecha De Actualización` (carga habilitada, sin relaciones) |
| Columna | `Fecha De Actualización`, fecha y hora, oculta, formato `dd/MM/yyyy hh:mm:ss AM/PM` |
| Consulta | `let Origen = DateTimeZone.SwitchZone(DateTimeZone.LocalNow(), -5, 0), Tabla = #table(type table [#"Fecha De Actualización" = datetimezone], {{Origen}}) in Tabla` |
| Medida | `Última Actualización = MIN ( 'Fecha De Actualización'[Fecha De Actualización] )`, formato `dd/MM/yyyy hh:mm:ss AM/PM` |
| Tarjeta | Usa la **medida** (el modelo bloquea las sumas automáticas, regla 19 §3.3) |

Se ve así: `01/12/2026 05:03:14 p. m.`. El formato `tt` no lo entiende Power BI (mostraba «tt» al final). La fecha se
calcula al actualizar el tablero (hora de Colombia, UTC−5), sin conexión ni credenciales.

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
| Fila de KPI | y 165, alto 80; hasta 6 tarjetas de 215 de ancho | Mismo tamaño; centradas en el espacio x 14–1130; separación pareja de hasta 40. **6 tarjetas de 215 no caben** en ese espacio: con 6 se angostan a 178 con separación de 9 |
| Botones de navegación | x 1144, ancho 124, alto 29; y 166, 199 y 232 (hasta 3) | Variante menú, primario o texto (diseño 4.3), radio 6 |
| Gráficos, fila 1 | y 252, alto 222 | 3 columnas de 411: x 14, 434, 854 |
| Gráficos, fila 2 | y 483, alto 223 | Mismas columnas |
| Gráfico de 2 o 3 columnas | Ancho 831 (2) o 1251 (3) | Para detalle, matriz o una serie larga |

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
| Orden | Primero el filtro de fecha (4.2); después la jerarquía del diseño 4.2 | Decisión 2026-12-01 |

### 4.1 Ancho según los caracteres (la IA lo calcula sola)

1. **L** = cantidad de caracteres del texto más largo entre: el título del filtro, «Todas» (5) y el valor más largo
   del dato.
2. **Ancho = 8 × L + 65**, más **16 por cada nivel extra** si el filtro es una jerarquía; redondeado al múltiplo de 5
   más cercano, con mínimo **110** y máximo **220** (decisión 2026-12-01: con la regla anterior, 7 × L + 40, la lista
   desplegada se cortaba). Con el máximo de 220, los valores de más de ~19 caracteres se ven con «…».
3. Cómo se conoce el valor más largo:
   - **Con el tablero abierto y actualizado por el analista** (servidor de modelado conectado, regla 19 §5): medirlo
     con `MAXX(VALUES(Tabla[columna]), LEN(Tabla[columna]))`; si pasa de 30 caracteres se usa 30.
   - **En simulación o sin datos:** usar el «ancho promedio» del mismo filtro en la guía
     (`guia-filtros-y-formatos.md`, 2.1); si no está, usar: año o trimestre 115, mes 130, filtros de pocas
     palabras (estado, categoría, tipo) 135, nombres (centro, asesor, campaña, marca, modelo) 180.
   - Al tener datos, se recalcula con el paso 1.
4. **Que quepan en una fila:** suma de anchos + 6 × (cantidad − 1) ≤ 1262. Si no caben, se angosta primero el más
   ancho, de 5 en 5, sin bajar de 110. Si aun así no caben, o hay **más de 8 filtros** (contando el de fecha), se
   pregunta al analista cuáles van a otra página o al panel de filtros.
5. Se alinean a la izquierda desde x 9. No se estiran para llenar la fila.

Ejemplos: Fecha (jerarquía de 3 niveles, «Septiembre» = 10) → 80 + 65 + 32 = **175**; Categoría (L = 9) → **135**;
Centro con «Medellín Centro» (15) → **185**.

### 4.2 Filtro de fecha (siempre)

Todo tablero nuevo lleva, **primero en la fila de filtros de cada página**, un filtro «Fecha» en jerarquía (forma por
defecto; la alternativa está al final de esta sección):

| Nivel | Columna | Se ve |
|---|---|---|
| 1 | `Calendario[Año]` | 2025, 2026 |
| 2 | `Calendario[Mes]` | Enero, Febrero… (orden de calendario, nombre completo) |
| 3 | `Calendario[Día]` | 1, 2, 3… (en todos los meses) |

- **Abre hasta el nivel del mes:** los años aparecen desplegados mostrando sus meses; los días se despliegan a mano.
- Se descartó dejar días solo en el mes actual: Power BI mostraba «(En blanco)» bajo cada mes (ensayo 2026-12-01).
- Ancho por 4.1 (175 con la jerarquía de 3 niveles).
- Requiere la tabla `Calendario` estándar (regla 20 §3); sin ella el programa se detiene.

**Se pregunta en el levantamiento** (decisión 2026-12-02): «¿Cómo quieres el filtro de fecha: uno solo en jerarquía
(Año → Mes → Día) o tres filtros aparte (Año, Mes y Día)?». La jerarquía es la opción **por defecto**. Si el analista
pide la alternativa, van **tres filtros aparte, primeros en la fila**: «Año» (110), «Mes» (145, nombre completo) y
«Día» (110). En la especificación: `"filtro_fecha": "jerarquia"` (por defecto) o `"separado"`.

En las dos formas, Año, Mes y Día ya están cubiertos: **no se proponen además como filtros sueltos**. Otro corte de
tiempo (por ejemplo, trimestre) va como filtro adicional solo si el analista lo pide.

## 5. Tarjetas de KPI

| Propiedad | Valor |
|---|---|
| Tamaño | 215 × 80 (178 si son 6), radio 6, fondo `#FFFFFF` |
| Nombre del dato | Título de la tarjeta, Segoe UI regular 10, `#323131`, centrado, arriba |
| Valor | Segoe UI negrilla 16; color según diseño 4.6: neutro `#323131`, informativo `#1A73E8`, positivo `#4B8435`, negativo `#B53737` |
| Ícono | Por defecto **sin ícono** (como «Cotizaciones»). Si el analista pide ícono, se pregunta el tamaño (4.17-7) |

## 6. Gráficos

Fondo `#FFFFFF`, esquinas 0, título Segoe UI negrilla 14 `#323131` alineado a la izquierda, 10 px entre título y
gráfico, ejes y leyendas Segoe UI 10, etiquetas de datos Segoe UI 10 sobre `#F5F5FA` (diseño 4.4). Qué gráfico usar
para cada pregunta: `18_kpis_y_graficos.md`.

- **Gráficos de tiempo:** el eje es siempre `Calendario[Mes Año]` («Enero 2026», «Febrero 2026»…), ordenado por
  `Calendario[Orden Mes Año]`. Nunca la fecha suelta (en el ensayo el eje mostraba «e… 2…» cortado).
- **Barras y columnas:** ordenadas de mayor a menor por la medida, con etiquetas de datos.
- **Circular y anillo:** etiquetas «categoría y porcentaje del total», sin leyenda, máximo 6 porciones (18).
- **Tabla y matriz:** encabezado `#B8D4F8` negrilla, líneas `#CDCDD1`, totales en negrilla (diseño 4.13).

## 7. Cómo se mantiene este diccionario

- Las medidas fijas (secciones 1–6) cambian solo por decisión del equipo, registrada en
  `01_Creacion/04_Control_de_Versiones/`, y se cambian a la vez en `construir_reporte.py`.
- Los promedios de referencia (anchos por filtro, filtros más usados) se regeneran solos con
  `guia_creacion.py generar` al iniciar cada creación; nunca se editan a mano.
- Si un censo nuevo muestra un patrón distinto (por ejemplo, otro alto de encabezado), la IA lo informa como
  propuesta; no cambia este documento por su cuenta.
