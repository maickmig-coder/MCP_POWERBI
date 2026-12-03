# REGLAS DEL PROCESO — CREACIÓN DE BI

## 1. Alcance y clasificación

Aplicar este proceso solo cuando se construya un BI nuevo. Si se parte de un BI existente, una copia funcional o un modelo ya publicado que requiere cambios, detenerse y confirmar si corresponde Modificación o Depuración/Mejora. No usar Creación para evitar el CENSO obligatorio de los otros procesos.

## 2. Inicio

1. Confirmar que es un BI nuevo y su nombre exacto.
2. Pedir únicamente el correo de quien trabaja/diseña y el correo de quien solicita/es dueño. Guardarlos en el README y en el registro central. No pedir nombre, cargo, teléfono ni otros datos personales.
3. Crear `MCP_POWERBI\02_censo\[Nombre exacto BI]\` con su `README.md` y su `[Nombre exacto BI] - levantamiento.md` (plantilla `02_Plantillas/01_levantamiento_creacion.md`); actualizar `02_censo\REGISTRO_CONTROL_TABLEROS.md`.
4. Crear la carpeta de trabajo `MCP_POWERBI\01_bi\01_versiones\01_ia\[Nombre exacto BI]\`. Todo se construye ahí.
5. Actualizar la guía de filtros y formatos (`guia_creacion.py estado`; si no está `AL_DIA`, `generar`).
6. Informar el avance: **5 %** (sección 11).

## 3. Levantamiento: primero las preguntas del cliente

Orden obligatorio (detalle en `../../00_Base_Compartida/18_kpis_y_graficos.md`):

0. **Modelo o boceto del analista:** preguntar «¿Ya tienes un modelo, boceto o imagen de cómo te imaginas el tablero?». Si lo trae, la IA arma la propuesta a partir de él (páginas, KPI, gráficos y filtros), ajustada al diseño corporativo (02 y 17); cada pieza se liga igual a una pregunta del cliente y las diferencias con el boceto se registran. Si no lo trae, el analista da las preguntas que el tablero debe responder y la IA hace la propuesta.
1. **Qué quiere saber el cliente:** decisiones que apoya, preguntas que debe responder (P1, P2…), público, frecuencia de uso y contra qué se compara.
2. **De dónde vienen los datos** (sección 4, Paso 0) y **perfil de los datos**: con datos reales disponibles (Excel desde el inicio; Athena o SQL con el analista abriendo el tablero con la conexión real, sin guardar), la IA consulta sin cambiar nada las filas, el rango de fechas, las columnas con vacíos y los valores distintos de las columnas candidatas a filtro (regla 19 §5). Ninguna propuesta de KPI, gráfico o filtro se hace sin conocer los datos; el perfil se registra en el levantamiento.
3. **KPIs:** preguntar literalmente **«¿Ya tienes definidos los KPIs o quieres que te proponga opciones a partir de los datos?»**. Si los da el analista, verificar que se pueden calcular con la fuente; si pide propuestas, analizar las columnas de la fuente y proponer solo lo medible (18, sección 2).
4. **Gráficos:** preguntar **«¿Ya sabes qué gráficos quieres o te propongo según las preguntas?»**. Cada gráfico se elige por el tipo de pregunta (18, sección 3); si el analista pide uno inadecuado (ej.: circular con 15 porciones), advertirlo con la alternativa.
5. **Filtros (segmentaciones):** primero preguntar **«¿Cómo quieres el filtro de fecha: uno solo en jerarquía (Año → Mes → Día) o tres filtros aparte (Año, Mes y Día)?»**. Por defecto es la jerarquía (17 §4.2); si la fuente no tiene ninguna fecha, avisarlo y el analista puede decidir «sin filtro de fecha» (excepción, queda registrada); Año, Mes y Día no se proponen además como filtros sueltos. Los demás filtros los da el analista. La IA propone los que **existen en la fuente** y sirven a las preguntas, tomando como referencia los más usados en los censos (guía, sección 3). Orden según diseño 4.2.
6. Alcance incluido y excluido, criterios de aceptación, reglas de negocio (fechas, estados, duplicados, nulos, monedas), fuente de verdad para conciliar cifras, actualización, seguridad/RLS cuando aplique, riesgos y dependencias.
7. Decisiones pendientes del diseño que siguen abiertas (4.17-2 colores 6–8 y 4.17-3 color de advertencia) solo si el tablero las necesita.

Si falta información que pueda alterar cifras, seguridad, modelo o alcance, preguntar antes de implementar. Los supuestos se registran como pendientes, no como hechos. Ninguna propuesta de la IA se construye sin aprobación registrada (`Aprobado / Rechazado / Pendiente`, con correo de quien decidió).

## 4. Fuentes y conexión

Aplicar `../../00_Base_Compartida/16_diccionario_datos_y_simulacion.md`:

- **Paso 0 (siempre):** preguntar **«¿De dónde vamos a tomar los datos: un Excel o CSV, el DWH (Athena), una base SQL (por ejemplo, la de PSC) u otra fuente?»**
- **Excel / CSV:** camino sencillo (Paso 0.1): ruta acordada, encabezados y tipos, parámetro `RutaArchivo`, sin simulación.
- **DWH (Athena) o base SQL:** diccionario vigente → ubicar la fuente (tablas de los tableros + catálogo de Athena) → si la conexión ya existe en otro tablero, **replicarla igual** → ficha y decisiones (columnas, datos personales, filtros de carga) → construir en modo simulación (`ModoSimulacion`, `Sim_` / `Real_` / `Src_`).
- **Consulta SQL de otro tablero:** preferir la tabla original del catálogo; nunca copiar su SQL con filtros sin revisión (Paso 3.1).
- **Fuente o conexión nueva:** pedir datos de conexión no secretos o las columnas (Paso 6).

**Reparto del trabajo:** la IA deja todas las consultas escritas y revisadas. Durante el desarrollo el analista abre, actualiza y revisa **sin guardar** (regla 19 §2). En la revisión final (fase 7) abre el tablero en Power BI Desktop, ingresa sus credenciales, guarda la conexión, actualiza y guarda el PBIP en `01_ia\[Nombre exacto BI]\` **una sola vez**. La conexión queda verificada solo cuando el analista confirma que actualizó sin errores.

Nunca pedir ni escribir contraseñas, tokens ni cadenas con credenciales. La IA no crea tablas ni vistas en la base de datos; una tabla inexistente en origen es una dependencia externa. Registrar servidor, motor, base, esquema, tablas o archivo, método de conexión y frecuencia de actualización cuando se conozcan.

## 5. Modelo semántico

Definir con el analista la granularidad, tablas de hechos/dimensiones, claves, relaciones (cardinalidad y dirección de filtro), calendario, medidas, columnas/tablas calculadas y transformaciones. Usar estrella cuando aplique, sin imponerla si el caso pide otra estructura justificada.

Todo tablero lleva la tabla `Fecha De Actualización` con su medida `Última Actualización` (`17_diccionario_formatos.md` 2.3) y la tabla `Calendario` estándar unida a la fecha principal de los hechos (`20_construccion_de_piezas.md` §3); los gráficos de tiempo usan `Calendario[Mes Año]` («Ene 26»). Antes de crear lógica nueva, revisar si existe una medida o transformación reutilizable en los censos de otros BI; no reutilizar objetos con referencia rota o hallazgos abiertos. Validar tipos, claves, nulos, duplicados y relaciones.

## 6. Diseño y formatos

- Colores, letras y estilos: `../../00_Base_Compartida/02_diseno_corporativo.md` (V10.2).
- Posiciones y tamaños exactos: `../../00_Base_Compartida/17_diccionario_formatos.md`. Header de 156 de alto; título con ancho por caracteres, separador donde termina el título y «Última actualización» siempre pegada al separador; solo logo Nebula (`00_fuentes\Logo_Nebula.png`, alta resolución, 121 × 29); filtro de fecha siempre primero, en jerarquía Año → Mes → Día abierta hasta el mes (o Año, Mes y Día aparte si el analista lo pide); segmentaciones oscuras de 69 de alto, radio 6 y ancho calculado por la IA según los caracteres del dato; cuerpo con organización flexible sin cantidades máximas (17 §3): KPI al centro repartidos a lo ancho, botones de navegación a la derecha uno debajo del otro, filtros en una sola fila salvo casos atípicos, filas de gráficos según el volumen de datos y página siempre de 1280 × 720 (si no cabe: más páginas o vistas con marcadores).
- Tema Nebula **escrito desde cero** con los colores del diseño (`good` `#4B8435`, `bad` `#B53737`), no copiado de
  otro tablero (`20_construccion_de_piezas.md` §5).
