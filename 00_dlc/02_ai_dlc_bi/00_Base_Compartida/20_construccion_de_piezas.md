# 20. CONSTRUCCIÓN DE CADA PIEZA DEL TABLERO

Versión: 1.0 (2026-12-01). Aplica a Creación y a lo nuevo que agregue Modificación.
Evidencia: ensayo «Ensayo MCP» (borrado; se conserva en el historial de git, commit `07bf5e5`) (2026-12-01). Dos páginas armadas desde cero con este procedimiento abrieron
y actualizaron sin errores, y el equipo aprobó cómo se veían.

Esta regla dice **cómo se arma cada pieza** del tablero. Las medidas están en `17_diccionario_formatos.md`, los colores
en `02_diseno_corporativo.md` y el reparto IA / servidor / analista en `19_construccion_con_mcp.md`. Kiro y Claude
usan el **mismo programa**, `01_Creacion/scripts/construir_reporte.py`, para que el resultado sea idéntico.

---

## 1. Cómo se arma un tablero (orden)

1. **Modelo** con el servidor de Power BI (regla 19 §3): tablas de la fuente (o de simulación), medidas aprobadas,
   `Fecha De Actualización` con su medida (17 §2.3) y `Calendario` estándar (sección 3).
2. **Descripción del tablero:** la IA escribe `[Nombre exacto BI] - especificacion.json` en la raíz de
   `01_ia\[Nombre exacto BI]\`, con lo aprobado en el levantamiento (sección 2).
3. **Reporte:** con el tablero **cerrado** en Power BI, la IA ejecuta (desde la raíz `MCP_POWERBI`):
   `python 00_dlc/02_ai_dlc_bi/01_Creacion/scripts/construir_reporte.py construir --bi "01_bi/01_versiones/01_ia/[Nombre exacto BI]"`
4. **Revisión del analista:** abre, actualiza y revisa **sin guardar** (regla 19 §2). Los ajustes se piden a la IA,
   que los pasa a la descripción y vuelve a construir (paso 3). **No se arreglan a mano en Power BI**: el programa se
   detiene si encuentra cambios que no vienen de la descripción, para no borrarlos. El analista guarda una sola vez,
   en la revisión final, después de la última construcción.

Qué hace el programa:
- verifica que cada campo y medida exista en el modelo y que los gráficos usen medidas;
- calcula todas las posiciones (título, separador, fecha, filtros, KPI, botones, gráficos);
- escribe el tema Nebula, el logo y todas las páginas en los archivos del reporte;
- deja `[Nombre exacto BI] - construccion.json` con la huella del reporte construido.

Códigos de salida (internos): 0 listo · 2 error en la descripción o en el modelo (el mensaje dice cuál) ·
3 el tablero está abierto en Power BI · 4 el reporte tiene cambios hechos fuera de la descripción.
`--forzar` reconstruye aunque haya cambios fuera; solo con aprobación del analista, porque esos cambios se pierden.

## 2. Descripción del tablero (`[BI] - especificacion.json`)

```json
{
  "tablero": "Cotizaciones",
  "fecha_actualizacion": "Fecha De Actualización[Última Actualización]",
  "paginas": [
    {
      "nombre": "General",
      "titulo": "Cotizaciones",
      "segmentaciones": [
        { "campo": "Cotizaciones[Centro]", "titulo": "Centro", "valor_mas_largo": 16 }
      ],
      "kpis": [
        { "medida": "Cotizaciones[Total Cotizaciones]", "titulo": "Cotizaciones", "color": "neutro" }
      ],
      "botones": [ { "texto": "Detalle", "pagina": "Detalle", "variante": "menu" } ],
      "graficos": [
        { "tipo": "lineas", "titulo": "Cotizaciones por mes", "categoria": "Calendario[Mes Año]",
          "medidas": ["Cotizaciones[Total Cotizaciones]"], "fila": 1, "columna": 1 }
      ]
    }
  ]
}
```

| Parte | Reglas |
|---|---|
| Campos | Siempre `Tabla[Columna]` o `Tabla[Medida]`, con el nombre exacto del modelo |
| `titulo` de la página | Texto del encabezado; si falta, se usa `nombre` |
| `segmentaciones` | Las que aprobó el analista, en el orden de la jerarquía (diseño 4.2). **El filtro de fecha no se escribe aquí**: el programa lo pone siempre primero (17 §4.2), en jerarquía o, con `"filtro_fecha": "separado"` en la raíz de la especificación, como Año, Mes y Día aparte. `valor_mas_largo` se mide con el tablero abierto (regla 19 §5); si no se conoce, se omite y se usa la guía |
| `kpis` | Hasta 6; `color`: `neutro`, `informativo`, `positivo` o `negativo` (diseño 4.6) |
| `botones` | Hasta 3; `pagina` debe existir en la descripción; `variante`: `menu`, `primario` o `texto` |
| `graficos` | `tipo`: `lineas`, `barras`, `columnas`, `circular`, `anillo`, `tabla`, `matriz`. `fila` 1–2, `columna` 1–3, `columnas` 1–3 (ancho). Tabla: `columnas_tabla`; matriz: `filas_matriz` y `columnas_matriz`; opcional `serie` |

Cada KPI y gráfico responde a una pregunta aprobada del levantamiento (`18_kpis_y_graficos.md`).

## 3. Tabla `Calendario` estándar

Todo tablero nuevo la lleva. La arma el servidor de Power BI como **tabla calculada**:

```dax
VAR _Inicio = DATE ( YEAR ( MIN ( Hechos[Fecha] ) ), 1, 1 )
VAR _Fin = DATE ( YEAR ( MAX ( Hechos[Fecha] ) ), 12, 31 )
RETURN
    ADDCOLUMNS (
        CALENDAR ( _Inicio, _Fin ),
        "Año", YEAR ( [Date] ),
        "Número Mes", MONTH ( [Date] ),
        "Mes", VAR _m = FORMAT ( [Date], "MMMM" ) RETURN UPPER ( LEFT ( _m, 1 ) ) & MID ( _m, 2, 20 ),
        "Día", DAY ( [Date] ),
        "Mes Año", VAR _m = FORMAT ( [Date], "MMMM" ) RETURN UPPER ( LEFT ( _m, 1 ) ) & MID ( _m, 2, 20 ) & " " & YEAR ( [Date] ),
        "Orden Mes Año", YEAR ( [Date] ) * 100 + MONTH ( [Date] )
    )
