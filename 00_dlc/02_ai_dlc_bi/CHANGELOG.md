# CHANGELOG — AI-DLC de tableros (Creación, Modificación, Depuración)

Los cambios anteriores de cada proceso están en su `04_Control_de_Versiones/`.

## V11.4.2 — 2026-12-02 · Guardado del analista, forma del filtro de fecha y lecciones del ensayo

- **El analista no guarda durante el desarrollo** (regla 19 §2): en cada tanda abre, actualiza y revisa sin guardar;
  guarda una sola vez, en la revisión final. Si guardó antes, la IA pregunta si hubo cambios a mano (sin cambios →
  reconstruir con `--forzar`; con cambios → pasarlos primero a la especificación). Motivo: al guardar, Power BI
  reescribe el reporte y el programa ya no puede aplicar ajustes sin forzar. Actualizado en reglas 19 y 20, reglas de
  Creación, flujo, checklist, README, disparadores, `CLAUDE.md` y guía de Kiro.
- **Filtro de fecha:** por defecto en jerarquía; en el levantamiento se pregunta si lo prefieren como Año, Mes y Día
  aparte (`"filtro_fecha": "separado"`). Año, Mes y Día no se proponen además como filtros sueltos (17 §4.2, diseño
  4.2, plantilla, reglas de Creación, disparadores). `construir_reporte.py` y `revisar_tablero.py` soportan las dos
  formas (probadas: 0 errores y 0 avisos en cada una).
- Tema Nebula: letra Segoe UI en todos los textos (antes «Segoe UI Semibold» en títulos y encabezados), como pide el
  diseño 4.7.
- Registro de lecciones aprendidas (`09`): lecciones del tablero de ensayo.
- Sin cambio por decisión del equipo: la prueba con una fuente real será la primera creación; Modificación aún no
  adopta las reglas 19–21.

## V11.4.1 — 2026-12-01 · Auditoría final de la documentación

- Cierre de Creación: la versión `00_original` guarda, junto con el PBIP, la especificación, el registro de
  construcción y la última revisión automática (reglas de Creación §10, DC-05, flujo, checklist, README).
- Kiro: nueva guía `.kiro/steering/contexto-proyecto.md` (siempre activa) con el contexto general que Claude lee en
  `CLAUDE.md`: forma de trabajar, mapa, puesta en marcha, estado y prohibiciones.
- Diseño corporativo: separador como rectángulo de 2 px; «Última actualización» estilo A con medida y `AM/PM`.
- Regla 18: los gráficos de tiempo usan `Calendario[Mes Año]`.
- Plantilla del levantamiento: especificación, filtro de fecha fijo, columna de fecha principal para el Calendario,
  fechas automáticas apagadas y resultado de la revisión automática.
- Títulos de la base compartida con el número de su archivo (02, 03, 04, 06, 07, 08, 09, 13, 15); el diseño y los
  principios conservan su numeración interna 4.x y 1.x.
