# 17. DICCIONARIO DE FORMATOS — POSICIONES Y MEDIDAS EXACTAS

Versión: 1.3 (2026-12-02). Complementa `02_diseno_corporativo.md` (colores, letras, estilos): aquí van **dónde va
cada cosa y de qué tamaño**, para que todos los tableros nuevos queden iguales sin que la IA tenga que decidirlo.
Las medidas están escritas en el programa `01_Creacion/scripts/construir_reporte.py` (regla 20), que arma el reporte
desde cero; si una medida cambia aquí, cambia también allá.

Origen de cada medida:
- **Modelo del header** entregado por el equipo (título → separador → última actualización → logo a la derecha).
- **Tablero de referencia «Cotizaciones»**: estilo del cuerpo (KPI, botones, gráficos). La organización no es un
  molde fijo: se acomoda a lo que necesita cada tablero, sin cantidades máximas (sección 3; ejemplos del equipo:
  «NPS» y «Flujo Comercial», 2026-12-02).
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
| Fondo (rectángulo) | 0 | 0 | 1280 | **156** | `#323131`, sin borde. Alto medido en los censos (156–157). **+75 por cada fila extra de filtros** (4.1, caso atípico) |
| Título (cuadro de texto) | 10 | 7 | **A** (2.1) | 60 | Segoe UI negrilla 24, `#FFFFFF`, alineado a la izquierda |
| Separador (rectángulo) | **S = 10 + A + 5** | 14 | **2** | 55 | Relleno `#FFFFFF`, sin borde ni fondo. No se usa la «línea» girada: Power BI la dibuja gruesa y con un bloque gris |
| Última actualización (tarjeta) | **F = S + 15** | 7 | 226 | 68 | Estilo A (2.3): etiqueta «Última actualización:» Segoe UI 10 regular a la izquierda; valor Segoe UI negrilla 12 centrado; ambos `#FFFFFF`; fondo transparente |
| Línea bajo la etiqueta | F | 31 | 226 | 1 | Rectángulo `#FFFFFF` (estilo A) |
| Logo Nebula (imagen) | 1144 | 23 | **121** | **29** | `00_fuentes\Logo_Nebula.png` (alta resolución, 320 × 71), escala **«Ajustar»**, sin fondo |
| Fila de segmentaciones | desde 9 | 75 (filas extra: 150, 225…) | según 4.1 | 69 | Estilo oscuro (sección 4); la primera es siempre el filtro de fecha (4.2) |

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

## 3. Cuerpo de la página: organización flexible

Decisión del equipo (2026-12-02): **no hay cantidades máximas** de filtros, KPI, botones ni gráficos. Es cuestión de
organización: las reglas fijan medidas, márgenes y estilos, y el programa acomoda las piezas según lo que necesite
el tablero. La **página no crece hacia abajo**: siempre es 1280 × 720. Si algo no cabe sin verse saturado, se reparte
(3.2).

```text
 y:0    ┌ Encabezado (sección 2): 156; +75 por cada fila extra de filtros (caso atípico) ┐
 y:165  [  KPI 1  ] [  KPI 2  ] [  KPI 3  ] [  KPI 4  ]                      [Botón 1]
                                                                             [Botón 2]
        Nota opcional: aclaración de una regla de negocio o fuente de los datos
        [ Gráfico 1                  ] [ Gráfico 2                  ]   ← fila 1
        [ Gráfico 3       ] [ Gráfico 4       ] [ Gráfico 5        ]   ← fila 2
 y:706
```

| Zona | Posición y tamaño | Regla |
|---|---|---|
| Franja de KPI y botones | Empieza 9 debajo del encabezado (y 165 con una fila de filtros) | Contiene los KPI y los botones de navegación; termina donde termina lo más bajo de los dos |
| KPI | Alto 80, separación 9 | **Siempre al centro y repartidos a lo ancho**: ocupan de x 14 a x 1130 si hay botones de navegación, o hasta x 1266 si no hay. Todos del mismo tamaño. Solo si quedarían de menos de 120 de ancho pasan a una fila más (un tablero rara vez lleva tantos) |
| Botones de navegación (a otras páginas) | x 1144, ancho 124, alto 29; el primero 10 debajo del encabezado (y 166), cada uno 33 más abajo | **Siempre a la derecha, uno debajo del otro**, los que haga falta. Variante menú, primario o texto (diseño 4.3), radio 6 |
| Nota (opcional) | x 14, ancho 1252, alto 26, sin relleno interno; debajo de la franja | Texto auxiliar Segoe UI 10, `#898C93` (diseño 4.7 y 4.10); con 22 de alto la letra salía cortada (ensayo). Para aclarar una regla de negocio o la fuente («Fuente: Orbi»); no siempre se usa |
| Gráficos | Desde 9 debajo de la franja (o de la nota) hasta y 706; márgenes de 14 a los lados | Cada **fila** lleva los gráficos que necesite (1, 2, 3…), repartidos a lo ancho con separación 9; un gráfico puede pesar más que otro (`columnas`: 2 = el doble de ancho). Las filas se reparten parejo el alto disponible |
| Tamaño mínimo de un gráfico | 300 de ancho × 180 de alto | Por debajo se ve saturado: el programa se detiene y se reparte (3.2) |

