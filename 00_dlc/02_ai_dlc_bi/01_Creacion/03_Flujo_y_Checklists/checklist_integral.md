# CHECKLIST INTEGRAL — CREACIÓN DE BI

Checklist único de Creación (reemplaza a `checklist_general.md`, que era una copia idéntica). Marcar `Cumple`,
`No cumple` o `No aplica` (con motivo). No declarar el BI listo si existe un bloqueo de seguridad, exactitud,
integridad, aceptación o censo.

## A. Inicio y trazabilidad (fase 1 · 5 %)
- [ ] Se confirmó que es un BI nuevo y no una modificación/depuración disfrazada.
- [ ] Nombre exacto del BI aprobado y título del header acordado (título corto solo si pasa de ~40 caracteres).
- [ ] Correo de quien trabaja/diseña y correo de quien solicita/es dueño registrados.
- [ ] README, levantamiento (`[BI] - levantamiento.md`) y fila del registro central creados en `02_censo`.
- [ ] Carpeta de trabajo `01_ia\[Nombre exacto BI]\` creada y ruta verificada.
- [ ] Guía de filtros y formatos al día (`guia_creacion.py estado` = AL_DIA) y su `guia_id` registrado.
- [ ] Avance informado y registrado en el README.

## B. Levantamiento (fase 2 · 20 %)
- [ ] Preguntas del cliente registradas (P1, P2…) antes de definir KPIs o gráficos.
- [ ] Se preguntó si el analista define los KPIs o desea propuestas desde la base.
- [ ] Cada KPI responde a una pregunta, se puede calcular con columnas existentes y quedó aprobado, rechazado o pendiente.
- [ ] Se preguntó si el analista define los gráficos o desea propuestas; cada gráfico es el adecuado para su tipo de pregunta (`18_kpis_y_graficos.md`).
- [ ] Filtros del header dados por el analista; los propuestos por la IA existen en la fuente.
- [ ] Alcance, exclusiones, criterios de aceptación, reglas de negocio y fuente de verdad documentados.
- [ ] Decisiones abiertas del diseño (4.17-2, 4.17-3) preguntadas solo si el tablero las necesita.

## C. Fuentes y conexión (fase 3 · 35 %)
- [ ] Se preguntó de dónde se consumen los datos (Excel/CSV, DWH Athena, SQL, otra).
- [ ] Excel/CSV: ruta acordada (fuera del repositorio), hoja o tabla, parámetro `RutaArchivo`, tipos fijados.
- [ ] Athena/SQL: diccionario vigente (`diccionario_id` registrado); fuente ubicada o declarada nueva.
- [ ] Si la conexión ya existía en otro tablero, se replicó igual.
- [ ] Consultas SQL de otros tableros: no se copiaron sus filtros sin decisión registrada.
- [ ] Columnas, datos personales y filtros de carga decididos por el analista; nada se heredó en silencio.
- [ ] Modo simulación aplicado cuando corresponde (`ModoSimulacion`, `Sim_` / `Real_` / `Src_`, carga deshabilitada en esas consultas).
- [ ] No se crearon tablas ni vistas en la base; faltantes registrados como dependencia externa.
- [ ] Ninguna contraseña, token ni cadena con credenciales en archivos.

## D. Modelo (fase 4 · 55 %)
- [ ] Granularidad, hechos/dimensiones, claves y relaciones justificadas.
- [ ] `Calendario` estándar (regla 20 §3: Año, Mes, Día, Mes Año, órdenes, relación, marcada como tabla de fechas) y `Fecha De Actualización` con la medida `Última Actualización` en `AM/PM` (17 §2.3).
- [ ] Medidas reutilizables revisadas antes de crear lógica nueva; medidas aprobadas.
- [ ] Tipos, nulos, duplicados y relaciones validados.
- [ ] RLS diseñada y probada cuando aplica.
- [ ] Modelo hecho desde cero con el servidor de Power BI (Desktop cerrado): es-CO, compatibilidad 1606, nombre `Model`.
- [ ] «Fecha y hora automáticas» apagada (`__PBI_TimeIntelligenceEnabled = 0`) y sin tablas `LocalDateTable_…` / `DateTableTemplate_…`.
- [ ] Columnas numéricas sin resumen automático y `discourageImplicitMeasures` activo (19 §3.3).
- [ ] Modelo exportado a `01_ia\[BI]\[BI].SemanticModel\definition`.

## E. Páginas y diseño (fase 5 · 80 %)
- [ ] Reporte armado con `construir_reporte.py` desde `[BI] - especificacion.json` (regla 20), sin arreglos a mano.
- [ ] Header de 156: título (x 10, 20 px por carácter), separador de 2 px donde termina el título y «Última actualización» estilo A 15 px después del separador (y 7) en todas las páginas.
- [ ] Solo logo Nebula (x 1144); ningún otro logo.
- [ ] Filtro de fecha primero, según lo que eligió el analista: jerarquía Año → Mes → Día abierta hasta el mes (por defecto) o Año, Mes y Día aparte (17 §4.2); sin filtros sueltos repetidos de Año, Mes o Día.
- [ ] Durante el desarrollo el analista revisó sin guardar; guardó una sola vez, en la revisión final (regla 19 §2).
- [ ] Segmentaciones oscuras de 69 de alto, radio 6, ancho 8 × L + 65 (+16 por nivel) (17 §4.1), desde x 9 y en el orden de la jerarquía; en una sola fila salvo caso atípico confirmado con el analista.
- [ ] Filtros sincronizados en todas las páginas (lo elegido se mantiene al cambiar de página).
- [ ] Cifras de los KPI completas; resumidas (millones) solo en dinero y por decisión del analista.
- [ ] Gráficos de tiempo con `Calendario[Mes Año]` («Ene 26»).
- [ ] Etiquetas de los ejes completas, sin «…» (17 §6); eje de tiempo en dos niveles (meses cortos arriba, año debajo).
- [ ] Organización de 17 §3: KPI al centro repartidos a lo ancho, botones de navegación a la derecha uno debajo del otro, nota solo si aclara algo, filas de gráficos según el volumen de datos; nada montado ni fuera de la página de 1280 × 720 (revisión automática).
- [ ] Circulares/anillos con porcentaje y máximo 6 porciones; barras ordenadas con valor; tiempo en orden cronológico.
- [ ] Títulos de gráficos y filtros corresponden al contenido real.
- [ ] Tema Nebula escrito desde cero con `good` `#4B8435` y `bad` `#B53737`; dataColors en orden corporativo.
- [ ] Cada KPI y gráfico usa una medida aprobada (ninguna suma automática de columnas).
- [ ] Letras en pt con el número del diseño; contraste revisado.
- [ ] Marcadores, botones, navegación e interacciones revisados; sin visuales ocultos ni objetos rotos.

