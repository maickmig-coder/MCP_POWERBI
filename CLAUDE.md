# MCP_POWERBI — Contexto del proyecto

Proyecto con metodología **AI-DLC** para documentar y construir tableros **Power BI guardados en PBIP**.
El **censo** de cada tablero es la fuente de verdad para cualquier creación, modificación o depuración.
Los mismos procesos los ejecuta también el agente **Kiro**; aquí se siguen exactamente las mismas reglas.

## Cómo hablar con las personas

- Responder siempre en **español** y en **lenguaje sencillo**: muchas personas del equipo no son técnicas.
  Decir "tablero", "tabla", "dato", "fuente"; dejar los términos técnicos (IDs, M, TMDL, comandos) como referencia al final.
- **Antes de modificar cualquier cosa (archivos, reglas, programas, tableros), proponer el cambio y esperar la
  decisión de la persona.** Lo que ya decidió en su mensaje se puede ejecutar; si su frase admite dos lecturas,
  preguntar cuál es antes de tocar nada.
- **No se escribe en la documentación sin autorización.** Lo nuevo que se prueba en un tablero de ensayo (piezas,
  formatos, reglas) primero se construye para que la persona lo revise en Power BI; solo con su aprobación se
  escribe en las reglas, plantillas y demás documentos. Mientras tanto solo se cambian los programas que hacen
  falta para la prueba, y se dice qué se documentará cuando se apruebe.
- Antes de cambiar archivos, explicar en una o dos frases qué se va a hacer.
- Al terminar, decir qué cambió y cuál es el siguiente paso natural.
- Commits: solo cuando la persona lo pide, en una rama aparte (no directo en `main`); subir (push) solo si lo pide.

## Mapa de carpetas (raíz `C:\dev\MCP_POWERBI`)

```text
MCP_POWERBI\
├── diccionario-datos.md         ← catálogo de Athena (copia del repo nbp033-ingenieria-inversa-tableros); no se edita
├── 00_dlc\
│   ├── 00_diccionario_datos\    ← DLC del diccionario + diccionario generado (este último no se edita a mano)
│   ├── 01_ai-dlc-censo\         ← DLC del censo
│   └── 02_ai_dlc_bi\            ← DLC de tableros
│       ├── 00_Base_Compartida\  ← reglas comunes a Creación, Modificación y Depuración (una sola copia)
│       ├── 00_fuentes\Logo_Nebula.png
│       ├── 01_Creacion\ · 02_Modificacion\ · 03_Depuracion\
├── 01_bi\01_versiones\                      ← SOLO versiones guardadas: nunca se edita un PBIP aquí
│   ├── 00_original\[Nombre exacto BI]\      ← primera versión aprobada
│   ├── NN_<proceso>_<ID>\[Nombre exacto BI]\ ← versiones siguientes (01_modificacion_MOD-001…)
│   └── 01_ia\[Nombre exacto BI]\          ← copia de trabajo: aquí se construye (NO es una versión)
└── 02_censo\
    ├── REGISTRO_CONTROL_TABLEROS.md         ← registro central de tableros
    └── [Nombre BI]\
        ├── README.md                        ← historial de trabajo del tablero
        └── [Nombre BI] - censo.md           ← un censo por tablero
```

Ciclo: **Censo → Diccionario de datos → Creación / Modificación / Depuración → versión nueva → Censo**.
Rutas, versiones y puerta del censo de los tres procesos: `00_dlc\02_ai_dlc_bi\00_Base_Compartida\01_rutas_y_censo.md`.

---

## 1. Censo — `00_dlc\01_ai-dlc-censo`

**Qué es:** la "radiografía" de un tablero: fuentes, transformaciones, modelo, columnas, medidas, visuales,
filtros, bookmarks, reglas de negocio, hallazgos y candidatos a depuración. Un tablero a la vez.