- Sin cambio: Modificación aún no adopta las reglas 19–21 (se revisará cuando se trabaje ese DLC).
- **Carpeta de trabajo renombrada:** `01_bi\01_versiones\01_kiro\` → `01_bi\01_versiones\01_ia\` en Creación,
  Modificación, Depuración, `CLAUDE.md`, guías de Kiro, README y programas (`construir_reporte.py` solo construye
  en `01_ia`). El censo reconoce `01_ia` como copia de trabajo (R53/R54 y `censo_versiones.py`; ver su CHANGELOG).
  El historial no se reescribe.
- Tablero de ensayo borrado (se conserva en el historial de git, commit `07bf5e5`).
- Mapa de rutas: archivos de trabajo de la IA en `01_ia` y su paso a `00_original`.
- Servidores MCP y licencia: si no están aprobados o la licencia no está aceptada, la IA avisa y guía a la persona
  paso a paso (`CLAUDE.md` sección 5, `.kiro/steering/contexto-proyecto.md`, README de Creación); prohibición de
  aceptarla sin que una persona la haya leído y lo pida en las dos listas de «Prohibido».
- Versión V11.4.1 en `CLAUDE.md`, README de Creación, disparadores y guía de contexto de Kiro.

## V11.4 — 2026-12-01 · Revisión automática, fechas automáticas apagadas y documentación para equipos nuevos

- Nueva regla `00_Base_Compartida/21_revision_automatica.md` y programa `01_Creacion/scripts/revisar_tablero.py`:
  esquema oficial, modelo, Calendario, campos, solo medidas, encabezado, filtros, secretos y codificación; con un
  error no se entrega. Probado con el ensayo (0 errores) y con una copia dañada (detectó los 5 errores puestos).
- «Fecha y hora automáticas» apagada en todo modelo nuevo (`__PBI_TimeIntelligenceEnabled = 0`): Power BI creaba
  tablas de fecha ocultas que saturan el tablero (regla 19 1.2).
- Documentación para un equipo o cuenta nueva: `CLAUDE.md` (sección 5: puesta en marcha y estado), README del
  proyecto, README de Creación (V11.4) y disparadores de Kiro (DC-06 «revisa tablero»); `scripts/requirements.txt`.
- Detalle: `01_Creacion/04_Control_de_Versiones/v11_4_revision_y_puesta_en_marcha.md`.

## V11.3 — 2026-12-01 · Cada pieza del tablero y programa que arma el reporte

- Nueva regla `00_Base_Compartida/20_construccion_de_piezas.md`: el reporte lo arma `01_Creacion/scripts/construir_reporte.py`
  desde `[BI] - especificacion.json` (Kiro y Claude usan el mismo programa); tabla `Calendario` estándar; tema Nebula
  escrito desde cero; ajustes del analista se pasan a la especificación y se reconstruye.
- Diccionario de formatos 1.1 (aprobado por el equipo con el ensayo): título 20 px por carácter; separador rectángulo
  de 2 px; «Última actualización» estilo A (etiqueta, línea y fecha centrada) con medida y formato `AM/PM`; logo de
  alta resolución 121 × 29 «Ajustar»; filtros 8 × L + 65 (+16 por nivel); filtro de fecha siempre primero, Año → Mes →
  Día abierto hasta el mes; gráficos de tiempo por «Mes Año» («Enero 2026»); 6 KPI se angostan a 178.
- Regla 19 1.1: versiones de esquema publicadas (report 3.3.0, visualContainer 2.13.0); tablas calculadas con el
  servidor; el programa detecta si el tablero está abierto.
- Logo oficial reemplazado por la versión de alta resolución (320 × 71); el anterior queda como respaldo.
- Nueva forma de trabajo: antes de modificar cualquier cosa, la IA propone y el analista decide.
- Detalle: `01_Creacion/04_Control_de_Versiones/v11_3_piezas_y_programa.md`.

## V11.2 — 2026-12-01 · Creación desde cero con el servidor de Power BI

- Nueva regla `00_Base_Compartida/19_construccion_con_mcp.md`: el tablero se arma desde cero, sin plantillas. El
  modelo se hace con el servidor `powerbi-modeling` (es-CO, compatibilidad 1606, solo medidas) y el reporte PBIR lo
  escribe la IA (archivos mínimos y versiones de esquema). Power BI Desktop permanece cerrado mientras la IA escribe;
  con el tablero abierto solo se consulta. El reporte se valida contra el esquema oficial.
- Evidencia: ensayo `01_kiro\Ensayo MCP` (abrió, actualizó y guardó sin errores).
- El tema Nebula se escribe desde cero (antes: «partir de `Tema_1_BI_Nebula`»).
- Detalle: `01_Creacion/04_Control_de_Versiones/v11_2_construccion_mcp.md`.

## V11.1 — 2026-11-20 · Creación: formatos, origen de los datos, KPIs/gráficos, avance y censo obligatorio

- Nuevos en la base: `17_diccionario_formatos.md` (posiciones exactas; «Última actualización» siempre en el mismo
  lugar; ancho de segmentaciones por caracteres) y `18_kpis_y_graficos.md` (preguntas → KPIs → gráfico adecuado).
- Regla 16: se pregunta siempre el origen de los datos (Excel por camino sencillo); el SQL de otro tablero no se
  copia con sus filtros; la IA deja la conexión revisada y el analista la guarda y actualiza.
- Diseño V10.2: alto 156, radio 6, letras en pt, `good`/`bad` en tono 700; quedan pendientes 4.17-2 y 4.17-3.
- Creación: guía de filtros y formatos generada desde los censos, disparadores para Kiro/Claude, avance en %,
  censo `Inicial` obligatorio, publicación a cargo del analista, checklist único.
- Detalle: `01_Creacion/04_Control_de_Versiones/v11_1_formatos_fuentes_avance.md`.

## V11 — 2026-11-12 · Base única y censo del tablero final

**Una sola base compartida.** Las tres copias de `00_Base_Compartida` (que ya diferían en 9 de 15 documentos) se
reemplazaron por `00_dlc/02_ai_dlc_bi/00_Base_Compartida/`, tomada de Creación (diseño V10, diccionario de datos):
- `01_rutas_y_censo.md` reescrito como documento común: rutas, versiones, copia de trabajo, puerta del censo por
  proceso y trazabilidad.
- Los checklists integrales (antes `14_checklist_integral.md`) pasan a `03_Flujo_y_Checklists/checklist_integral.md`
  de cada proceso, porque son distintos por naturaleza.
- Lo propio de Depuración que estaba en la base (controles reforzados de integridad, edición segura y rendimiento;
  alcance visual) pasa a `03_Depuracion/01_Reglas_del_Proceso/controles_reforzados_depuracion.md`; el protocolo de
  eliminación segura, a `03_Depuracion/01_Reglas_del_Proceso/`.
- Las lecciones aprendidas de Depuración se suman a `09_lecciones_aprendidas.md` común.
- Modificación y Depuración pasan del diseño V9 al V10 (con su regla de aplicación por proceso) y a la ruta correcta
  del logo (`02_ai_dlc_bi\00_fuentes\Logo_Nebula.png`; antes apuntaban a `02_ai_dlc_creacion_modificacion`).

**Censo del tablero final (ritual del censo v2.3.6).** Modificación y Depuración solo parten de un censo que
`censo.py vigencia` declare VIGENTE y APTO; preparan la copia desde la última versión guardada; al cerrar guardan la
versión nueva `NN_<proceso>_<ID>` y la censan (`Actualización`). Creación guarda `00_original` y la censa (`Inicial`).

**Trazabilidad en la salida del censo.** El README de cada tablero y el registro central pasan de `01_versiones\00_original`
a `02_censo\[BI]\README.md` y `02_censo\REGISTRO_CONTROL_TABLEROS.md`: `01_versiones` queda solo para versiones.

**Diccionario por proceso.** Modificación aplica la regla 16 si agrega fuentes; Depuración solo depura y no agrega.

Respaldo de la estructura anterior: historial de git (commit previo a este cambio).
