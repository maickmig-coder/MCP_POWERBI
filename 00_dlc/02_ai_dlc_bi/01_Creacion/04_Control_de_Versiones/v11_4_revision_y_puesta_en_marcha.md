# V11.4 — Revisión automática, fechas automáticas apagadas y puesta en marcha

Fecha: 2026-12-01. Base: V11.3 (piezas y programa que arma el reporte).

## Decisiones del equipo

| # | Tema | Decisión |
|---:|---|---|
| E25 | Fecha y hora automáticas | Apagada en todo modelo nuevo: crea tablas de fecha ocultas que saturan el BI; el `Calendario` estándar las reemplaza |
| E26 | Revisión automática | Programa que revisa el tablero antes de entregarlo; con un error no se entrega |
| E27 | Documentación | README del proyecto, `CLAUDE.md`, README de Creación y guías de Kiro al día, para empezar en una cuenta empresarial en la nube con todo el contexto |

## Evidencia

- El ensayo, guardado en Power BI con la opción encendida, quedó con `LocalDateTable_…` y `DateTableTemplate_…` y una
  relación oculta desde `Fecha De Actualización`. Se borraron con el servidor (primero la relación, después cada
  tabla) y se apagó la opción.
- `revisar_tablero.py`:
  - sobre el ensayo: 0 errores; los avisos son por la guardada en Power BI (versiones de esquema no publicadas y
    reporte distinto al construido);
  - sobre una copia dañada a propósito: 5 de 5 errores detectados (opción encendida, campo inexistente, suma
    automática, ancho del título, contraseña en la consulta); resultado «NO SE ENTREGA».

## Cambios (control de reglas, `13_control_evolucion_reglas.md`)

| Archivo / regla | Clasificación | Cambio |
|---|---|---|
| `00_Base_Compartida/21_revision_automatica.md` | NUEVA | Qué revisa, errores y avisos, cómo se ejecuta |
| `01_Creacion/scripts/revisar_tablero.py` y `requirements.txt` | NUEVA | Programa de revisión; dependencia `jsonschema` |
| `19_construccion_con_mcp.md` | MODIFICADA (1.2) | Apagar «Fecha y hora automáticas»; cómo borrar las tablas ocultas; §4.3 apunta a la regla 21 |
| `03_creacion.md` §9, `flujo_operativo.md` fase 6, `checklist_integral.md` D y F | MODIFICADAS | Revisión automática y opción apagada |
| `kiro/steering/disparadores-creacion.md` (+ copia en `.kiro`) | MODIFICADA | V11.4, menú 6 y DC-06 «revisa tablero», pasos de construcción |
| `01_Creacion/README.md` | REESCRITA (V11.4) | Forma de trabajar, resumen de construcción, programas, requisitos de un equipo o cuenta nueva, estado actual |
| `CLAUDE.md` | MODIFICADA | Preguntar antes de modificar; commits en rama aparte; reglas V11.4; sección 5 «Puesta en marcha» y estado |
| `README.md` (proyecto) | MODIFICADA | `.mcp.json`, scripts de Creación, Creación desde cero, cómo empezar en un equipo nuevo |
| `01_rutas_y_censo.md` | MODIFICADA | Regla 21 y `revisar_tablero.py` en el árbol |

Reglas conservadas: todas las de V11.3.