**Antes de censar:** leer el `README.md` de esa carpeta; es el documento rector y define el ritual vigente
(versión 2.3.14, con su script `censo.py`). Guías de Kiro instaladas en `.kiro\steering\`; si se cambia una guía en
`00_dlc\01_ai-dlc-censo\kiro\`, volver a copiarla allí.

Reglas que nunca cambian:
- Pedir **dos correos** antes de leer el PBIP: quién realiza el censo y quién es dueño del tablero.
- El PBIP se lee, **nunca se modifica**.
- Resultado solo en **Markdown**: `02_censo\[Nombre BI]\[Nombre BI] - censo.md`, más su historial.
- Cada versión nueva del PBIP se censa **completa**; las diferencias entre versiones van en un archivo de cambios aparte.
- Si quien censa no es el dueño, el estado queda «Completado pendiente de validación» hasta que el dueño confirme
  las reglas inferidas y los pendientes. Modificación y depuración quedan **bloqueadas** hasta esa confirmación.
- El censo **no autoriza eliminar** nada; solo lista candidatos con evidencia.
- No registrar credenciales.
- La sección 3 documenta **todas** las fuentes (R61–R63): cada base comparada columna por columna con el catálogo de
  Athena, el contenido de las tablas escritas a mano y las tablas de fecha automáticas con su columna de origen. En la
  sección 14 se revisan las reglas de conjunto (R64), por ejemplo un tablero repartido en una página por segmento.

Al cerrar un censo (`registrar`), el propio censo actualiza el diccionario de datos (R60); no pedir «actualiza
censos» aparte. Si `registrar` muestra «AVISO (R60)», informarlo y sugerir «actualiza censos» para repetirlo.

**¿El censo describe el tablero final?** Lo responde `censo.py vigencia` (R53): el censo debe ser de la última
versión guardada en `01_versiones` y su huella debe coincidir. La copia de trabajo `01_ia` no cuenta como versión
y no se puede censar (R54): primero se guarda como versión `NN_<proceso>_<ID>`.

---

## 2. Diccionario de datos — `00_dlc\00_diccionario_datos`

**Qué es (v2.4.2):** un inventario armado con **todos** los censos: conexiones (tipo y servidor), tablas y columnas
(tipo real, nombre en cada tablero, posible dato personal) y qué tableros usan cada tabla con sus filtros de carga.
La estructura real (columnas y tipos antes de los ajustes de cada tablero) sale del catálogo de Athena:
`diccionario-datos.md` en la raíz del proyecto, copia del repositorio `nbp033-ingenieria-inversa-tableros`
(ruta relativa en `00_dlc\00_diccionario_datos\config.json`; solo lectura). Si el catálogo no se encuentra,
`actualizar` se detiene en vez de degradar los tipos. Si una tabla no está en el catálogo (fuente aún no migrada),
sale del censo y se marca. Los censos que no describen el tablero final se marcan «NO describe el tablero final». La búsqueda («busca fuente») y la versión de práctica alcanzan
**todo el catálogo**, incluidas tablas que ningún tablero usa todavía: tenerlas presentes en cada creación nueva.
Se genera en `00_dlc\00_diccionario_datos`. Deja una "versión de práctica" de cada tabla (mismas columnas, sin datos
ni contraseñas) para que Creación construya y cambie a la conexión real al final. Sin revisión de la IA ni cierre
formal: se actualiza solo al cerrar cada censo; «actualiza censos» queda para repetirlo o incorporar un catálogo nuevo.
Si varios tableros usan la misma tabla, aparece una sola vez con la unión de sus columnas y qué tablero usa cada una
(detalle en el README del diccionario).

Documentos: `ai-dlc/menu-diccionario.md` (menú de 4 opciones), `ai-dlc/disparadores.md` (qué hacer en cada opción).

Comando base (desde la raíz; en Windows puede ser `py` en vez de `python`):

```bash
python 00_dlc/00_diccionario_datos/scripts/diccionario.py <comando> --censos 02_censo --salida 00_dlc/00_diccionario_datos
```

**Regla obligatoria:** antes de responder cualquier pregunta sobre fuentes, ejecutar `estado`.
Si no es `AL_DIA` (censo nuevo, modificado o eliminado), ejecutar primero `actualizar --correo-ejecutor <correo>`
(pedir el correo una vez por sesión, explicando que es para dejar registro). Nunca responder sobre fuentes de
memoria ni desde un censo individual.

Los disparadores y el menú completo están en el archivo importado a continuación; aplicarlos igual que Kiro:

@00_dlc/00_diccionario_datos/kiro/steering/disparadores-diccionario.md

---

## 3. Creación de tableros nuevos — `00_dlc\02_ai_dlc_bi\01_Creacion`

**Qué es:** el proceso para construir un tablero **nuevo**. Antes de empezar, leer el `README.md` de la carpeta de
Creación (`00_dlc\02_ai_dlc_bi\01_Creacion\README.md`) y seguir su orden de lectura. Las reglas comunes están en
`00_dlc\02_ai_dlc_bi\00_Base_Compartida\`.

Reglas clave (V11.4.3):
- Solo para tableros nuevos. Si se parte de un tablero existente, detenerse: es Modificación o Depuración.
- Pedir **dos correos**: quién trabaja y quién solicita / es dueño.
- Crear en `02_censo\[Nombre BI]\` el `README.md` y el `[Nombre BI] - levantamiento.md`; actualizar
  `02_censo\REGISTRO_CONTROL_TABLEROS.md`. Al iniciar, regenerar la guía de filtros y formatos (`guia_creacion.py`).
- Construir **solo** en `01_bi\01_versiones\01_ia\[Nombre BI]\`. Informar el **avance en %** al cerrar cada fase
  (5 · 20 · 35 · 55 · 80 · 90 · 95 · 100).
- **Levantamiento en este orden:** ¿trae modelo, boceto o imagen? (si sí, la propuesta parte de él) → preguntas
  del cliente → origen de los datos → perfil de los datos (consulta sin cambiar nada) → KPIs (agrupados por tema) (los da el analista o se
  proponen desde las columnas de la fuente) → gráficos (el adecuado para cada pregunta, `18_kpis_y_graficos.md`) →
  filtros (los da el analista; la IA propone los que existen en la fuente, con la guía como referencia).
- **Fuentes** (`16_diccionario_datos_y_simulacion.md`): preguntar siempre «¿De dónde vamos a tomar los datos: Excel o
  CSV, el DWH (Athena), una base SQL (p. ej. la de PSC) u otra?». Excel → camino sencillo (ruta acordada, parámetro
  `RutaArchivo`, sin simulación). Athena/SQL → diccionario («consulta diccionario»), replicar la conexión si otro
  tablero ya la usa, decidir columnas, datos personales y filtros de carga (nada se hereda en silencio; el SQL de otro
  tablero no se copia con sus filtros), construir en simulación (`ModoSimulacion`, `Sim_` / `Real_` / `Src_`).
  Fuente nueva → datos de conexión **sin contraseñas** o las columnas. La IA deja las consultas revisadas; **en la
  revisión final el analista abre, ingresa credenciales, guarda la conexión, actualiza** y guarda en `01_ia`.
- **El analista no guarda durante el desarrollo** (regla 19 §2): en cada tanda abre, actualiza y revisa sin guardar;
  guarda una sola vez, en la revisión final. Si guardó antes, preguntar si hizo cambios a mano: si no, reconstruir con
  `--forzar`; si sí, pasarlos primero a la especificación.
- **Diseño V10.2** (`02_diseno_corporativo.md`) y **posiciones exactas** (`17_diccionario_formatos.md`): header
  `#323131` de 156 de alto; el separador va donde termina el título y «Última actualización» siempre pegada al
  separador; **solo logo Nebula**, sin otros logos; segmentaciones **oscuras** (`#474747`, borde `#323131`, texto blanco), alto 69, **radio 6**, ancho que la
  IA calcula por los caracteres del dato; botones radio 6; letras en pt con el número del diseño; tema
  `Tema_1_BI_Nebula` escrito desde cero con `good` `#4B8435` y `bad` `#B53737`; cuerpo con organización flexible,
  sin cantidades máximas (17 §3): KPI al centro repartidos a lo ancho, botones de navegación a la derecha uno debajo
  del otro, filtros en una sola fila salvo casos atípicos, filas de gráficos según el volumen de datos y página
  siempre de 1280 × 720 (si no cabe: más páginas o vistas con marcadores).
