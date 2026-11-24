# V11.1 — Diccionario de formatos, origen de los datos, KPIs/gráficos, avance y cierre con censo

Fecha: 2026-11-20. Base: V11 (base compartida única, 2026-11-12).
Insumos: revisión completa de Creación (contradicciones y faltantes), respuestas del equipo, modelo del header,
tablero de referencia «Cotizaciones», medidas de los censos de GC - Flotillas y GC - Leads MG (52 segmentaciones)
y diccionario `20261120T144231-diccionario`.

## Decisiones del equipo

| # | Tema | Decisión |
|---:|---|---|
| E1 | Origen de los datos | Kiro siempre pregunta de dónde se consumen (Excel/CSV, DWH Athena, SQL de PSC u otra). Excel va por un camino más sencillo |
| E2 | Colores `good` / `bad` | Como pide el diseño: tono 700 (`#4B8435` / `#B53737`); el tema reutilizado se ajusta |
| E3 | Última actualización | El separador se limita a donde termina el título; la fecha va siempre pegada al separador (15 px, y 7); alto tomado del censo; en el diccionario de formatos |
| E3b | Logos | Solo Nebula; los espacios de logo en gris del modelo no se usan y no hay excepción para logos de marca |
| E4 | Documentación | Se retira `01_documentacion_tableros`: el levantamiento vive en `02_censo\[BI]\` junto al README y el censo |
| E5 | Segmentaciones | La IA define radio y ancho sola: ancho según los caracteres del dato; referencia promedio de los censos |
| E6 | KPIs y gráficos | Primero qué quiere saber el cliente; KPIs del analista o propuestos desde la base; gráfico adecuado a cada pregunta (cuartiles/participación → circular con %) |
| E7 | Filtros | Los da el analista; la IA propone los que existen en la base, con los censos como referencia en una guía que se actualiza en cada creación |
| E8 | Conexión | La IA deja las conexiones revisadas; el analista abre, guarda credenciales y conexión, actualiza y guarda el PBIP en la ruta definida |
| E9 | Avance y cierre | Avance en %; Kiro confirma con el analista al terminar el desarrollo; censo obligatorio sin opción de cancelarlo |
| E10 | Disparadores | Se agregan para Kiro y Claude Code |
| E11 | Publicación | La hace el analista; fuera del proceso |
| E12 | Herramienta | `@microsoft/powerbi-modeling-mcp@latest` en Kiro y en Claude Code |

## Decisiones por evidencia (censos)

| 4.17 | Decisión | Evidencia |
|---|---|---|
| 1 Unidades | Número del diseño tal cual en pt | GC - Leads MG: título 24 pt, fecha 12 pt, etiqueta 10 pt |
| 6 Radio de segmentaciones | 6 | 52 de 52 segmentaciones censadas |
| 5 Jerarquía fuera de Leads | Genérica (tiempo → organización → negocio → específicos) | Consecuencia de E7; el analista decide qué filtros van |
| 7 Ícono de KPI | Por defecto sin ícono | Tablero de referencia «Cotizaciones» y censos sin íconos |

Siguen pendientes: 4.17-2 (colores 6–8) y 4.17-3 (color de advertencia).

## Cambios (control de reglas, `13_control_evolucion_reglas.md`)

| Archivo / regla | Clasificación | Cambio |
|---|---|---|
| `00_Base_Compartida/17_diccionario_formatos.md` | NUEVA | Posiciones exactas: header 156, título, separador, título con ancho por caracteres, separador donde termina el título, «Última actualización» pegada al separador, logo, fila de segmentaciones, regla de ancho por caracteres, cuerpo «Cotizaciones», tarjetas, tabla `Fecha De Actualización` |
| `00_Base_Compartida/18_kpis_y_graficos.md` | NUEVA | Preguntas del cliente → KPIs (del analista o desde la base) → gráfico por tipo de pregunta; reglas de circular, barras y líneas |
| `01_Creacion/scripts/guia_creacion.py` y `guia/guia-filtros-y-formatos.md` | NUEVA | Guía generada desde los censos: encabezado medido, segmentaciones, anchos por filtro, filtros más usados, títulos inconsistentes, gráficos usados |
| `01_Creacion/kiro/steering/disparadores-creacion.md` (+ copia en `.kiro/steering/`) | NUEVA | Menú y disparadores DC-00 a DC-05 |
| `16_diccionario_datos_y_simulacion.md` | MODIFICADA | Paso 0 (origen de los datos), Paso 0.1 (Excel), Paso 3.1 (SQL de otro tablero sin heredar filtros), reparto IA/analista en la conexión, tabla de fecha → 17 |
| `02_diseno_corporativo.md` | MODIFICADA (V10.2) | Alto 156; radio 6; ancho por caracteres; letras en pt; `good`/`bad` 700 y ajuste del tema; jerarquía genérica; gráficos → 18; estados de 4.17 |
| `01_rutas_y_censo.md` | MODIFICADA | Sin `01_documentacion_tableros`; ruta del levantamiento; scripts, guía y disparadores de Creación |
| `10_plantilla_readme_tablero.md` | MODIFICADA | Campos de avance y levantamiento |
| `03_creacion.md` | REESCRITA | Orden del levantamiento, fuentes por origen, reparto con el analista, formatos, herramienta, publicación del analista, cierre con censo obligatorio, avance por fases |
| `01_levantamiento_creacion.md` | REESCRITA | Preguntas P#, origen de datos, KPIs y gráficos ligados a preguntas, filtros, avance; se retira la línea «BI de referencia» |
| `flujo_operativo.md` | REESCRITA | 8 fases con porcentaje |
| `checklist_integral.md` | REESCRITA | Checklist único por fases |
| `checklist_general.md` | ELIMINADA | Era copia idéntica de `checklist_integral.md`; su contenido continúa en el integral |
| `README.md` (Creación) | MODIFICADA | Versión, disparadores, orden de lectura, inicio y bloqueos |
| `.kiro/settings/mcp.json` / `.mcp.json` | MODIFICADA / NUEVA | Servidor de modelado `@latest` para Kiro y Claude Code |
| `CLAUDE.md` | MODIFICADA | Sección 3 con las reglas V11.1 e importación de los disparadores |

Reglas conservadas: BI nuevo únicamente, dos correos, trabajo en `01_kiro`, diccionario para Athena/SQL, modo
simulación, sin credenciales, sin crear objetos en la base, aprobación de propuestas, diseño corporativo, solo logo
Nebula, versión `00_original` y censo `Inicial`.

## Validaciones

- `guia_creacion.py estado` / `generar` ejecutados contra los 2 censos (52 segmentaciones, encabezados 156–157).
- Búsqueda de referencias a `01_documentacion_tableros`, al checklist eliminado y a las decisiones 4.17 cerradas.
- Revisión documental; **no se probó aún construyendo un tablero real**. Primera prueba prevista: tablero de referencia «Cotizaciones».
