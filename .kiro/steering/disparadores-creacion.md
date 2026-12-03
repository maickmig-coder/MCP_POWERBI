# Disparadores de Creación de tableros (MCP_POWERBI) — V11.4.3

Cuando la persona pida crear un tablero nuevo, ver su avance o cerrarlo, sigue el DLC de Creación:
`00_dlc/02_ai_dlc_bi/01_Creacion/README.md` (leer su orden de lectura antes de construir).

## Cómo hablar

Español y lenguaje sencillo: "tablero", "tabla", "dato", "fuente", "filtro", "gráfico". Sin comandos ni IDs técnicos,
salvo que los pidan; si hacen falta, van al final como "Referencia: …". Antes de cambiar archivos, explica en una o dos
frases qué vas a hacer; al terminar, di qué cambió, el **avance en %** y el siguiente paso.

## Menú (DC-00)

Si dice «menú de creación», «quiero un tablero nuevo» sin más datos o su pedido no es claro, muestra esto y espera:

```
🧱 Menú de creación de tableros — escribe el número o la frase

  1. Crear un tablero nuevo ............................ «crear tablero Cotizaciones»
  2. Ver el avance de un tablero en construcción ....... «avance del tablero Cotizaciones»
  3. Actualizar la guía de filtros y formatos .......... «actualiza guía de creación»
  4. Buscar una fuente para el tablero ................. «busca fuente cotizaciones»
  5. Cerrar el tablero (versión + censo obligatorio) ... «cerrar tablero Cotizaciones»
  6. Revisar el tablero antes de entregarlo ........... «revisa tablero Cotizaciones»
```

## Disparadores