- Solo siguen pendientes del diseño 4.17-2 (colores 6–8) y 4.17-3 (color de advertencia): se preguntan si el
  tablero los necesita.
- Ninguna propuesta de IA (KPI, gráfico, filtro) se aplica sin aprobación.
- **Cierre:** revisión automática sin errores (`revisar_tablero.py`) → confirmar con el analista el fin del
  desarrollo → revisión del analista → mover la carpeta de `01_ia` a `00_original`, sin copiarla (el PBIP con `[BI] - especificacion.json`,
  `[BI] - construccion.json` y `[BI] - revision.md`) → **censo `Inicial` obligatorio, sin opción de cancelarlo** →
  ofrecer validación con el dueño. La publicación la hace el analista. No declarar listo con bloqueantes,
  validaciones sin ejecutar o sin censo.
- **Construcción desde cero** (`19_construccion_con_mcp.md`), sin plantillas ni copias de otro tablero: el modelo
  con el servidor `powerbi-modeling` (`.mcp.json` para Claude Code, `.kiro\settings\mcp.json` para Kiro) y el reporte
  escrito por la IA en los archivos; siempre con Power BI Desktop **cerrado** mientras la IA escribe.
- **Piezas** (`20_construccion_de_piezas.md`): el reporte lo arma `construir_reporte.py` desde
  `[BI] - especificacion.json`; `Calendario` estándar, filtro de fecha siempre primero (por defecto en jerarquía
  Año → Mes → Día abierta hasta el mes; en el levantamiento se pregunta si lo prefieren como Año, Mes y Día aparte;
  no se repiten como filtros sueltos; solo si la fuente no tiene fecha, el analista puede decidir «sin filtro de
  fecha»), gráficos de tiempo por «Mes Año» («Ene 26»), logo Nebula de alta
  resolución 121 × 29.