- Si el logo no está, informar y pedirlo; no sustituirlo.

Cómo se arma cada pieza y el programa que escribe el reporte (`construir_reporte.py`, a partir de `[BI] - especificacion.json`): `../../00_Base_Compartida/20_construccion_de_piezas.md`.

## 7. Herramienta de modelado

El tablero se arma **desde cero**, sin plantillas ni copias del PBIP de otro tablero, según
`../../00_Base_Compartida/19_construccion_con_mcp.md`:
- **Modelo:** lo hace la IA con el servidor de Power BI (`powerbi-modeling`, en `.mcp.json` y `.kiro\settings\mcp.json`),
  con Power BI Desktop **cerrado**, y lo guarda en `01_ia` (es-CO, compatibilidad 1606, solo medidas en los gráficos).
- **Reporte** (páginas, encabezado, segmentaciones, tarjetas, gráficos, tema, logo): lo escribe la IA en los archivos
  PBIR; el servidor no crea gráficos.
- **Tablero abierto:** solo para consultar datos reales (ancho de segmentaciones, cuadre de cifras), sin cambiar nada.
- Antes de escribir, la IA pide al analista confirmar que Power BI está cerrado; al terminar, le pide abrir,
  actualizar y revisar **sin guardar**. Se guarda una sola vez, en la revisión final (regla 19 §2).

