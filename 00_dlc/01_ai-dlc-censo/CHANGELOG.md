# CHANGELOG — AI-DLC-CENSO

## Ajuste 2026-12-01 (sin cambio de versión del ritual)

- La copia de trabajo de los DLC de tableros se llama ahora `01_versiones\01_ia\` (antes `01_kiro`).
  `censo_versiones.py` reconoce las dos (`CARPETAS_TRABAJO = {"01_ia", "01_kiro"}`), y el texto de R53/R54 y el
  README del diccionario hablan de `01_ia`. No cambia cómo se censa ni los censos existentes; el ritual sigue en
  v2.3.14. El resto del DLC del censo se revisará cuando se trabaje ese DLC.

## v2.3.14 — 2026-11-24

En el tercer censo de GC - Usados hecho por Kiro, el contenido fue correcto pero se perdieron puntos que el anterior sí
tenía: el bookmark «2 Inventario» que muestra un visual inexistente quedó solo en 12.2; la tarjeta «Facturados No
Entregados», que cuenta solo consignación, quedó descrita en 10 pero sin fila para el dueño; y faltaron los vacíos sobre el
motivo de los filtros de carga y sobre quién genera `Finandina.xlsx`. Además, Kiro reemplazó las barras verticales de las
llaves por «¦» porque no sabía que el validador acepta `\|`.

- **R69 (nueva):** `borrador` registra en 16, sin depender de la IA: bookmarks que aplican su estado a toda la página con
  visuales que no existen; columnas calculadas que devuelven vacío fuera de una condición y que cuentan o suman las medidas
  de tarjetas (una fila por columna, con la condición, las medidas y las tarjetas); un vacío con el motivo de todos los
  filtros de carga (pasos de Power Query y condiciones `WHERE` del SQL); y un vacío con quién mantiene los archivos y las
  tablas escritas a mano.
- Marcador de la sección 16: todo asunto que necesite respuesta del dueño tiene su fila, aunque ya se describa en otra
  sección. Dentro de una celda, la barra vertical se escribe `\|`.
- Reglas, checklist, criterios, README y guía de Kiro al día; guías reinstaladas.

Efecto en censos existentes: el de GC - Usados se elimina para rehacerlo con Kiro y el diccionario se regenera sin él; los
de GC - Flotillas y GC - Leads MG siguen válidos y, al repetirlos, ganan los vacíos de filtros de carga y de tablas
escritas a mano.

## v2.3.13 — 2026-11-24

En el censo de GC - Usados hecho por Kiro con v2.3.12, la causa de que las filas de `Consignados` se pierdan quedó solo en
la conversación: la tabla escrita a mano trae `Tabla` y el SQL `tabla`; Power Query distingue mayúsculas al anexar, deja dos
columnas («Tabla 2» en el modelo) y `tabla` queda vacía en esas filas, por lo que la fecha queda vacía y un filtro las
descarta. Además, la regla del filtro `[Name]` de SharePoint se describió como si filtrara filas de la hoja.

- **R68 (filas anexadas):** `borrador` detecta los nombres que solo cambian en mayúsculas entre las filas anexadas y la
  consulta principal y lo dice en la fila H-A; la prioridad es `Alta` si además hay un filtro posterior.
- Marcador de la sección 14: un filtro sobre `[Name]` de una carpeta (`SharePoint.Files`, `Folder.Files`) elige archivos
  por su nombre antes de abrirlos; no filtra filas de la hoja.
- Reglas, checklist, README y guía de Kiro al día; guías reinstaladas.

Efecto en censos existentes: el de GC - Usados se elimina para rehacerlo con Kiro (en una conversación nueva) y el
diccionario se regenera sin él; los de GC - Flotillas y GC - Leads MG siguen válidos.

## v2.3.12 — 2026-11-24

Revisión automática de la carga. En el censo de GC - Usados hecho por Kiro con v2.3.11 se escaparon cuatro asuntos que
estaban en el código: la tarjeta «Facturados No Entregados» suma `Cantidad`, que solo traen las filas anexadas de la tabla
escrita a mano `Consignados`, y esas filas pueden quedar fuera por un filtro posterior (la IA lo atribuyó al SQL); `Stock_VO`
y `spiga_Compras_SEL_StockVO` leen la misma fuente; `Terceros` carga datos personales que no se usan; en `Stock_VO`, la
columna «NombreMarca» es en realidad la unidad de negocio.

- **R68 (nueva):** `borrador` registra filas `H-A` al final de la sección 16 para (1) filas anexadas: columnas que no
  traen y que usan los pasos siguientes, filtro posterior que puede dejarlas fuera, columnas del modelo que solo traen ellas
  y medidas que las usan (Riesgo, «Fuentes», `Inferido`, `Alta` si el filtro descarta vacíos y una medida las usa);
  (2) tablas que leen la misma fuente; (3) datos personales cargados por tabla, con los que no se usan; (4) una columna
  quitada cuyo nombre toma después otra columna.
- Las filas `H-A` pueden tener certeza `Inferido` (la de filas anexadas: no se ejecuta el modelo).
- Marcadores de la IA reforzados: 5.1 (tabla puente, misma fuente, filas anexadas), 10 (seguir cada columna de la medida
  hasta su origen), 15 (servidor y base de cada fuente, tablas anexadas, conexiones desactivadas) y 16 (revisar las filas
  R68; hasta cuándo llegan las tablas escritas a mano con fechas).
- Posible dato personal: una columna que empieza por «tipo» (por ejemplo «TIPO MATRICULA») no se marca.
- Reglas, criterios, checklist, README y guía de Kiro al día; guías reinstaladas.

Efecto en censos existentes: el de GC - Usados se elimina para rehacerlo con Kiro y el diccionario se regenera sin él; los
de GC - Flotillas y GC - Leads MG siguen válidos y, al repetirlos, ganan la fila de datos personales.

## v2.3.11 — 2026-11-23

Fuentes bien detectadas. En la revisión del censo de GC - Usados: `runt_final` figuraba como fuente Redshift (la conexión
Redshift estaba comentada; la activa es Athena) y no se comparaba con el catálogo; `DBMLC_0190.dbo.Empresas` aparecía como
`dbo.empresas`, sin decir que está en otra base del servidor `USCVMCPSCB-10\PSCNOMINABD3`; las seis tablas de flujos de datos
de Power BI no decían de qué flujo y entidad salen; `VO` decía solo «Table.Combine» (viene del Excel `Finandina.xlsx` de
SharePoint, hojas BD2 y BD3); la tabla escrita a mano `Consignados` no estaba en 3.3; dos columnas que usa la carga de
`entregas_totales` figuraban como candidatas a depuración, y once alertas «referencia que no existe» eran falsas.

- **R61 precisada — cada fuente con su ubicación:** 3.1 tiene la columna «Servidor, base o archivo» (servidor y base, DSN,
  área de trabajo/flujo/entidad, sitio/archivo/hoja). Cada tabla que lee un SQL se nombra con su base (`DBMLC_0190.dbo.Empresas`,
  «otra base del mismo servidor»). El código comentado se ignora en todo el análisis (censo y diccionario).
- **Consultas compartidas** (`expressions.tmdl`, sin tabla propia): se listan en 3.1 después de las tablas, con la tabla
  que las carga o «sin uso»; su código va en la sección 4 después del de las tablas; sus tablas embebidas van en 3.3; los
  filtros de las que se usan son reglas de carga (14); las que nadie carga son candidatas «Consulta compartida» (17.2) y
  una fila `H-A` las resume. «Parámetros M» lista solo los parámetros de verdad.
- **Flujos de datos y SQL Server fuera del catálogo:** 3.2 lo dice y propone el posible equivalente en Athena por nombre,
  con cuántas columnas del tablero coinciden; un vacío `H-A` resume los flujos de datos. Un archivo Excel o CSV lista las
  columnas que fija su cambio de tipo.
- **Columnas usadas al combinar consultas:** una columna que otra consulta usa como llave o expande
  (`Table.NestedJoin` + `Table.ExpandTableColumn`) queda «Uso técnico» (PQ) con nota; antes figuraba como candidata. Las
  columnas expandidas o combinadas se marcan «Se crea en Power Query» en 3.2.
- **DAX sin distinguir mayúsculas:** `entregas_totales[Cantidad]` es la columna `cantidad`, como en Power BI; un comentario
  `/*` sin cierre llega hasta el final de la expresión. Desaparecen las alertas falsas de «referencia que no existe».
- **Tabla puente:** fila `H-A` (Riesgo, Media) cuando una tabla sin columnas en uso conecta otras por relaciones, al menos
  una en ambos sentidos; sus candidatas de 17.2 lo dicen en la nota.
- **Código desactivado (comentado), sin perderlo de vista:** no se toma como fuente activa, pero cada conexión comentada va al final de 3.1 como «Fuente desactivada (código comentado)» y la nueva sección **3.5** inventaría todo el código comentado de Power Query y DAX (en GC - Usados: la conexión Redshift de `runt_final`, el filtro «Usados» de `entregas_totales`, dos uniones de `LinkTable` y fórmulas DAX de medidas y de `Tercero`); dos filas `H-A` lo resumen.
- Tablas de fecha automáticas: sus jerarquías propias no cuentan como uso del tablero («Uso técnico»).
- Tabla de pasos de la sección 4: el nombre del paso anterior ya no aparece como columna («Elimina: Filas filtradas…»), un
  paso comentado no se pega al nombre del siguiente, los filtros listan solo las columnas que evalúan y la combinación y la
  expansión muestran sus llaves y columnas nuevas.
- Posible dato personal (regla del diccionario): agrega NIF, nombres de personas (clientes, vendedores, asesores,
  analistas), sexo o género, placa o matrícula; no marca fechas ni ciudades.
- Diccionario de datos v2.4.2 (mismos cambios del lado del diccionario: flujos de datos, SharePoint, código comentado,
  tablas SQL con su base, consultas compartidas).

Efecto en censos existentes: los de GC - Flotillas y GC - Leads MG siguen válidos; al repetirlos, 3.1 gana la columna
«Servidor, base o archivo». El de GC - Usados se elimina para rehacerlo con Kiro con este ritual; el diccionario se regenera sin él.

## v2.3.10 — 2026-11-13

Condiciones del SQL que no filtran como parecen. En el SQL de «Atom» (GC - Leads MG), `lower(canal) like '%MG%'` convierte el canal a minúsculas y lo compara con «MG» en mayúsculas: nunca se cumple, y en la práctica solo entran los canales con «+». La IA no lo detectó al leer el SQL.

- **R67 (nueva):** `borrador` revisa el SQL de cada consulta nativa y registra una fila `H-A` (Riesgo, «Fuentes», prioridad Alta) cuando `lower(…)`/`upper(…)` se compara (`=`, `<>`, `like`, `not like`) con un literal en el caso contrario: «nunca se cumple» o, si la comparación es negada, «siempre se cumple». Cita el fragmento exacto; ignora los comentarios.
- La guía de Kiro pide describir todas las condiciones del WHERE de cada consulta en las reglas de carga y citar la fila R67.
- `validar` da error si una tarjeta de la sección 10 queda sin «Interpretación funcional» (en los censos de Leads MG la IA dejaba una con «—»).
- La instrucción de 18.2 pide decir que el tablero no es apto para el DLC de modificación **ni** para el de depuración mientras queden puntos pendientes.
- Diccionario de datos v2.4.1: las consultas SQL dicen qué tablas del catálogo leen y sus columnas toman el tipo real de esas tablas (o «calculada o renombrada en el SQL»), en vez de «Solo censo (no está en el catálogo)»; `estado` explica cuando el diccionario está desactualizado porque cambió su programa.
- Reglas, criterios, checklist, README y guía de Kiro al día; guías reinstaladas.

## v2.3.9 — 2026-11-13

Fuentes SQL y tablas calculadas. En el censo de GC - Leads MG (dos consultas SQL nativas sobre Athena y cuatro tablas calculadas) faltaba el SQL, la comparación con Athena no se hacía y las columnas que alimentan la tabla `General` quedaban como «uso desconocido».

- **R19 precisada — el SQL nunca se omite:** solo se omiten los literales codificados (base64). En el código M de la sección 4 el SQL se reemplaza por un aviso y se muestra completo y legible justo debajo, en un bloque «Consulta SQL».
- **R61 — consultas SQL nativas:** 3.2 identifica las tablas que lee el SQL (FROM/JOIN) y busca cada columna del tablero en esas tablas del catálogo; un vacío `H-A` si alguna tabla leída no está en el catálogo. 3.1 muestra el servidor de la consulta. Las columnas creadas en Power Query (duplicadas o agregadas) se marcan «Se crea en Power Query», también en fuentes por navegación.
- **R66 (nueva) — tablas calculadas:** su fórmula DAX se muestra en 6.1 y 3.1 dice qué tablas lee. Una columna que solo lee una tabla calculada en uso queda «En uso» («Uso indirecto vía tabla calculada …»); las tablas de fecha automáticas no cuentan como uso.
- La columna «SQL» de la Matriz A cuenta las apariciones solo en el SQL de la propia tabla y reconoce `Value.NativeQuery`.
- **R62:** una tabla embebida sin filas (contenedor de medidas) se declara vacía y no se pide validarla.
- Texto del hallazgo de formato huérfano sin «otros 0 visuales»; `validar` no revisa conteos aproximados ni IDs truncados dentro de bloques de código.
- **Diccionario de datos (v2.4):** el SQL de `Value.NativeQuery` es el segundo argumento (antes tomaba el nombre del servidor); la conexión real copia el origen tal como lo usa el tablero; cada consulta es una fuente propia («Consulta Atom c1cfb0»); ignora las columnas creadas en Power Query; avisa si un censo anterior omite el SQL.

Efecto en censos existentes: el de GC - Flotillas no tiene SQL ni tablas calculadas; solo cambia el texto de su hallazgo de formato huérfano (H-A07). El de GC - Leads MG debe rehacerse para registrar sus fuentes SQL en el diccionario.

## v2.3.8 — 2026-11-13

Títulos de tarjeta que prometen otra cosa, sin depender de la IA. En el censo de GC - Flotillas la tarjeta «Ticket promedio» de Empresas mostraba un conteo, pero el hallazgo automático solo decía «3 tarjetas con conteo implícito» con prioridad Media, y podía pasar desapercibida en la validación.

- **R65 (nueva):** `borrador` compara el título de cada tarjeta con su cálculo implícito. Si promete un promedio, valores distintos o una vigencia (vigente, activas, hoy) que el cálculo no hace, registra una fila `H-A` **por tarjeta**, con su nombre y prioridad **Alta**, **al inicio de la sección 16**: es lo primero que se valida con el dueño. Esas tarjetas no se repiten en el hallazgo general de conteos (R45). Las medidas no se juzgan por el título.
- **`Count` es recuento de valores distintos:** en el PBIR, `Count` (Function 2) corresponde a «Recuento (distintivo)» de Power BI y `CountNonNull` (Function 5), a «Recuento» (valores no vacíos). El hallazgo de conteos decía «conteo implícito de filas» para ambos; ahora describe cada uno, y la sección 10 explica la equivalencia.
- Reglas, ritual, criterios, checklist, guía de Kiro y README al día; guías reinstaladas en `.kiro/steering/`.

Efecto en censos existentes: al repetir un censo, las filas `H-A` cambian de número (las nuevas van primero) y el texto del hallazgo de conteos cambia; `comparar` traslada las validaciones por tipo, categoría y descripción, así que las respuestas del dueño sobre esas filas de conteos se vuelven a preguntar.

## v2.3.7 — 2026-11-13

Fuentes completas. En la auditoría del censo de GC - Flotillas faltaban la comparación con la estructura real de la base, el contenido de la tabla de homologación «Val nombres» y las tablas de fecha automáticas como fuentes; además se perdió una regla de conjunto (la división del tablero en tres vistas).

- **Sección 3 en cuatro partes:** 3.1 todas las tablas del modelo con su origen, incluidas las de fecha automática con la columna de fecha que las origina (R63); 3.2 estructura real de cada fuente frente al catálogo de Athena, columna por columna: tipo real, tipo en el tablero, quitada, no cargada o fuera del catálogo, y posible dato personal (R61); 3.3 contenido decodificado de las tablas embebidas (R62); 3.4 rango y uso de las tablas de fecha automáticas (R63).
- **Hallazgos automáticos de la categoría «Fuentes»** (al final de la lista, para no mover los IDs anteriores): columna que cambia de tipo respecto a la base (por ejemplo, `Nit` de texto a número), fuente que no está en el catálogo y columnas que el catálogo no tiene.
- **R64, reglas de conjunto:** la instrucción de la sección 14 pide revisar si los filtros de página juntos reparten el tablero en segmentos.
- El censo lee el catálogo con las funciones del diccionario de datos (`00_dlc/00_diccionario_datos/config.json`), así los dos usan la misma estructura real. El censo nunca consulta la base.
- `validar` no busca conteos aproximados ni IDs truncados dentro de los datos copiados en 3.3.
- **Letras dañadas al registrar (R60):** el diccionario, llamado por el censo, escribía con la página de códigos de Windows y salían «cat�logo» y similares en pantalla. Ahora escribe en UTF-8. Los archivos nunca estuvieron dañados.
- Diccionario de datos: ignora las tablas calculadas y de fecha automática de la sección 3.1 (no son conexiones) y escribe siempre en UTF-8.
- R19 precisada; reglas, ritual, criterios (categoría «Fuentes»), checklist, guía de Kiro y README al día; guías reinstaladas en `.kiro/steering/`.

## v2.3.6 — 2026-11-12

Control de «censo del tablero final» tras la revisión del repositorio.

- **`01_kiro` no es una versión:** `vigencia` ordenaba las carpetas de `01_versiones` por nombre y tomaba la copia de trabajo `01_kiro` como «versión más reciente sin censar», bloqueando el tablero a mitad de un trabajo. Ahora la ignora y solo informa que existe (R53).
- **Control único** `censo_versiones.vigencia_tablero()`: última versión guardada + huella. Lo usan `censo.py vigencia` y el diccionario de datos, que marca «NO describe el tablero final» en los censos desactualizados.
- **`borrador` bloquea censar `01_kiro`** (R54): el tablero terminado se guarda antes como versión `NN_<proceso>_<ID>`.
- Mensaje del validador de la sección 14: citaba CAT-12; el catálogo correcto es CAT-11.
- R53 y R54 precisadas; documentos en v2.3.6; guías de Kiro reinstaladas.

## v2.3.5 — 2026-11-11

Un solo proceso: el censo alimenta el diccionario de datos al cerrarse, sin pedir «actualiza censos» por separado.

- **R60 (nueva):** `censo.py registrar`, después de archivar y registrar, ejecuta el `actualizar` del DLC del diccionario (`00_dlc/00_diccionario_datos`) con el correo del ejecutor del censo. Si falla, el censo queda registrado y se avisa («AVISO (R60)») para repetirlo con «actualiza censos». Opción `--sin-diccionario` solo para pruebas.
- **Diccionario:** ahora lee solo el censo vigente de cada tablero (`<BI>/<BI> - censo.md`); antes podía tomar un borrador abierto, un censo archivado en `versiones/` o `revisiones-censo.md`.
- Reglas, ritual (Fase 4), checklist de cierre, guía de Kiro (pasos 9 y 11) y README al día; guías reinstaladas en `.kiro/steering/`.
- **Guías de Kiro instaladas** por primera vez en `.kiro/steering/` (antes no existía la carpeta).

## v2.3.4 — 2026-11-05

Ajuste tras una sesión en la que «vamos a validar el censo» ejecutó el control `validar` en lugar de la validación con el dueño, y la guía de Kiro no se cargó.

- **Nuevo `kiro/steering-censo-bi-entrada.md`** (siempre activo, corto): pide el correo, manda leer la guía completa e interpreta el pedido: «validar el censo» = validación con el dueño (`iniciar-validacion` + `guia-validacion`); `censo.py validar` es un control interno.
- **Si el correo es el del dueño,** Kiro empieza la validación y presenta el punto 1 sin más preguntas.
- **`validar`** avisa cuando quedan puntos pendientes que no es la validación con el dueño; **`iniciar-validacion`** indica `guia-validacion` como siguiente paso.

## v2.3.3 — 2026-11-05

Ajuste tras una sesión de Kiro que inició una validación sin pedir el correo: el repositorio tenía el paquete v2.3 y la guía de Kiro estaba en inclusión manual (solo se cargaba con `#censo-bi`).

- **Guía de Kiro con inclusión automática** (`inclusion: auto`): se carga sola cuando el pedido trata de un censo (crear, revisar, validar, vigencia, pendientes).
- **Aviso al inicio del README y del ritual** para cualquier agente: pedir el correo antes de actuar (R57), aceptación de quien no es el dueño (R58) y validación punto por punto (R59). Kiro lee esos archivos aunque no cargue la guía.
- La guía indica cómo detectar un paquete desactualizado (el README debe decir v2.3.3).

## v2.3.2 — 2026-11-05

- **R59 — Validación punto por punto:** Kiro presenta un punto a la vez, en lenguaje de negocio, para personas que no conocen Power BI ni el DLC: qué se encontró, por qué importa (impacto), qué se necesita confirmar y cómo responder. Registra cada respuesta con fecha, correo y las palabras de quien responde, y confirma en una línea antes de seguir.
- **Comando nuevo `guia-validacion`:** entrega la ficha de cada punto pendiente (secciones 14 y 16) en orden de prioridad, con la línea a editar, sin que Kiro lea el censo completo. Permite pausar y retomar (solo muestra lo que falta) y queda en `revisiones-censo.md`.
- **Guía de Kiro:** mensaje de bienvenida, plantilla por punto, glosario de términos técnicos a lenguaje de negocio, ejemplo real (H-A12 y RN06 de GC - Flotillas), tabla para registrar respuestas y resumen de cierre.

## v2.3.1 — 2026-11-05

- **R57 — Correo de quien revisa:** toda revisión de un censo empieza pidiendo el correo. `vigencia`, `pendientes`, `validar` e `iniciar-validacion` exigen `--correo-revisor` y registran la consulta en `revisiones-censo.md` (fecha, correo, rol, comando, census_id y resultado).
- **R58 — Validación por alguien que no es el dueño:** si el correo es el del dueño, la validación se inicia directamente; si no, Kiro pregunta si la persona conoce las respuestas y acepta validar sin ser el dueño. `iniciar-validacion` bloquea sin `--acepta-validar-sin-ser-dueno` y, con la aceptación, deja al revisor como ejecutor y la línea «Validación sin ser el dueño: Sí» en la sección 0. El validador exige esa línea en una Validación hecha por otra persona y, en toda Validación, respuesta o constancia en cada punto pendiente.
- Ritual, reglas, checklist, guía de Kiro y README al día.

## v2.3 — 2026-11-05

Versiones del tablero y validación con el dueño, acordados tras la revisión del censo de GC - Flotillas.

### Decisiones

| # | Decisión | Resultado |
|---|---|---|
| 1 | Cada versión del PBIP se censa completa; el censo muestra el estado actual | `[BI] - censo.md` siempre describe la última versión censada; los anteriores se archivan en `versiones/` (R35). |
| 2 | Los cambios entre versiones van en un archivo propio | Nuevo `[BI] - cambios.md`, append-only, con objetos agregados, eliminados y modificados, origen del cambio y cambios de validación (R52). Lo genera `censo.py comparar`. |
| 3 | Saber si un censo es el del tablero final | Huella del PBIP (SHA-256) en el encabezado; `validar --pbip` la comprueba y el nuevo comando `vigencia` responde VIGENTE o DESACTUALIZADO (R53). |
| 4 | Confirmar que la versión nueva se guardó en la ruta | `borrador --tipo Actualización` exige `--pbip-guardado-confirmado` y bloquea si no hay `.pbip`, si la carpeta no coincide con la versión, si la versión ya está censada o si la huella es igual a la del censo vigente (R54). |
| 5 | Validación con el dueño | Columnas «Validación del dueño» (14) y «Respuesta del dueño» (14 y 16). Si el ejecutor es el dueño, se le pregunta en la misma ejecución; si no, `iniciar-validacion` prepara una ejecución de tipo Validación (R55). En la 14 solo se validan las reglas Inferidas. |
| 6 | Bloqueo del DLC | El DLC de modificación o depuración solo parte de un censo APTO según `vigencia`: vigente, `Completado y validado` y sin pendientes; un punto que el dueño no sabe mantiene el bloqueo (R56). |

### Otros cambios

- `comparar` traslada al borrador las interpretaciones y validaciones de 14 y 16 que siguen aplicando, reabre las que citan objetos eliminados e indica a la IA qué texto del censo vigente puede reutilizar (menos tokens).
- `registrar` cierra la ejecución: archiva, reemplaza, agrega el bloque de cambios y la fila del historial (con huella y pendientes). Conserva las columnas de un historial existente.
- Limitación estándar 5: los cambios entre versiones están en `[BI] - cambios.md`.
- CAT-08 y CAT-11 precisados; R35, R39 y R41 actualizadas; ritual con fases 0–5 y Fase 2b; checklist, criterios, guía de Kiro y README al día.
- `examples/GC - Flotillas - censo.md` migrado al formato v2.3 (columnas de validación; sin huella hasta la próxima ejecución con el PBIP).

## v2.2.4 — 2026-11-05

Ajuste tras revisar la corrida limpia de Kiro con v2.2.3 (325 IDs, sin errores): la sección 14 interpretaba columnas calculadas por su nombre.

- **R51 (nueva):** una columna calculada se interpreta desde su expresión en 6.1 y su «Estado de uso»; su significado de negocio es «Inferido».
- **Validador:** advertencia si una regla de la sección 14 sobre una columna «Sin uso interno identificado» no lo dice, o si su certeza es «Encontrado».
- **Marcador de la 14, ritual, checklist y guía de Kiro:** instrucción y ejemplo (DIVISION S = semestre; RENTING sin uso).
- **README:** reglas R01–R51, lista de errores y advertencias del validador al día.
- **examples/:** incluye el censo de GC - Flotillas como referencia (325 IDs, validación sin errores); la guía de Kiro indica que no lo lea durante un censo.

## v2.2.3 — 2026-11-05

- **Sección 1:** se eliminan las filas «Responsable funcional» y «Responsable técnico»; el dueño/responsable del tablero (cabecera, R02) responde por ambos papeles. Se retiran los parámetros `--responsable-funcional` y `--responsable-tecnico`.
- **Sección 16:** desaparece el vacío «No se conoce: Responsables funcional y técnico»; los vacíos de gobierno del script quedan en V-A01 a V-A03 (actualización, ambiente y propietario de las fuentes).
- **Historial:** la fila nueva no lleva columnas de responsables; si `historial-censos.md` ya existía con esas columnas, se rellenan con `—` para no reescribir el encabezado (R38).
- R03 retirada (se conserva el número); R39, catálogo, criterios, checklist y ritual actualizados.

## v2.2.2 — 2026-11-05

Ajustes tras revisar el censo de GC - Flotillas generado con v2.2.1 (325 IDs, validación sin errores, parte mecánica idéntica a la versión depurada).

- **Validador:** advertencia cuando una limitación agregada por la IA se parece a una de las 5 estándar (comparten al menos la mitad de sus palabras significativas). En GC - Flotillas detecta la limitación 6, que repetía la 3 en un 78 %.
- **Validador:** la comprobación de limitaciones de la IA empieza después de las 5 estándar (antes empezaba en la 5).
- **Marcador de 2.1 y guía de Kiro:** ejemplo explícito; citar el vacío no basta si el texto sigue afirmando. No «valor facturado (ver V01)», sino «valor (`Entregas Totales[Valor]`, definición pendiente: V01)».
- R49 y R50 precisadas; checklist actualizado.

## v2.2.1 — 2026-11-04

Depuración tras revisar el censo v2.2 de GC - Flotillas, sin perder mapeo (los 325 IDs del censo se conservan).

- **12.2 / 12.3:** la 12.2 deja solo la cantidad de estados guardados sin efecto; el detalle pasa a una matriz por página (12.3) con una fila por visual y una columna por bookmark (`O`/`V`/`·`). Botones pasan a 12.4 y tooltips a 12.5.
- **H-A04:** solo lista los visuales con formato huérfano que funcionan; indica cuántos otros ya están rotos por sus datos (todos siguen marcados en la sección 9).
- **Limitaciones:** la 4 incluye que del contenido de tablas embebidas solo se documenta su efecto; nueva limitación estándar «se analiza una sola versión del PBIP». La IA solo agrega limitaciones del proceso (R49).
- **Validador:** error si una fila de la IA en la sección 16 cita filas H-A/V-A (R50) o si una limitación agregada por la IA cita un hallazgo o vacío (R49).
- **Guía de Kiro y ritual:** prefijos `H01`/`V01` para filas de la IA, sin filas agrupadoras, sin afirmar lo que un vacío declara desconocido.

## v2.2 — 2026-11-03

Ajustes acordados con el responsable tras revisar el primer censo v2.1 de GC - Flotillas.

### Decisiones

| # | Decisión | Resultado |
|---|---|---|
| 1 | Unir vacíos y hallazgos | La sección 16 es «Hallazgos, vacíos y puntos de revisión» (filas H-A*/V-A* del script y H/V de la IA). El documento queda con las secciones 0–18. Un asunto no se repite en otra fila ni en otra sección. |
| 2 | Limitaciones | Sin cambios. |
| 3 | Bookmarks | La 12.1 da la ficha (targets: total / existen / funcionan, invocado por, estado y motivo). La 12.2 detalla el efecto real: qué muestra u oculta al activarse, targets inexistentes y estados guardados sin efecto, con cada visual como `ID · nombre · funciona/roto`. Un bookmark cuyos targets están todos rotos o no existen pasa a «Referencia rota». |
| 4 | Visuales en dos tablas | Sin cambios (inventario y bindings). Se explica en la sección qué contiene cada una. |
| 5 | Estética | La sección 13 incluye la ubicación de cada elemento de diseño por página, agrupada en banners (forma de al menos 80 % del ancho y todo lo que cae en su franja) y cuerpo de página, con la escala de cada imagen (original → colocado) y la ruta del archivo. |
| 6 | Filtro de carga | Sin cambios. |
| 7 | Correcciones del script | Ver «Correcciones». |
| — | Nombres junto a los IDs | Nueva regla R48: todo ID que relaciona objetos va con su nombre. |