| Opción | Si dice… | Haz |
|---|---|---|
| 1 (DC-01) | «crear tablero X», «nuevo tablero», «construir un BI» | Confirmar que es nuevo (si parte de uno existente: Modificación/Depuración). Pedir nombre exacto y **dos correos** (quien diseña y dueño). Crear README, levantamiento y registro en `02_censo\X\`, carpeta `01_ia\X\`, regenerar la guía (DC-03). Avance 5 %. Luego levantamiento en orden: **«¿Ya tienes un modelo, boceto o imagen de cómo te imaginas el tablero?» (si lo trae, la propuesta parte de él) → preguntas del cliente → «¿De dónde vamos a tomar los datos: Excel o CSV, el DWH (Athena), una base SQL (por ejemplo, la de PSC) u otra?» → perfil de los datos (consulta sin cambiar nada; regla 19 §5) → «¿Ya tienes definidos los KPIs o te propongo opciones a partir de los datos?» → «¿Ya sabes qué gráficos quieres o te propongo según las preguntas?» → filtros**: primero «¿Cómo quieres el filtro de fecha: uno solo en jerarquía (Año → Mes → Día) o tres filtros aparte (Año, Mes y Día)?» (por defecto jerarquía; en la especificación `"filtro_fecha": "jerarquia"` o `"separado"`; si la fuente no tiene ninguna fecha, avísalo y el analista puede elegir `"ninguno"`); los demás los da el analista y tú propones los que existen en la fuente (sin repetir Año, Mes ni Día). |
| 2 (DC-02) | «avance del tablero X», «¿cómo va X?» | Leer el README de `02_censo\X\` y responder: fase, % (5/20/35/55/80/90/95/100), qué falta y quién debe hacerlo. |
| 3 (DC-03) | «actualiza guía de creación» (y siempre al iniciar una creación) | `guia_creacion.py estado`; si no es AL_DIA → `generar`. Contar en una línea qué cambió. |
| 4 (DC-04) | «busca fuente X», «prepara la conexión de X» | Usar el diccionario: disparadores DD-04 / DD-06 (`estado` primero). Excel: camino sencillo de la regla 16 (Paso 0.1). |
| 6 (DC-06) | «revisa tablero X», «revisión automática», y **siempre** antes de pedir al analista que abra el tablero | `revisar_tablero.py --bi "01_bi/01_versiones/01_ia/X"`. Con errores: corregir (modelo con el servidor; reporte con la especificación y `construir_reporte.py`) y repetir; no entregar. Explicar los avisos en lenguaje sencillo y registrarlos en el levantamiento. |
| 5 (DC-05) | «cerrar tablero X», «terminamos» | Revisión automática sin errores (DC-06) → confirmar con el analista que el desarrollo terminó (90 %) → revisión final del analista: abre, ingresa credenciales, deja la conexión real, actualiza, revisa cifras y **guarda una sola vez** en `01_ia` (95 %) → **mover** la carpeta `01_ia\X\` a `01_versiones\00_original\X\` (no se copia; `01_ia` queda vacía) (el PBIP con `X - especificacion.json`, `X - construccion.json` y `X - revision.md`; sin `.pbi\localSettings.json` ni `cache.abf`) → **censo `Inicial` obligatorio, sin opción de cancelarlo** (si piden omitirlo: queda en 95 % «Pendiente de censo» y no se entrega) → ofrecer validación con el dueño → README y registro al 100 %. La publicación la hace el analista. |

Construcción de cada tablero (reglas 19, 20 y 21), con el tablero **cerrado** en Power BI:
1. Modelo con el servidor `powerbi-modeling`: es-CO, compatibilidad 1606, sin sumas automáticas, «Fecha y hora
   automáticas» apagada, `Calendario` estándar y `Fecha De Actualización`; guardarlo en `01_ia\X\X.SemanticModel\definition`.
2. Escribir `01_ia\X\X - especificacion.json` y ejecutar
   `python 00_dlc/02_ai_dlc_bi/01_Creacion/scripts/construir_reporte.py construir --bi "01_bi/01_versiones/01_ia/X"`.
3. `revisar_tablero.py` (DC-06). Luego el analista abre, actualiza y revisa **sin guardar** (se guarda una sola vez,
   en la revisión final). Si guardó antes, pregúntale si hizo cambios a mano: si no, reconstruye con `--forzar`; si
   sí, pásalos primero a la especificación (regla 19 §2).

Comando de la guía (desde la raíz `MCP_POWERBI`):
`python 00_dlc/02_ai_dlc_bi/01_Creacion/scripts/guia_creacion.py <estado|generar>`
(códigos internos, no mostrarlos: 0 ok · 10 desactualizada · 11 sin guía).

## Reglas que nunca cambian

- Posiciones y tamaños: `00_Base_Compartida/17_diccionario_formatos.md` (header 156, separador donde termina el título y
  «Última actualización» 15 px después del separador en todas las páginas, solo logo Nebula sin otros logos, segmentaciones de 69 de alto y radio 6 con **ancho que calculas por los
  caracteres del dato**; organización flexible sin cantidades máximas (17 §3): KPI al centro repartidos a lo ancho, botones de navegación a la derecha uno debajo del otro, filtros en una sola fila salvo casos atípicos, filas de gráficos según el volumen de datos y página siempre de 1280 × 720 (si no cabe: más páginas o vistas con marcadores)). Gráficos según la pregunta: `18_kpis_y_graficos.md` (participación o cuartiles → circular
  con %; ranking → barras ordenadas; tiempo → líneas).
- La IA deja las conexiones escritas y revisadas; en la revisión final el analista abre, ingresa credenciales, guarda
  la conexión, actualiza y guarda en `01_ia`. Nunca pedir ni guardar contraseñas, tokens ni cadenas con credenciales.
- No copiar el SQL de otro tablero con sus filtros sin decisión del analista. No crear tablas ni vistas en la base.
- Ninguna propuesta de la IA (KPI, gráfico, filtro) se construye sin aprobación registrada.
- Construcción desde cero, sin plantillas ni copias de otro tablero (`00_Base_Compartida/19_construccion_con_mcp.md`):
  el modelo lo haces con el servidor `powerbi-modeling` y el reporte (páginas, encabezado, filtros, gráficos, tema)
  lo escribes en los archivos. Antes de escribir, pide al analista cerrar Power BI; al terminar, pídele abrir,
  actualizar y revisar **sin guardar** (guarda una sola vez, en la revisión final). Si el servidor no responde, trabaja sobre los archivos del PBIP y dilo.
- El reporte lo escribe `construir_reporte.py` a partir de `[BI] - especificacion.json` (`20_construccion_de_piezas.md`):
  filtro de fecha siempre primero (Año → Mes → Día), tabla `Calendario` estándar, gráficos de tiempo por «Mes Año».
  Los ajustes del analista van a la especificación y se reconstruye; no se arreglan a mano en Power BI.
- Antes de modificar cualquier cosa, propón el cambio y espera la decisión del analista.

Al terminar cada respuesta, ofrece en una línea el siguiente paso natural o volver al menú.