```

| Columna | Origen | Tipo | Formato / orden | Visible |
|---|---|---|---|---|
| Fecha | `[Date]` | Fecha | `dd/MM/yyyy` | Sí |
| Año | `[Año]` | Entero | `0` | Sí |
| Número Mes | `[Número Mes]` | Entero | `0` | No |
| Mes | `[Mes]` | Texto | «Enero»; ordenada por `Número Mes` | Sí |
| Día | `[Día]` | Entero | `0` | Sí |
| Orden Mes Año | `[Orden Mes Año]` | Entero | `0` | No |
| Mes Año | `[Mes Año]` | Texto | «Enero 2026»; ordenada por `Orden Mes Año` | Sí |

- `Hechos[Fecha]` es la columna de fecha principal de la tabla de hechos del tablero (se registra en el levantamiento).
- Relación: `Hechos[Fecha]` (muchos) → `Calendario[Fecha]` (uno), un solo sentido. Marcar como tabla de fechas.
- Cubre los años completos de los datos: el filtro muestra todos los meses de esos años; los gráficos solo los meses
  con datos.
- **Con el servidor sin Power BI abierto** (regla 19 §3): crear la tabla con la fórmula, después **declarar cada
  columna** con su origen entre corchetes (el servidor no puede calcularlas solo), poner los órdenes, la relación y
  la marca de tabla de fechas. El servidor **no deja borrar** una columna de una tabla calculada: para quitar una, se
  borra la tabla y se vuelve a crear completa.

## 4. Piezas

| Pieza | Tipo en Power BI | Medidas y formato |
|---|---|---|
| Fondo del encabezado | Forma rectángulo | 17 §2 |
| Título | Cuadro de texto | 17 §2.1 |
| Separador | Forma rectángulo de 2 px | 17 §2 (no la «línea» girada) |
| Última actualización | Tarjeta con la medida `Última Actualización` + rectángulo de 1 px debajo de la etiqueta | 17 §2.3 (estilo A) |
| Logo | Imagen registrada en el reporte, escala «Ajustar» | 17 §2.2 |
| Filtro de fecha | Segmentación desplegable en jerarquía Año → Mes → Día, abierta hasta el mes | 17 §4.2 |
| Otros filtros | Segmentación desplegable oscura | 17 §4 |
| KPI | Tarjeta con una medida, nombre arriba | 17 §5 |
| Botón | Botón en blanco con navegación a otra página | 17 §3, diseño 4.3 |
| Líneas | Gráfico de líneas, eje `Calendario[Mes Año]` | 17 §6, regla 18 |
| Barras / columnas | Barras agrupadas ordenadas de mayor a menor | 17 §6, regla 18 |
| Circular / anillo | Con categoría y porcentaje del total, sin leyenda | 17 §6, regla 18 |
| Tabla / matriz | Encabezado azul claro, totales | 17 §6, diseño 4.13 |

## 5. Tema Nebula (escrito desde cero)

El programa escribe `Tema_1_BI_Nebula.json` con el diseño V10.2 y lo registra en el reporte. No se copia el tema de
ningún tablero.
- `dataColors`: `#1A73E8`, `#8943A7`, `#AE0A33`, `#028AB0`, `#E06806` y las posiciones 6–8 repitiendo 1–3 (diseño 4.8;
  4.17-2 sigue pendiente).
- `good` `#4B8435`, `bad` `#B53737` (tono 700); `foreground` `#323131`; `background` `#FFFFFF`;
  `backgroundLight` `#F6F6F5`; `tableAccent` `#B8D4F8`; letra Segoe UI; fondo de página `#F6F6F5`.

## 6. Lo que se comprobó en el ensayo

| Se probó | Resultado |
|---|---|
| Tema propio registrado sin tema base | Se aplica (barras y líneas en `#1A73E8`) |
| Separador «línea» girada | Se veía grueso y con un bloque gris → se usa rectángulo de 2 px |
| Título a 17 px por carácter | Se cortaba → 20 px por carácter + 20 |
| Formato de hora `tt` | Mostraba «tt» → `AM/PM` |
| Filtros a 7 × L + 40 | La lista desplegada se cortaba → 8 × L + 65 (+16 por nivel) |
| Logo 160 × 36 en 120 × 22 | Pequeño y borroso → archivo 320 × 71 en 121 × 29 con «Ajustar» |
| Días solo en el mes actual | Mostraba «(En blanco)» bajo cada mes → se descartó |
| Filtro de fecha abierto hasta el mes | Funciona |
| Eje de tiempo con la fecha suelta | Se cortaba → `Calendario[Mes Año]` |