- **«Fecha y hora automáticas» apagada** en todo modelo nuevo (`__PBI_TimeIntelligenceEnabled = 0`): satura el
  tablero con tablas de fecha ocultas; el `Calendario` estándar las reemplaza.
- **Revisión automática** (`21_revision_automatica.md`): `revisar_tablero.py` antes de pedir al analista que abra
  el tablero; con un error no se entrega.
- Los ajustes del analista van a la especificación y se reconstruye; no se arreglan a mano en Power BI.

Disparadores y menú de Creación (aplicarlos igual que Kiro):

@00_dlc/02_ai_dlc_bi/01_Creacion/kiro/steering/disparadores-creacion.md

---

## 4. Modificación y Depuración — `00_dlc\02_ai_dlc_bi\02_Modificacion` y `03_Depuracion`

Antes de empezar, leer el `README.md` del proceso y seguir su orden de lectura.

- **Puerta del censo:** `censo.py vigencia` debe dar **VIGENTE** (el censo describe el tablero final) y **APTO**
  (validado por el dueño). Si no: `BLOQUEADO — CENSO REQUERIDO / DESACTUALIZADO / SIN VALIDAR`.
- Pedir **dos correos**; continuar el README del tablero en `02_censo\[Nombre BI]\README.md` y el registro central.
- Copia de trabajo en `01_ia` desde la última versión guardada; ejecutar solo lo aprobado.
- **Cierre:** guardar la versión nueva `01_versiones\NN_modificacion_<ID>\` o `NN_depuracion_<ID>\` y censarla
  (tipo `Actualización`, `--origen "DLC de … <ID>"`); el trabajo no se cierra sin ese censo.
- **Modificación** usa el diccionario (regla 16) si agrega fuentes; conserva el diseño existente y aplica V10 a lo nuevo.
- **Depuración solo depura:** no agrega fuentes, tablas, columnas de origen, páginas ni visuales, y no rediseña.

---

## 5. Puesta en marcha en un equipo o cuenta nueva

Lo que una sesión nueva (otro equipo, Claude Code en la nube o una cuenta empresarial) necesita saber:

| Qué | Cómo |
|---|---|
| Servidores MCP | `.mcp.json` (Claude Code): `powerbi-modeling` (`@microsoft/powerbi-modeling-mcp@latest`) y `microsoft-learn`. Kiro: `.kiro\settings\mcp.json`. Aprobarlos al abrir el proyecto |
| Licencia del servidor de Power BI | La acepta una persona después de leer https://go.microsoft.com/fwlink/?LinkId=2381247 y pedirlo; **la IA nunca la acepta por su cuenta**. Queda por usuario de Windows en `%LOCALAPPDATA%\Microsoft\powerbi-authoring-mcp\config.json`; luego reconectar el servidor |
| Python | Python 3 y `pip install -r 00_dlc/02_ai_dlc_bi/01_Creacion/scripts/requirements.txt` (`jsonschema`) |
| Power BI Desktop | En el equipo Windows del analista: abrir, actualizar y revisar sin guardar durante el desarrollo; en la revisión final, ingresar credenciales, actualizar y guardar una sola vez |
| Sin Windows ni Power BI (nube) | Se trabajan los archivos (TMDL, especificación, documentación) y los programas; el servidor de Power BI puede no estar disponible (regla 19 §6) y las pruebas en Power BI las hace el analista en su equipo |
| Memoria de la IA | No viaja entre equipos: las preferencias del equipo están escritas en este archivo y en los README |
| Kiro | Lee `.kiro\steering\`: `contexto-proyecto.md` (este mismo contexto general, siempre), censo, diccionario y creación. Si cambia algo de este archivo que también aplica a Kiro, actualizar `contexto-proyecto.md` |

### Servidores MCP y licencia: avisar y guiar a la persona

1. **Servidores sin aprobar:** si el servidor `powerbi-modeling` o `microsoft-learn` no está disponible, avisar en
   lenguaje sencillo y guiar: «Al abrir el proyecto, Claude Code (o Kiro, en su panel de servidores MCP) pide aprobar
   los servidores del proyecto; apruébalos y, si ya estaba abierto, reinicia o reconecta el servidor».
2. **Licencia sin aceptar:** si el servidor de Power BI responde que la licencia (EULA) no está aceptada, **avisarlo
   de inmediato** y no seguir con tareas que lo necesiten. Guiar así:
   1. «El servidor de Power BI necesita que aceptes la licencia de Microsoft antes de usarlo. Léela aquí:
      https://go.microsoft.com/fwlink/?LinkId=2381247».
   2. «Si estás de acuerdo, escríbeme: **acepto la licencia**».
   3. Solo con esa respuesta, la IA la registra (herramienta `accept_eula` del servidor) y confirma con una consulta
      que solo lee (por ejemplo, listar las instancias de Power BI abiertas).
   4. Si el servidor sigue pidiéndola, pedir a la persona que reconecte el servidor o reinicie Claude Code / Kiro.
   La aceptación queda guardada por usuario de Windows; en otro equipo o usuario hay que repetirla.
3. Mientras la licencia no esté aceptada, se puede avanzar en lo que no necesita el servidor (levantamiento,
   especificación, documentación) y se dice qué queda pendiente.

Estado al 2026-12-01 (rama `main` del repositorio remoto):
- DLC de Creación V11.4.3 listo para la primera creación real: reglas 16–21, programas `guia_creacion.py`,
  `construir_reporte.py` y `revisar_tablero.py`. La carpeta de trabajo es `01_bi\01_versiones\01_ia\[BI]\`
  (antes `01_kiro`).
- Evidencia: «Ensayo MCP» (tablero de prueba con datos escritos a mano, aprobado por el equipo; borrado, se conserva
  en el historial de git, commit `07bf5e5`).
- Siguiente paso: primera creación real con un tablero **por definir** (pedir el nombre, los dos correos y el origen
  de los datos). «Cotizaciones» queda solo como referencia del diseño del cuerpo de la página.
- Censos registrados: GC - Flotillas, GC - Leads MG, GC - Usados (en `02_censo`), los tres «pendiente de validación
  del dueño»: Modificación y Depuración bloqueadas hasta que cada dueño valide. Estado de cada uno en
  `02_censo\REGISTRO_CONTROL_TABLEROS.md` y en el `README.md` de su carpeta.
- Decisiones de diseño abiertas: 4.17-2 (colores 6–8) y 4.17-3 (color de advertencia).

---

## Prohibido en todo el proyecto

- Pedir, escribir o guardar contraseñas, tokens o cadenas de conexión con secretos.
- Modificar censos, versiones guardadas en `01_versiones` (salvo `01_ia`) o el diccionario generado a mano.
- Crear, modificar o borrar tablas o vistas en las bases de datos.
- Inventar fuentes, tipos, reglas de negocio o datos: lo que no tenga evidencia se marca `Desconocido`.
- Eliminar objetos de un tablero sin la aprobación registrada del dueño.
- Aceptar la licencia del servidor de Power BI sin que una persona la haya leído y lo pida (sección 5).