### 3.1 Según el volumen de datos

La cantidad de gráficos por fila depende de **cuánto muestra cada uno**, no de un número fijo. La IA lo decide con el
perfil de los datos (regla 19 §5):
- un ranking con muchas categorías, una serie de muchos meses, una tabla o una matriz necesitan ancho: van solos en su
  fila o con más peso (`columnas`: 2 o 3);
- un circular o anillo de pocas porciones o un gráfico de pocas barras puede compartir la fila con 2 o 3 más;
- si el gráfico se vería apretado aunque cumpla el mínimo, la IA lo propone en otra fila, página o vista.

### 3.2 Cuando hay mucho que mostrar

El espacio de la página es limitado. Cuando no cabe todo sin verse saturado, se reparte en:
- **varias páginas**, unidas con los botones de navegación (lo más común); o
- **vistas con marcadores**: varios gráficos o matrices en el mismo lugar y botones que cambian cuál se ve (por
  ejemplo «Flujo Leads / Comportamiento por Marca / Fuente» encima de una matriz); o
- **las dos cosas**, según cómo dependen entre sí los datos: lo que se consulta junto va en la misma página con vistas;
  lo que es otro tema va en otra página.

Los **botones de vista** (marcadores) son distintos de los de navegación: nunca van en la columna derecha de
navegación. Un marcador es una «foto» de cómo se ve la hoja: muestra unas piezas y oculta otras **sin tocar los
filtros** (los filtros sincronizados y los KPI se mantienen). El botón de la vista activa se ve azul lleno (menú) y
los demás blancos con borde azul (primario). Al abrir la página se ve la primera vista. Hay dos niveles (decisiones
2026-12-02, aprobadas en el ensayo «Ensayo Organización»):

**1. Vistas de un gráfico:** varios gráficos en el mismo lugar; el marcador cambia solo ese lugar. Sirve para juntar
gráficos de la misma categorización, por ejemplo el mismo gráfico por mes con otra medida («Unidades» / «Valor de
factura»), o una matriz por sede, por canal o por asesor.
- **Gráficos:** botones **dentro del gráfico, arriba a la derecha**, en la línea del título: alto 27, letra 10,
  separación 5, ancho = 8 × caracteres + 28 (mínimo 70), a 5 del borde de arriba y 8 del de la derecha. El gráfico no
  pierde alto. Si los botones chocan con el título, el programa se detiene (títulos o botones más cortos).
- **Tablas y matrices:** fila de botones **encima**, alineada a la izquierda: alto 29, separación 6, ancho = 8 ×
  caracteres + 30 (mínimo 90); la tabla queda 6 debajo, con el resto del alto (mínimo 180).

**2. Vistas de hoja completa:** cuando la página tiene muchos gráficos o tablas (por ejemplo, una pestaña de
«Usuarios»). Los botones van **a la izquierda de los KPI, uno debajo del otro** (x 14, ancho 124, alto 29, cada uno
33 más abajo) y los KPI se corren a la derecha (desde x 152). Cada botón muestra su propio grupo de filas de gráficos
y oculta los de las demás vistas. Un gráfico dentro de una vista de hoja puede tener sus propias vistas: el marcador
de la hoja lo deja en su primera opción y el del gráfico cambia solo ese gráfico.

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
| Sincronización | **Sincronizados en todas las páginas**: los filtros del mismo campo comparten grupo, y lo que se elige en una página se mantiene al pasar a otra. Un filtro que solo está en una página filtra solo esa página; si debe aplicar en todas, se pone en todas | Decisión 2026-12-02 (ensayo) |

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
     (`guia-filtros-y-formatos.md`, 2.1); si no está, usar: año o trimestre 115, mes 145 («Septiembre» con la regla del paso 2), filtros de pocas
     palabras (estado, categoría, tipo) 135, nombres (centro, asesor, campaña, marca, modelo) 180.
   - Al tener datos, se recalcula con el paso 1.