## F. Validación técnica (fase 6 · 90 %)
- [ ] Revisión automática sin errores (`revisar_tablero.py`, regla 21); avisos explicados al analista y registrados en el levantamiento.
- [ ] Sin referencias rotas ni campos inexistentes.
- [ ] Formato PBIP y estructura de proyecto válidos; archivos de texto en UTF-8 sin BOM cuando corresponde.
- [ ] Cada archivo del reporte validado contra su esquema oficial de Microsoft; IDs de páginas y visuales únicos; `logicalId` nuevos (19 §4).
- [ ] Power BI Desktop estuvo cerrado durante todas las escrituras de la IA.
- [ ] Desarrollo confirmado como terminado con el analista.

## G. Revisión del analista (fase 7 · 95 %)
- [ ] El analista abrió el tablero, ingresó credenciales, guardó la conexión y actualizó sin errores.
- [ ] `ModoSimulacion = false` (si se usó); esquema real verificado; diferencias reportadas para el censo/diccionario.
- [ ] Cifras conciliadas con la fuente de verdad; filtros, periodos e interacciones probados.
- [ ] Anchos de segmentación recalculados con los datos reales (17 §4.1).
- [ ] Ajustes hechos en `01_ia` y aprobación registrada.

## H. Versión, censo y cierre (fase 8 · 100 %)
- [ ] Carpeta del tablero movida (no copiada) de `01_ia` a `01_versiones\00_original\[Nombre exacto BI]\` (`01_ia` queda vacía), con la especificación, el registro de construcción y la última revisión automática (sin `.pbi\localSettings.json` ni `cache.abf`).
- [ ] Censo `Inicial` registrado (obligatorio, no se canceló ni pospuso); el censo actualizó el diccionario.
- [ ] Validación del censo con el dueño hecha, o registrada como pendiente con su advertencia.
- [ ] README (census_id de cierre, versión, 100 %) y registro central actualizados.
- [ ] Notas para la publicación entregadas; la publicación la hace el analista.
- [ ] Alertas, riesgos y pendientes comunicados.

## Bloqueos de Creación
No declarar `Listo para entrega` si falta la aprobación del alcance, hay discrepancias críticas sin resolver, la
conexión no fue verificada por el analista, la seguridad/RLS necesaria no está validada, existen errores bloqueantes
de integridad o el censo `Inicial` no está registrado. Documentar la causa y el estado.
