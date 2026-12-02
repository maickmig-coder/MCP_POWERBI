# REGISTRO CENTRAL DE CONTROL DE TABLEROS

> Ubicación: `MCP_POWERBI\02_censo\REGISTRO_CONTROL_TABLEROS.md` (un solo registro para todos los tableros).
> Creado el 2026-12-01 con los datos de los censos registrados (plantilla `00_dlc\02_ai_dlc_bi\00_Base_Compartida\11_plantilla_registro_central.md`).

| Tablero | Tipo de trabajo | Correo quien trabaja/modifica | Correo quien solicita/es dueño | Inicio | Estado | Última actualización | Ruta |
|---|---|---|---|---|---|---|---|
| GC - Flotillas | Censo Inicial (20261113T213106-gc-flotillas) | miguel.b@nebula.com.co | edgar.p@nebula.com.co | 2026-11-13 | Censado — pendiente de validación del dueño: 32 pendientes; Modificación y Depuración bloqueadas | 2026-11-13 | `02_censo\GC - Flotillas\` · versión `01_bi\01_versiones\00_original\GC - Flotillas\` |
| GC - Leads MG | Censo Inicial (20261120T143932-gc-leads-mg) | miguel.b@nebula.com.co | paola@nebula.com.co | 2026-11-20 | Censado — pendiente de validación del dueño: 27 pendientes; Modificación y Depuración bloqueadas | 2026-11-20 | `02_censo\GC - Leads MG\` · versión `01_bi\01_versiones\00_original\GC - Leads MG\` |
| GC - Usados | Censo Inicial (20261124T184949-gc-usados) | miguel.b@nebula.com.co | loana@nebula.com.co | 2026-11-24 | Censado — pendiente de validación del dueño: 124 pendientes; Modificación y Depuración bloqueadas | 2026-11-24 | `02_censo\GC - Usados\` · versión `01_bi\01_versiones\00_original\GC - Usados\` |

## Regla

Actualizar al iniciar, cambiar responsable, cambiar estado o cerrar el trabajo.

Para el control de personas se utilizan únicamente los dos correos definidos.

## Pendientes generales

- Los tres censos esperan la validación de su dueño (guía de validación del DLC del censo). Hasta entonces,
  Modificación y Depuración quedan bloqueadas para esos tableros.
- GC - Flotillas (ritual 2.3.8) y GC - Leads MG (2.3.10) siguen válidos con el ritual vigente (2.3.14); repetirlos es
  opcional y agrega la columna de servidor o archivo, la fila de datos personales y los vacíos de filtros de carga.