Si el servidor no está disponible, se trabaja sobre los archivos del PBIP y se declara en el levantamiento.

## 8. Seguridad y operación

Evaluar RLS, permisos, actualización, puerta de enlace, parámetros por entorno, exportación y sensibilidad de datos cuando apliquen. **La publicación en Power BI Service la hace el analista por su cuenta**: queda fuera de este proceso. La IA solo deja anotado lo que el analista debe tener en cuenta al publicar (puerta de enlace, ruta de Excel, credenciales administradas).

## 9. Pruebas y criterios de aceptación

Antes de pasar a la revisión del analista, **revisión automática sin errores** (`../../00_Base_Compartida/21_revision_automatica.md`, `revisar_tablero.py`; informe `[BI] - revision.md`). Además:
- sin referencias rotas, campos inexistentes ni visuales ocultos heredados;
- cada KPI y gráfico responde a una pregunta aprobada y usa el gráfico adecuado (18);
- header, segmentaciones y cuerpo según 17;
- archivos del reporte validados contra el esquema oficial de Microsoft y campos existentes en el modelo (19 §4.3);
- KPIs y gráficos con medidas, nunca con sumas automáticas de columnas (19 §3.3);
- archivos en UTF-8 sin BOM cuando corresponda;
- checklist `03_Flujo_y_Checklists/checklist_integral.md` completo (los puntos que no aplican, con motivo).

Con el analista (tablero abierto y actualizado): conciliar KPIs y totales con la fuente de verdad, probar filtros, periodos, navegación e interacciones, y RLS/actualización cuando sean requisito. No declarar que una prueba pasó si no se ejecutó.

