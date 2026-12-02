# V11.3 — Cada pieza del tablero y programa que arma el reporte

Fecha: 2026-12-01. Base: V11.2 (construcción desde cero con el servidor de Power BI).

## Decisiones del equipo (con el ensayo `01_kiro\Ensayo MCP` a la vista)

| # | Tema | Decisión |
|---:|---|---|
| E16 | Forma de trabajo | Para todo lo que se vaya a modificar, la IA pregunta y el analista decide |
| E17 | Última actualización | Estilo A: etiqueta, línea delgada debajo y fecha centrada. El encabezado de los tableros del equipo es solo referencia visual: el estilo queda escrito y no depende de ningún tablero ni versión guardada |
| E18 | Fechas en gráficos | «Enero 2026» (`Calendario[Mes Año]`) |
| E19 | Filtro de fecha | Siempre, primero, en jerarquía Año → Mes → Día en todos los meses, abierto hasta el mes. Se probó «días solo en el mes actual» y se descartó porque dejaba «(En blanco)» |
| E20 | Nombre del mes en el filtro | Completo: «Enero», «Febrero» |
| E21 | Ancho de filtros | 8 × L + 65, +16 por nivel extra de jerarquía; con muchos filtros se angosta el más ancho y, si no caben o son más de 8, se pregunta |
| E22 | Logo | Solo Nebula, 121 × 29 (medida de GC - Flotillas), escala «Ajustar»; archivo oficial de alta resolución (320 × 71) |
| E23 | Zoom | No se guarda en el archivo; la página va en «Ajustar a la página» como los tableros censados |
| E24 | Separador de miles | Se deja como lo muestra Power BI (depende del equipo y del navegador) |

## Correcciones por evidencia del ensayo

| Antes | Problema visto | Ahora |
|---|---|---|
| Título 17 px por carácter | Se cortaba («Ensayo» sin «MCP») | 20 px por carácter + 20 |
| Separador «línea» girada de 10 | Grueso y con bloque gris | Rectángulo blanco de 2 |
| Formato de hora `tt` | Mostraba «tt» | `AM/PM` |
| Tarjeta de fecha con el mínimo de la columna | Choca con el bloqueo de sumas automáticas | Medida `Última Actualización` |
| Eje de tiempo con la fecha suelta | Etiquetas cortadas | `Calendario[Mes Año]` |
| 6 KPI de 215 | No caben en x 14–1130 | Con 6, ancho 178 |
| Esquemas 3.4.0 / 2.15.0 | Microsoft no los publica: no se pueden validar | 3.3.0 / 2.13.0 (Desktop los sube al guardar) |
| Cualquier Power BI abierto detenía el programa | Bloqueaba aunque el abierto fuera otro tablero | Solo se detiene si está abierto ese tablero |

## Cambios (control de reglas, `13_control_evolucion_reglas.md`)

| Archivo / regla | Clasificación | Cambio |
|---|---|---|
| `00_Base_Compartida/20_construccion_de_piezas.md` | NUEVA | Orden de armado, descripción del tablero, Calendario estándar, piezas, tema, lo comprobado |
| `01_Creacion/scripts/construir_reporte.py` | NUEVA | Programa que arma el reporte desde cero (Kiro y Claude) |
| `17_diccionario_formatos.md` | MODIFICADA (1.1) | Título, separador, fecha estilo A, logo, KPI, ancho de filtros, filtro de fecha, gráficos de tiempo, zoom |
| `19_construccion_con_mcp.md` | MODIFICADA (1.1) | Versiones de esquema publicadas, tablas calculadas, detección del tablero abierto, uso del programa |
| `02_diseno_corporativo.md` 4.15 «reutilizar `Tema_1_BI_Nebula` como punto de partida» | REEMPLAZADA | Tema escrito desde cero |
| `02_diseno_corporativo.md` logo y 4.2 | MODIFICADA | Medida del logo; filtro de fecha siempre primero |
| `00_fuentes/Logo_Nebula.png` | MODIFICADA | Alta resolución 320 × 71; el anterior queda como `Logo_Nebula_160x36_anterior.png` |
| `03_creacion.md`, `README.md`, `flujo_operativo.md`, `checklist_integral.md`, disparadores (+ copia en `.kiro`), `01_rutas_y_censo.md`, `CLAUDE.md` | MODIFICADAS | Regla 20, programa, Calendario, filtro de fecha, preguntar antes de modificar |

Reglas conservadas: todas las de V11.2.

## Validaciones

- Ensayo reconstruido varias veces; 39 archivos validados contra el esquema oficial en cada construcción.
- El analista abrió y actualizó en Power BI Desktop: encabezado, filtros, KPI, gráficos, tabla, matriz, navegación y
  filtro de fecha revisados y aprobados («quedó perfecto»).
- Pendiente: el programa de revisión automática (paso 5) y la prueba real con «Cotizaciones» (paso 7).