4. **En una sola fila siempre que se pueda:** suma de anchos + 6 × (cantidad − 1) ≤ 1262. Si no caben, se angosta
   primero el más ancho, de 5 en 5, sin bajar de 110. No hay cantidad máxima de filtros. Si aun así no caben (caso
   atípico, como «Flujo Comercial» con 12 filtros), pasan a **una fila más** (y 150, 225…) con su ancho calculado, y
   el encabezado crece 75 por cada fila extra; el programa y la revisión lo avisan para confirmarlo con el analista,
   que también puede preferir llevar algunos al panel de filtros o a otra página.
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

Excepción: si la fuente **no tiene ninguna fecha**, la IA lo avisa en el levantamiento y el analista puede decidir
«sin filtro de fecha» (`"filtro_fecha": "ninguno"`): no se exige el Calendario y la decisión queda registrada. Casi
todos los tableros se manejan con fecha.

En las dos formas, Año, Mes y Día ya están cubiertos: **no se proponen además como filtros sueltos**. Otro corte de
tiempo (por ejemplo, trimestre) va como filtro adicional solo si el analista lo pide.

## 5. Tarjetas de KPI

| Propiedad | Valor |
|---|---|
| Tamaño | Alto 80; ancho repartido a lo ancho de la franja (sección 3), mínimo 120; radio 6, fondo `#FFFFFF` |
| Nombre del dato | Título de la tarjeta, Segoe UI regular 10, `#323131`, centrado, arriba |
| Valor | Segoe UI negrilla 16; color según diseño 4.6: neutro `#323131`, informativo `#1A73E8`, positivo `#4B8435`, negativo `#B53737` |
| Cifra | **Completa por defecto** (12.493, sin «12 mil»), con el formato de la medida. Solo el **dinero** se puede mostrar resumido (millones, miles de millones) si el analista lo decide: `"valor": "resumido"` (decisión 2026-12-02, ensayo) |
| Ícono | Por defecto **sin ícono** (como «Cotizaciones»). Si el analista pide ícono, se pregunta el tamaño (4.17-7) |

## 6. Gráficos

Fondo `#FFFFFF`, esquinas 0, título Segoe UI negrilla 14 `#323131` alineado a la izquierda, 10 px entre título y
gráfico, ejes y leyendas Segoe UI 10, etiquetas de datos Segoe UI 10 sobre `#F5F5FA` (diseño 4.4). Qué gráfico usar
para cada pregunta: `18_kpis_y_graficos.md`.

- **Gráficos de tiempo:** el eje es siempre `Calendario[Mes Año]` en forma corta («Ene 26», «Feb 26»…), ordenado por
  `Calendario[Orden Mes Año]`. Nunca la fecha suelta (en el ensayo el eje mostraba «e… 2…» cortado).
- **Etiquetas de los ejes completas, nunca con «…»** (decisión 2026-12-02, ensayo): el eje puede ocupar hasta el
  50 % del gráfico («Alto máximo» 50). En líneas y columnas «por mes» el eje va en **dos niveles abiertos**: los
  meses cortos arriba (Ene, Feb…, columna `Calendario[Mes Corto]`) y el año debajo, una sola vez por grupo de meses
  (decisión 2026-12-02, aprobada en el ensayo «Ensayo Organización»), con «Concatenar etiquetas» apagado: encendido, Power BI junta los
  dos niveles en cada etiqueta con el año arriba («2026 / Ene»). Así todas las etiquetas quedan iguales: ninguna se corta ni se parte
  distinto. Cada mes tiene al menos 45 de ancho y 12 meses caben en un gráfico de media fila (unos 600); si queda más
  angosto, Power BI muestra una barra de desplazamiento y el programa lo avisa. El filtro de fecha sigue mostrando
  el mes completo («Enero») y `Mes Año` («Ene 26») queda para tablas y matrices.
- **Barras y columnas:** orden automático según lo que se ve: si el eje es tiempo (columna del `Calendario`, por
  ejemplo «Mes Año»), orden cronológico; si es un ranking (otra categoría), de mayor a menor por la medida. Siempre
  con etiquetas de datos.
- **Circular y anillo:** etiquetas «categoría y porcentaje del total», sin leyenda, máximo 6 porciones (18).
- **Tabla y matriz:** encabezado `#B8D4F8` negrilla, líneas `#CDCDD1`, totales en negrilla (diseño 4.13).

## 7. Cómo se mantiene este diccionario

- Las medidas fijas (secciones 1–6) cambian solo por decisión del equipo, registrada en
  `01_Creacion/04_Control_de_Versiones/`, y se cambian a la vez en `construir_reporte.py`.
- Los promedios de referencia (anchos por filtro, filtros más usados) se regeneran solos con
  `guia_creacion.py generar` al iniciar cada creación; nunca se editan a mano.
- Si un censo nuevo muestra un patrón distinto (por ejemplo, otro alto de encabezado), la IA lo informa como
  propuesta; no cambia este documento por su cuenta.
