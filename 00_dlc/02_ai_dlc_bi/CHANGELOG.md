# CHANGELOG — AI-DLC de tableros (Creación, Modificación, Depuración)

Los cambios anteriores de cada proceso están en su `04_Control_de_Versiones/`.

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
