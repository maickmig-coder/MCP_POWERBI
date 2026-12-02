# 09. REGISTRO DE ERRORES Y LECCIONES APRENDIDAS

Toda nueva incidencia relevante debe convertirse en conocimiento reutilizable.

Formato:

## Error
¿Qué ocurrió?

## Causa
¿Por qué ocurrió?

## Impacto
¿Qué afectó?

## Solución
¿Qué se hizo?

## Regla preventiva
¿Qué debe hacer el AI-DLC para evitar que vuelva a ocurrir?

## Validación automática
¿Cómo puede detectarse antes de entregar?

## Incorporación
- Versión:
- Fecha:
- Documento/regla actualizada:

---

# Lecciones registradas

## Lección: optimizar antes de cargar (Depuración)
- **Caso:** un BI cargaba aproximadamente 20 millones de filas y unas 60 columnas. La optimización SQL y la eliminación de columnas no utilizadas redujeron el volumen a aproximadamente 1,3 millones de filas.
- **Causa/oportunidad:** datos y columnas innecesarios llegaban al modelo antes de ser descartados.
- **Impacto observado en el caso:** menor volumen de datos procesados/cargados. No generalizar la cifra como garantía de rendimiento.
- **Regla preventiva:** revisar filtros, columnas seleccionadas, joins y transformaciones en origen/consulta antes de cargar; validar semántica, granularidad y resultados.
- **Validación:** comparar filas, columnas, resultados de negocio, tiempo de refresh y tamaño del modelo antes/después cuando se pueda medir.

## Lección: una coincidencia textual no demuestra que un visual esté roto (V9.5, Depuración)
- **Caso observado:** durante una depuración de `GC - Flotillas` desapareció el visual `Participación por convenio (unidades año)` de `Dashboard_Convenios`, aunque era un visual válido según la información funcional disponible.
- **Causa técnica más respaldada:** se utilizó una búsqueda textual amplia sobre el contenido completo de `visual.json` para seleccionar carpetas y después se eliminó recursivamente la carpeta del visual. Esa condición podía coincidir con referencias secundarias o residuales, no solo con campos activos inválidos.
- **Límite de evidencia:** no se confirma que el título duplicado fuera la causa; la causa exacta por visual requiere comparar el PBIP original, el JSON original y la lista exacta de rutas seleccionadas.
- **Impacto:** eliminación accidental de un visual válido y pérdida de integridad funcional aunque las validaciones estáticas pudieran pasar.
- **Solución preventiva:** inventario por ID, análisis semántico de la referencia, lista positiva de objetos aprobados y comparación antes/después por página e ID. Restaurar/revertir si desaparece un objeto no aprobado.
- **Validación automática:** detectar diferencias de inventario; bloquear cierre si un ID desaparece sin acción aprobada; comprobar que el número de objetos eliminados coincide con la lista aprobada; validar JSON/codificación y separar controles técnicos de funcionales.

## Lección: un censo de una versión anterior no describe el tablero final (2026-11-12)
- **Caso:** la copia de trabajo `01_kiro` (hoy `01_ia`) se ordenaba después de `00_original` y el censo la tomaba como «versión más reciente sin censar»; por el contrario, un tablero cambiado y guardado sin censar podía seguir usándose con su censo viejo.
- **Regla preventiva:** `01_ia` no es una versión; Modificación y Depuración solo parten de un censo que `censo.py vigencia` declare VIGENTE y APTO; cada versión entregada se guarda como versión nueva y se censa antes de cerrar. El diccionario marca los censos que no describen el tablero final.
- **Validación automática:** `censo.py vigencia` (versión y huella del PBIP); `censo.py borrador` bloquea censar `01_ia`; `diccionario.py` avisa «NO describe el tablero final».

## Lección: lo que enseñó el tablero de ensayo armado desde cero (Creación, 2026-12-01)
Ensayo «Ensayo MCP» (datos escritos a mano), armado con el servidor de Power BI y `construir_reporte.py` y revisado por el equipo en Power BI Desktop. Detalle en `20_construccion_de_piezas.md` §6.

| Caso | Causa | Regla preventiva | Validación automática |
|---|---|---|---|
| Título cortado («Ensayo» sin «MCP») | Se calcularon 17 px por carácter a 24 pt negrilla | 20 px por carácter + 20 (17 §2.1) | `revisar_tablero.py` revisa el ancho del título |
| Separador grueso y con un bloque gris | La forma «línea» girada se dibuja mal en un espacio angosto | Rectángulo blanco de 2 px (17 §2) | `revisar_tablero.py` revisa el separador |
| La hora mostraba «tt» al final | Power BI no entiende `tt` en sus formatos | Formato `dd/MM/yyyy hh:mm:ss AM/PM` (17 §2.3) | `revisar_tablero.py` revisa el formato de la medida |
| Una tarjeta tomó la columna sumada automáticamente en vez de la medida | El modelo permitía sumas automáticas | Columnas numéricas sin resumen y `discourageImplicitMeasures` (19 §3.3) | `revisar_tablero.py` marca error ante cualquier suma automática |
| Aparecieron tablas de fecha ocultas al guardar | «Fecha y hora automáticas» estaba encendida | Apagarla en todo modelo nuevo (19 §3.1) | `revisar_tablero.py` revisa la opción y las tablas ocultas |
| El servidor no calculó las columnas del Calendario ni dejó borrar una | Sin Power BI abierto, el servidor no evalúa tablas calculadas | Declarar cada columna; para quitar una, borrar y crear de nuevo la tabla (19 §3.1) | — |
| «(En blanco)» bajo cada mes del filtro de fecha | Días solo en el mes actual dejaban niveles vacíos | Jerarquía con días en todos los meses, abierta hasta el mes (17 §4.2) | `revisar_tablero.py` revisa el filtro de fecha |
| Archivos sin poder validarse contra el esquema | Power BI escribe versiones de esquema que Microsoft aún no publica | La IA escribe con las últimas versiones publicadas (19 §4.2) | Aviso «No verificado» en `revisar_tablero.py` |
| Después de que el analista guardó, el programa ya no podía aplicar ajustes | Al guardar, Power BI reescribe los archivos del reporte | El analista revisa sin guardar y guarda una sola vez, en la revisión final (19 §2) | `construir_reporte.py` se detiene ante cambios que no vienen de la especificación |
