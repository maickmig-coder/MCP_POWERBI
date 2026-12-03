# 21. REVISIÓN AUTOMÁTICA ANTES DE ENTREGAR EL TABLERO

Versión: 1.2 (2026-12-02). Aplica a Creación y a lo nuevo que agregue Modificación.

Antes de pedirle al analista que abra el tablero, la IA (Kiro o Claude) ejecuta la revisión automática. **Con un solo
error, el tablero no se entrega**: se corrige (modelo con el servidor, reporte con la especificación y
`construir_reporte.py`) y se vuelve a revisar. Los avisos se explican al analista y se registran en el levantamiento.

## Cómo se ejecuta

Desde la raíz `MCP_POWERBI` (solo lee el tablero; no cambia nada y no importa si Power BI está abierto):

```bash
python 00_dlc/02_ai_dlc_bi/01_Creacion/scripts/revisar_tablero.py --bi "01_bi/01_versiones/01_ia/[Nombre exacto BI]"
```

Deja el informe en `01_ia\[Nombre exacto BI]\[Nombre exacto BI] - revision.md`.
Códigos de salida (internos): 0 sin errores · 1 hay errores, no se entrega · 2 error de uso.
Requisito: `pip install -r 00_dlc/02_ai_dlc_bi/01_Creacion/scripts/requirements.txt` (paquete `jsonschema`). Los
esquemas de Microsoft se descargan la primera vez y quedan guardados en la carpeta temporal del equipo.

## Qué revisa

| # | Revisión | Error si… | Regla |
|---:|---|---|---|
| 1 | Esquema oficial | Un archivo del reporte no cumple el esquema de Microsoft que declara | 19 §4.2 |
| 2 | Modelo | No está en es-CO, la compatibilidad no es 1606, las sumas automáticas no están bloqueadas, «Fecha y hora automáticas» está encendida o hay tablas `LocalDateTable_…` / `DateTableTemplate_…` | 19 §3 |
| 3 | Calendario y última actualización | Falta el `Calendario` estándar (con «sin filtro de fecha» solo es un aviso) (columnas, marca de tabla de fechas, relación) o la medida `Última Actualización` con formato `AM/PM` | 20 §3, 17 §2.3 |
| 4 | Campos | Un visual usa una tabla, columna o medida que no existe en el modelo | 19 §4.2 |
| 5 | Solo medidas | Un KPI o gráfico usa una suma automática de columna | 19 §3.3 |
| 6 | Encabezado | Fondo, título (ancho por caracteres), separador, «Última actualización» con su línea o logo fuera de lugar | 17 §2 |
| 7 | Filtros | El filtro de fecha no es el primero en la forma elegida en la especificación (jerarquía Año → Mes → Día abierta hasta el mes, o Año, Mes y Día aparte), alguno no tiene alto 69, radio 6 o fondo `#474747` o no está sincronizado con las demás páginas, o las filas de filtros no coinciden con el alto del encabezado (156 + 75 por fila extra) | 17 §2 y §4 |
| 7b | Organización | Una pieza se monta sobre otra o se sale de la página de 1280 × 720 (las vistas ocultas de un mismo lugar y los botones de vista dentro de su gráfico no cuentan como choque); un botón de vista apunta a un marcador que no existe o un marcador nombra piezas de otra página. **No se revisan cantidades** (filtros, KPI, botones o gráficos): la organización es flexible | 17 §3 |
| 8 | Contraseñas y tokens | Aparece algo como `password=`, `pwd=`, `token=`, `secret=` o `api_key=` con un valor | Prohibido en el proyecto |
| 9 | Codificación | Un archivo de texto no está en UTF-8 o tiene BOM | 04 |

**Avisos** (no bloquean, se explican al analista):
- un esquema no se pudo verificar: sin conexión, o versión que Microsoft aún no publica (pasa cuando Power BI guardó el
  tablero con su versión más nueva);
- filtros en más de una fila (caso atípico): confirmar con el analista (17 §4.1);
- una ruta de usuario (`C:\Users\…`) en algún archivo: en Excel se usa la ruta acordada (regla 16, Paso 0.1);
- el reporte cambió después de construirlo (se guardó en Power BI o a mano): si los cambios se aceptan, se pasan a la
  especificación y se reconstruye.

## Lo que no reemplaza

La revisión automática no reemplaza la revisión del analista: abrir con datos reales, ingresar credenciales,
actualizar, cuadrar cifras con la fuente de verdad y aprobar (fase 7 del flujo).

## Evidencia

2026-12-01:
- **Ensayo:** 0 errores; los avisos son por la guardada en Power BI.
- **Copia dañada a propósito:** detectó los 5 errores puestos (fechas automáticas encendidas, campo inexistente, suma
  automática, ancho del título y una contraseña en la consulta) y marcó «NO SE ENTREGA».