### Correcciones

- **Formato huérfano frente a fuente ausente:** una regla de formato (colores por categoría, formato condicional) que apunta a una entidad inexistente ya no marca el visual como «Referencia rota». El visual se clasifica por sus datos, la fila del binding dice «Formato huérfano» y se registra un hallazgo de tipo «Observación» aparte. En GC - Flotillas, «Participación por convenio (unidades año)» vuelve a ser válido; los visuales rotos pasan de 37 a 36.
- Posiciones y tamaños en píxeles enteros.
- Los filtros sin condición guardada siguen en 11.1, pero ya no se registran como reglas de negocio.
- La sección 3 muestra el conector y su DSN en vez de copiar la primera línea del código M.
- La 13.4 muestra solo el modelo referenciado y la versión PBIR, en lugar del JSON completo de `definition.pbir`.
- Las propiedades anidadas del modelo se leen con su ruta (`dataAccessOptions.legacyRedirects`).
- Las segmentaciones toman el nombre visible del campo (por ejemplo, «Tecnología» para `combustible`).

## v2.1 — 2026-11-03

Ajuste tras la primera ejecución de v2.0 con Kiro sobre GC - Flotillas: 66 créditos (el doble que v1), unos 90 mil caracteres de scripts generadores escritos por la IA, un Markdown de 330 KB y un validador que se colgó más de 10 minutos.

