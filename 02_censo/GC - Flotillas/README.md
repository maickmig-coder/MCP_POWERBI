# README — CONTROL E HISTÓRICO DEL TABLERO

> Creado el 2026-12-01 con los datos del censo registrado (plantilla `00_dlc\02_ai_dlc_bi\00_Base_Compartida\10_plantilla_readme_tablero.md`).
> Se conserva durante toda la vida del tablero: cada trabajo nuevo agrega una fila al histórico.

## 1. IDENTIFICACIÓN

| Campo | Información |
|---|---|
| Nombre exacto del tablero | GC - Flotillas |
| Tipo de trabajo actual | Censo `Inicial` |
| Correo de quien trabaja/modifica | miguel.b@nebula.com.co |
| Correo de quien solicita/es dueño | edgar.p@nebula.com.co |
| Fecha de inicio | 2026-11-13 |
| Estado actual | Censado — pendiente de validación del dueño (32 pendientes) |
| Avance (Creación) | No aplica (tablero existente) |
| Levantamiento (Creación) | No aplica |
| Versión/referencia | `00_original` |
| CENSO de partida | `20261113T213106-gc-flotillas` (ritual 2.3.8) |
| Censo de cierre | `20261113T213106-gc-flotillas` |
| Última actualización | 2026-12-01 |

## 2. RUTAS

- Este README y el censo: `MCP_POWERBI\02_censo\GC - Flotillas\` (`GC - Flotillas - censo.md`, `GC - Flotillas - cambios.md`, `historial-censos.md`, `revisiones-censo.md`)
- Copia de trabajo: `MCP_POWERBI\01_bi\01_versiones\01_ia\GC - Flotillas\` (se prepara al iniciar una Modificación o Depuración)
- Versión vigente: `MCP_POWERBI\01_bi\01_versiones\00_original\GC - Flotillas\`

## 3. OBJETIVO DEL TRABAJO ACTUAL

Documentar el tablero tal como está (censo `Inicial`) como fuente de verdad para modificarlo o depurarlo después.

## 4. HISTÓRICO DE TRABAJOS

| Fecha | Tipo de trabajo | Correo quien trabaja/modifica | Correo quien solicita/es dueño | census_id de partida | Versión entregada | Cambio realizado | Decisión | Estado |
|---|---|---|---|---|---|---|---|---|
| 2026-11-13 | Censo Inicial | miguel.b@nebula.com.co | edgar.p@nebula.com.co | No aplica (primer censo) | No aplica: el censo no cambia el tablero (versión censada `00_original`) | Censo completo `20261113T213106-gc-flotillas` (ritual 2.3.8); el diccionario de datos lo incorporó | — | Censado — pendiente de validación del dueño |

## 5. CAMBIOS REALIZADOS

### Solicitud
Censar el tablero (solo lectura; el PBIP no se modificó).

### Cambios ejecutados
1. Ninguno sobre el tablero: el censo solo documenta.

### Cambios no ejecutados
1. Ninguno.

## 6. DECISIONES

| Fecha | Decisión | Correo de quien tomó la decisión | Motivo |
|---|---|---|---|
| — | Sin decisiones registradas aún: se toman en la validación del dueño | — | — |

## 7. VALIDACIONES

- [x] Censo registrado sin errores (`censo.py registrar`).
- [ ] Validación del dueño (edgar.p@nebula.com.co): reglas inferidas y 32 pendientes.

## 8. ALERTAS Y PENDIENTES

| Fecha | Tipo | Descripción | Correo responsable | Estado |
|---|---|---|---|---|
| 2026-12-01 | Validación | El dueño debe validar el censo; hasta entonces Modificación y Depuración quedan bloqueadas | edgar.p@nebula.com.co | Pendiente |
| 2026-12-01 | Ritual | Censo hecho con el ritual 2.3.8 (vigente 2.3.14): sigue válido; repetirlo es opcional y agrega la columna de servidor o archivo, la fila de datos personales y los vacíos de filtros de carga | miguel.b@nebula.com.co | Opcional |

## 9. CIERRE

| Campo | Información |
|---|---|
| Fecha de cierre | — |
| Correo de quien trabaja/modifica | miguel.b@nebula.com.co |
| Estado final | Pendiente de validación del dueño |
| Validación final | No |
| Pendientes | 32 pendientes de validación |

## 10. CONTINUIDAD

Cuando vuelva a trabajarse:
1. no crear otro README;
2. actualizar el correo de quien trabaja/modifica;
3. conservar el correo de quien solicita/es dueño;
4. agregar una nueva intervención al histórico;
5. documentar cambios, decisiones, validaciones y pendientes.
