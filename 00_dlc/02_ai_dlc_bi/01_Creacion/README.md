# AI-DLC — CREACIÓN

Versión V11.3 (2026-12-01).

## Propósito
Construir un BI nuevo que responda las preguntas del cliente, con fuentes, modelo, KPIs, gráficos, filtros, diseño, validaciones y documentación trazables, avance en porcentaje y cierre con censo obligatorio.

## Uso autónomo
Este DLC se usa solo para crear un BI nuevo. Si el trabajo parte de un BI existente, detenerse y clasificarlo como Modificación o Depuración/Mejora según el objetivo. No usar este proceso para evadir el CENSO requerido en trabajos sobre BI existentes.

## Disparadores
Frases que activan este proceso en Kiro y en Claude Code: `kiro/steering/disparadores-creacion.md` (menú de Creación,
«crear tablero …», «avance del tablero …», «actualiza guía de creación», «cerrar tablero …»).

## Orden de lectura obligatorio
Las reglas comunes están en `../00_Base_Compartida/` (una sola base para Creación, Modificación y Depuración).

1. `../00_Base_Compartida/06_principios_y_controles.md`
2. `../00_Base_Compartida/01_rutas_y_censo.md`
3. `01_Reglas_del_Proceso/03_creacion.md`
4. `02_Plantillas/01_levantamiento_creacion.md`
5. `../00_Base_Compartida/18_kpis_y_graficos.md` (preguntas del cliente, KPIs y elección de gráficos)
6. `../00_Base_Compartida/16_diccionario_datos_y_simulacion.md` (origen de los datos; requiere el diccionario de `MCP_POWERBI\00_dlc\00_diccionario_datos` para Athena/SQL)
7. `../00_Base_Compartida/02_diseno_corporativo.md` y `../00_Base_Compartida/17_diccionario_formatos.md`
8. `../00_Base_Compartida/19_construccion_con_mcp.md` (construcción desde cero: modelo con el servidor de Power BI, reporte escrito por la IA) y `20_construccion_de_piezas.md` (cada pieza, Calendario, descripción del tablero y programa `construir_reporte.py`)
9. `guia/guia-filtros-y-formatos.md` (generada; regenerarla al iniciar)
10. `../00_Base_Compartida/03_integridad_validacion.md` y `04_archivos_y_encoding.md`
11. `../00_Base_Compartida/05_control_trazabilidad_tableros.md` y plantillas `10_plantilla_readme_tablero.md`, `11_plantilla_registro_central.md`, `12_plantilla_registro_cambio.md`
12. `../00_Base_Compartida/15_rendimiento_y_DAX.md` cuando aplique
13. `03_Flujo_y_Checklists/flujo_operativo.md` y `checklist_integral.md`

## Inicio obligatorio
1. Confirmar que se trata de un BI nuevo.
2. Confirmar nombre exacto y solicitar únicamente los dos correos: quien trabaja/diseña y quien solicita/es dueño.
3. Crear en `MCP_POWERBI\02_censo\[Nombre exacto BI]\` el `README.md` y el `[Nombre exacto BI] - levantamiento.md`; actualizar `02_censo\REGISTRO_CONTROL_TABLEROS.md`.
4. Crear la copia de trabajo en `MCP_POWERBI\01_bi\01_versiones\01_kiro\[Nombre exacto BI]\`.
5. Regenerar la guía de filtros y formatos:
   `python 00_dlc/02_ai_dlc_bi/01_Creacion/scripts/guia_creacion.py generar` (desde la raíz).
6. Levantamiento en este orden: preguntas del cliente → origen de los datos → KPIs → gráficos → filtros.
7. Construir (fuentes, modelo, páginas) informando el avance por fase.
8. Confirmar con el analista el fin del desarrollo; el analista abre, ingresa credenciales, actualiza y revisa.
9. Guardar la versión base en `01_versiones\00_original\[Nombre exacto BI]\` y **censarla (tipo `Inicial`), obligatorio y sin opción de cancelarlo**.
10. Actualizar README y registro central al 100 %. La publicación la hace el analista.

## Reglas de bloqueo
- No construir como creación si la solicitud realmente es modificación/depuración de un BI existente.
- No desarrollar en `01_versiones` (ni en `00_original`); el trabajo ocurre en `01_kiro`.
- No partir de plantillas ni copiar el PBIP de otro tablero: se arma desde cero (regla 19).
- No escribir archivos del tablero con Power BI Desktop abierto.
- No elegir KPIs ni gráficos sin la pregunta del cliente que responden; no construir propuestas sin aprobación.
- No definir una conexión de Athena/SQL fuera del diccionario de datos vigente (salvo fuente nueva declarada); no copiar el SQL de otro tablero con sus filtros sin decisión.
- No dar por verificada una conexión sin la confirmación del analista; no guardar secretos o credenciales.
- No crear tablas ni vistas en la base de datos.
- No declarar listo con bloqueantes, validaciones sin ejecutar o sin el censo `Inicial` registrado.

## Estructura
- `../00_Base_Compartida/`: reglas transversales comunes a los tres procesos.
- `01_Reglas_del_Proceso/`: reglas específicas de creación.
- `02_Plantillas/`: levantamiento.
- `03_Flujo_y_Checklists/`: flujo por fases con avance y checklist integral (único).
- `scripts/guia_creacion.py` y `guia/`: guía de filtros y formatos medida en los censos.
- `scripts/construir_reporte.py`: arma el reporte desde cero a partir de `[BI] - especificacion.json` (regla 20).
- `kiro/steering/`: disparadores para Kiro (copia instalada en `.kiro\steering\`).
- `04_Control_de_Versiones/`: historial de auditoría y evolución.

## Alcance de diseño
Diseño corporativo V10.2 (`02_diseno_corporativo.md`) y posiciones exactas del diccionario de formatos (`17_diccionario_formatos.md`): header de 156 con el separador donde termina el título y la «Última actualización» siempre pegada al separador, solo logo Nebula, segmentaciones oscuras de radio 6 con ancho calculado por la IA, botones de radio 6 y cuerpo según el tablero de referencia «Cotizaciones».