## 10. Cierre: versión y censo obligatorio

1. Al terminar el desarrollo (90 %), la IA **confirma con el analista** que el tablero está terminado: «¿Damos por terminado el desarrollo para revisarlo juntos?».
2. Revisión del analista (abre, actualiza, revisa cifras y diseño). Los ajustes se hacen en `01_ia`. Con su aprobación: 95 %.
3. **Mover** la carpeta del tablero de `01_ia\[Nombre exacto BI]\` a `01_versiones\00_original\[Nombre exacto BI]\` (no se copia: `01_ia` queda vacía, así el censo no ve dos tableros; sin `.pbi\localSettings.json` ni `cache.abf`). Se guardan **junto con el PBIP** los archivos de trabajo de la IA, como documentación de cómo se armó el tablero (decisión 2026-12-01): `[BI] - especificacion.json`, `[BI] - construccion.json` y `[BI] - revision.md` (la última revisión automática, sin errores). El censo los cuenta como parte de la versión.
4. **Censar esa versión es obligatorio y no se puede cancelar ni posponer**: se ejecuta en seguida con el DLC del censo (tipo `Inicial`, los mismos dos correos). Si el analista pide omitirlo, la IA explica que el tablero queda en 95 % «Pendiente de censo», no se entrega y no puede modificarse ni depurarse después. Al registrarse, el censo lleva las fuentes al diccionario de datos.
5. Si quien censa no es el dueño, el censo queda «pendiente de validación». La IA ofrece de inmediato la validación con el dueño (`iniciar-validacion` + `guia-validacion`); si no se hace en ese momento, se registra como pendiente en el README con la advertencia de que Modificación y Depuración quedarán bloqueadas hasta validarlo.
6. Actualizar README (census_id de cierre, versión entregada, 100 %) y registro central. Publicación: a cargo del analista.

No declarar `Listo para entrega` con bloqueantes abiertos, conexión no verificada por el analista o sin el censo registrado.

## 11. Avance en porcentaje

Kiro (o Claude) informa el avance al terminar cada fase y cuando la persona pregunta «avance del tablero». Se registra en el README (identificación y histórico).

| Fase | Qué queda hecho | Avance |
|---:|---|---:|
| 1 | Inicio: BI nuevo confirmado, correos, README, levantamiento creado, registro central, carpeta `01_ia`, guía al día | 5 % |
| 2 | Levantamiento aprobado: preguntas, KPIs, gráficos, filtros, alcance y criterios de aceptación | 20 % |
| 3 | Fuentes: origen definido, columnas y filtros de carga decididos, consultas escritas y revisadas | 35 % |
| 4 | Modelo: tablas, relaciones, calendario, `Fecha De Actualización` y medidas aprobadas | 55 % |
| 5 | Páginas: header, segmentaciones, KPIs y gráficos según 17 y 18 | 80 % |
| 6 | Validación técnica y checklist completo; desarrollo terminado y confirmado con el analista | 90 % |
| 7 | Revisión del analista: conexión real verificada, cifras conciliadas, ajustes hechos y aprobación | 95 % |
| 8 | Versión `00_original` guardada y censo `Inicial` registrado | 100 % |

Una fase no se marca terminada con pendientes bloqueantes. El porcentaje nunca sube por estimación: solo al cerrar la fase.

## 12. Entregables mínimos

- PBIP aprobado en `01_versiones\00_original\[Nombre exacto BI]\` y su censo `Inicial` registrado;
- README histórico (con avance 100 %) y registro central actualizados;
- levantamiento con preguntas, KPIs, gráficos, filtros, fuentes y decisiones (`02_censo\[BI]\[BI] - levantamiento.md`);
- evidencia de pruebas, alertas, riesgos y pendientes;
- notas para la publicación que hará el analista.