### Causas encontradas

| Problema | Causa |
|---|---|
| Validador colgado | Leía `matrices-censo.xlsx` celda por celda en modo de solo lectura de openpyxl, lo que crece de forma cuadrática con las filas. |
| Costo de tokens | La IA reconstruía en cada censo el cruce de bindings, filtros, DAX y relaciones, y lo escribía tres veces (JSON, Excel y Markdown). |
| Markdown de 330 KB | Matriz B (114 KB) repetía lo que ya estaba en bindings, filtros, medidas y relaciones; 313 de sus 372 filas eran referencias internas de tablas de fecha automáticas. La ruta de evidencia se repetía 731 veces; «No encontrada en el alcance revisado», 422 veces. Las matrices C y D repetían la A, y la matriz bookmark × visual tenía 80 filas de visuales inexistentes. |
| Datos erróneos | El extractor v2.0 perdía expresiones DAX multilínea (salían como «```»), no traducía las agregaciones (`Aggregation(2)` en vez de `Count`) y buscaba el tema base en una carpeta equivocada, lo que lo marcaba como «Referencia rota» y además lo duplicaba. |

### Cambios

- **Una sola salida:** el Markdown. Se retiraron `matrices-censo.xlsx`, `censo.json`, sus esquemas y plantillas. El historial pasa a `historial-censos.md`; un `historial-censos.xlsx` existente se conserva sin cambios.
- **`scripts/censo.py`** reemplaza a `validar_censo.py`. Comandos: `borrador`, `pendientes`, `validar`, `registrar`, `inventario`. No requiere paquetes externos.
- **El script genera el borrador completo:** IDs nativos, posiciones, bindings (incluidos cálculos visuales), expresiones completas, uso por clase de dependencia con propagación por DAX, clasificación de columnas, medidas, visuales, bookmarks y recursos, conciliación y hallazgos detectables. La IA completa unos 12 marcadores `[IA: …]`.
- **Un dato, un lugar (R34):** se eliminaron las matrices B, C y D como tablas aparte. La Matriz A muestra conteos por clase con códigos cortos (número, `0`, `NA`, `NV`, `P`); el detalle vive en su sección de origen. La evidencia se indica una vez por tabla. El código M y las expresiones DAX aparecen una sola vez. Los textos visibles solo están en la sección 9.
- **Estados de bookmark agrupados** por página y estado con la lista de `visual_id` (R16).
- **Tablas de fecha automáticas** en una fila por tabla, con el `column_id` de cada columna.
- **Candidatas (18.2)** en una tabla compacta que cubre columnas, medidas, visuales, bookmarks y recursos; riesgo y pruebas por tipo, escritos una vez.
- **Hallazgos detectables automáticos (H-A*)**, agrupados por asunto.
- **Validación en menos de un segundo,** conciliación por ID contra el PBIP.
- **`kiro/steering-censo-bi.md`:** guía de ejecución para Kiro.
- Reglas modificadas: R16, R18, R19, R26 y R32–R38. Checklist reescrito con marcas [S] (lo genera el script) y [V] (lo valida).

### Resultado con GC - Flotillas (PBIP reconstruido con los TMDL reales y las tablas del censo de Kiro)

| | v2.0 (Kiro) | v2.1 (borrador) |
|---|---:|---:|
| Tamaño | 330 KB | 112 KB |
| Líneas | 1.851 | 1.273 |
| Código escrito por la IA | ~90 mil caracteres | 0 |
| Validación | más de 10 min sin terminar | 0,1 s |
| Visuales: válidos / decorativos / botón / rotos | 41 / 15 / 1 / 36 | 41 / 15 / 1 / 36 |

## v2.0 — 2026-11-03

Consolidación completa del paquete. Los anexos acumulados de v1 se integraron en el cuerpo de cada documento; ya no existen bloques “complementarios que no reemplazan lo anterior”.

### Decisión de alcance

- El CENSO **describe y señala; no prescribe cambios**. La modificación, creación y depuración son un DLC aparte que usa el CENSO como base. Consecuencias: `criterios-propuestas.md` pasa a `criterios-puntos-revision.md`; el tipo `Mejora propuesta` desaparece; la matriz de regresión sale de las reglas del censo y queda para el DLC de modificación; la tabla maestra lleva “Objetos afectados y dependencias” y “Punto de revisión”.

### Contradicciones de v1 resueltas

| # | Contradicción v1 | Resolución v2 |
|---|---|---|
| C1 | 17 secciones (contrato) vs. 20 (README, reglas 34 y 29, checklist) vs. 23 (Consolidación); plantilla saltaba de 17 a 21 | Un solo contrato: sección 0 + secciones 1–19, numeración continua; el validador lo comprueba |
| C2 | Secciones “Elementos utilizados / no utilizados” obligatorias y eliminadas a la vez | Eliminadas; el uso vive en Matriz A y en el `estado_uso` de cada hoja |
| C3 | “Punto 13 — Elementos no utilizados” vs. sección 13 = Dependencias | Referencias renumeradas |
| C4 | “No crear un Excel independiente” vs. replicar en Excel | Se replica en Excel y en `censo.json` (R32) |
| C5 | Reglas 29, 30 y 31 duplicadas con contenido distinto | Reglas renumeradas R01–R47 sin repetidos |
| C6 | Anexo “Profundidad individual” A–H repetido casi literal | Integrado una vez en el ritual |
| C7 | Estados de uso distintos en ritual, reglas y hoja LEEME | Un catálogo (CAT-02); `Candidata a depuración` y `No eliminar` pasan a ser marcas, no estados |
| C8 | Resultados por clase con y sin `Pendiente` | CAT-04 con `Pendiente` |
| C9 | Estados del censo: 4 valores, más `Revisión incompleta`, más Borrador/En revisión/Validado | CAT-07 con 5 valores, iguales en las cuatro salidas |
| C10 | Tipo de censo libre en el validador | CAT-08 con 3 valores, validado |
| C11 | “No proponer modificaciones” vs. propuestas con matriz de regresión | Ver “Decisión de alcance” |
| C12 | Matriz C por tabla vs. por tabla × clase | Por tabla × clase |
| C13 | Hora del historial = hora del registro | `--fecha-hora-ejecucion` obligatorio |
| C14 | Ayuda de `--responsable-funcional` confusa sobre nombres | Eliminada la ambigüedad |
| C15 | Se citaba `GC - Flotillas - censo profundizado.md`, que no estaba en el paquete; el único ejemplo (GC - Leads MG) violaba las reglas | Ejemplo antiguo retirado; ver `examples/README.md` |
| C16 | Markdown autocontenido vs. “ver anexo técnico / ver Excel” | R32: ninguna salida remite a otra para un detalle obligatorio |
| C17 | Tablas de la plantilla con separadores de columnas incorrectos | Plantilla reescrita |
| C18 | `column_id` “No disponible” aunque TMDL expone `lineageTag` | CAT-15 fija `lineageTag` como ID de tabla, columna, medida y jerarquía |
| C19 | “No se evalúan dependencias fuera del PBIP” vs. uso de documentos externos | R05: externos solo como contexto `Inferido` y declarados |
| C20 | “Validar las 20 secciones” sin que el validador lo hiciera | El validador comprueba secciones 0–19 |
| C21 | La hoja LEEME del Excel tenía un tercer catálogo de estados | LEEME remite a `catalogos.md` |

### Agregado

- `ai-dlc/catalogos.md` con CAT-01 a CAT-15, incluida la tabla de IDs nativos por objeto.
- Sección 13 **Recursos, tema y presentación**: imágenes y logos con peso y dimensiones, tema, fuentes, textos visibles, metadatos del proyecto.
- Sección 12 separada para bookmarks, botones y navegación.
- Posición y tamaño obligatorios para cada visual.
- `censo.json` + `templates/censo.schema.json` como salida para agentes.
- Hojas nuevas: `Fuentes_conexiones`, `Columnas_afectadas_M`, `Tablas`, `Relaciones`, `Seguridad_roles`, `Medidas`, `Paginas`, `Bindings_visuales`, `Interacciones`, `Bookmarks`, `Botones_navegacion`, `Recursos_presentacion`, `Tema_textos`, `Hallazgos_revision`.
- Columnas `rev_V` … `rev_SEC`, `candidata_depuracion` y `proteccion` en `Inventario_columnas`.
- Columnas `census_id`, `Versión analizada`, `census_id anterior`, `Archivo de matrices`, `Archivo censo.json` y `Versión del ritual` en el historial.
- Validador: `--extraer-pbip`, `--pbip` (conciliación objeto por objeto), comprobación de secciones, IDs truncados, conteos aproximados, verbos de cambio, catálogos, coherencia Markdown–Excel–JSON, migración automática del historial v1.

### Retirado

- `ai-dlc/criterios-propuestas.md` (reemplazado).
- `examples/gc-leads-mg/censo.md` (formato v1 que contradecía las reglas).
- Hojas `Propuestas_IA` (→ `Hallazgos_revision`), `Tablas_relaciones` (→ `Tablas` + `Relaciones`), `Elementos_no_utilizados` y `Elementos_no_utilizados_detalle` (→ `estado_uso` en cada hoja + `Candidatas_depuracion`), `Fuentes_consultas_M_SQL` (→ `Fuentes_conexiones` + `Pasos_M_detallados`).

### Equivalencia de reglas v1 → v2

| v1 | v2 |
|---|---|
| 1 No asumir | R07 |
| 2 Evidencia | R08 |
| 3 No modificar | R01 |
| 4, 5 Uso y no uso | R21, R24 |
| 6 Vacíos | Ritual fase 4 |
| 7, 8 Propuestas | R43, R44 |
| 9 Técnico/funcional | R11 |
| 10 Inferencia | R11 |
| 11 Limitaciones | R10 |
| 12 Cierre | Checklist §19 |
| 13 IDs reales | R12 |
| 14 Rutas | R14 |
| 15 Clave compuesta | R13 |
| 16 Directa/secundaria | CAT-06 |
| 17 Conciliar por página | R18, R46 |
| Correos | R02 |
| 18 Responsables | R03 |
| 19–23 Historial y estado | R37–R41 |
| 24 Una columna por fila | R16 |
| 25 No inventar IDs | R15 |
| 26–28 Clases de dependencia | R22, R23 |
| 29 (1.ª) Clasificación | R21 |
| 30 (1.ª) Impacto sin inventar | R27 |
| 31 (1.ª) No autoriza eliminar | R27 |
| 32 Conciliar columnas | R18 |
| 33 Validación semántica | R09 |
| 34 Markdown autocontenido | R32, R33 |
| 35, 44 Preservar | R35 |
| 36 Inspección real | R10 |
| 37 Protección | R22, R24 |
| 29–31 (2.ª) Markdown + Excel | R32, R34, R36 |
| 38–43 Granularidad | R16–R20 |
| 45 Concordancia | R32 |
| 46–50 Validación y registro | R41, R42 |
| Anexo bookmarks | R28–R31 |
| Tabla maestra | R45, R46 |

## v1 — 2026-10

Versión inicial con anexos sucesivos.
