# V11.2 — Construcción desde cero con el servidor de Power BI

Fecha: 2026-12-01. Base: V11.1 (2026-11-20).

## Decisiones del equipo

| # | Tema | Decisión |
|---:|---|---|
| E13 | Plantillas | Kiro y Claude arman el tablero **desde cero**, sin plantillas ni copias de otro PBIP |
| E14 | Tema | Se usa el tema definido (V10.2: `good` `#4B8435`, `bad` `#B53737`), escrito desde cero |
| E15 | Herramientas | Licencia del servidor `powerbi-modeling` aceptada (2026-12-01, guardada por usuario de Windows); servidor `microsoft-learn` agregado también a Claude Code |

## Evidencia: ensayo `01_kiro\Ensayo MCP`

1. Modelo hecho con el servidor sin conexión: tabla de práctica `Sim_Ensayo` (#table de 3 filas) y medida
   `Total Valor`. Se exportó a TMDL.
2. Reporte escrito a mano por la IA (`.pbip`, `.platform`, `definition.pbir`, `report.json` con `themeCollection` vacío,
   una página de 1280 × 720). Los 9 archivos se validaron contra el esquema oficial.
3. El analista abrió, actualizó, agregó una tarjeta y guardó **sin errores**.
4. Hallazgos:
   - el servidor pone `en-US` si no se le indica el idioma;
   - Desktop, al guardar, normaliza los archivos (LF, `report` 3.4.0, anotaciones, `.pbi\`);
   - la tarjeta armada a mano tomó la columna sumada automáticamente en vez de la medida (de ahí la regla 19 §3.3).

## Cambios (control de reglas, `13_control_evolucion_reglas.md`)

| Archivo / regla | Clasificación | Cambio |
|---|---|---|
| `00_Base_Compartida/19_construccion_con_mcp.md` | NUEVA | Reparto IA/servidor/analista, formas A (archivos, Desktop cerrado) y B (tablero abierto, solo consulta), pasos del modelo, archivos mínimos PBIR y versiones de esquema, solo medidas, revisión previa, prohibiciones |
| `03_creacion.md` §6 «Tema: partir de `Tema_1_BI_Nebula`» | REEMPLAZADA | Tema Nebula escrito desde cero (regla 20, en construcción) |
| `03_creacion.md` §7 y §9 | MODIFICADA | Herramienta → regla 19; pruebas de esquema y de medidas |
| `README.md` (Creación) | MODIFICADA | V11.2; regla 19 en el orden de lectura; bloqueos «sin plantillas» y «Desktop cerrado» |
| `flujo_operativo.md` | MODIFICADA | Fases 4–6 con el servidor, el reporte PBIR y la validación; punto «Construcción (19)» |
| `checklist_integral.md` | MODIFICADA | Controles del modelo (es-CO, 1606, sin resumen automático), tema desde cero, medidas, esquema, IDs, Desktop cerrado |
| `kiro/steering/disparadores-creacion.md` (+ copia en `.kiro/steering/`) | MODIFICADA | Construcción desde cero y Desktop cerrado |
| `01_rutas_y_censo.md` | MODIFICADA | Reglas 17, 18 y 19 en el árbol |
| `CLAUDE.md` | MODIFICADA | Línea de construcción desde cero |
| `.mcp.json` | MODIFICADA | Servidor `microsoft-learn` |

Reglas conservadas: todas las de V11.1.

## Pendiente (siguientes pasos)

- Paso 4: regla 20, cómo se escribe cada pieza (encabezado, segmentación, tarjeta, gráficos, tema, logo).
- Paso 5: programa de revisión del reporte (esquema, campos, encabezado, estilos, secretos).
- Paso 6: ajuste final del flujo con lo anterior. Paso 7: prueba real con «Cotizaciones».
