# 19. CONSTRUCCIÓN CON EL SERVIDOR DE POWER BI (MCP) — DESDE CERO

Versión: 1.3 (2026-12-02). Aplica a Creación y a todo lo nuevo que agregue Modificación.
Evidencia: ensayo «Ensayo MCP» (borrado; se conserva en el historial de git, commit `07bf5e5`) (2026-12-01). El tablero se armó desde cero: el modelo con el servidor y el
reporte escrito por la IA. Abrió, actualizó y guardó en Power BI Desktop sin errores.

**Regla base: Kiro y Claude arman el tablero desde cero.** No se parte de plantillas ni se copia el PBIP de otro
tablero. Los censos y la guía de creación son **evidencia de medidas y formatos**, no archivos para copiar.

---

## 1. Quién hace cada parte

| Parte del tablero | Quién | Con qué |
|---|---|---|
| Modelo: tablas, consultas M, parámetros (`ModoSimulacion`, `RutaArchivo`), columnas, tipos, medidas, relaciones, calendario, `Fecha De Actualización` | La IA | Servidor `powerbi-modeling` |
| Reporte: archivo `.pbip`, páginas, encabezado, segmentaciones, tarjetas, gráficos, tema, logo | La IA | Escribiendo los archivos PBIR (sección 4); el servidor **no** crea páginas ni gráficos |
| Abrir, actualizar y revisar en cada tanda (**sin guardar**); en la revisión final: ingresar credenciales, dejar la conexión real, actualizar y **guardar una sola vez** | El analista | Power BI Desktop |

## 2. Dos formas de trabajar

| Forma | Cuándo | Power BI Desktop | Cómo |
|---|---|---|---|
| **A. Archivos** (por defecto) | Construir el modelo y escribir el reporte | **Cerrado** | Servidor sin conexión sobre la carpeta del modelo + archivos del reporte |
| **B. Tablero abierto** | Consultar datos reales: largo de los valores de una segmentación (17 §4.1), cuadre de cifras, prueba de medidas | **Abierto** por el analista, con datos actualizados | El servidor se conecta a la instancia local. Las consultas solo leen |

Reglas que nunca cambian:
- **Mientras la IA cambia archivos, Power BI Desktop está cerrado.** Si está abierto y el analista guarda, borra lo
  que escribió la IA. Antes de cada escritura, la IA pide confirmar: «¿Tienes Power BI cerrado?». El programa de la
  regla 20 lo comprueba solo: se detiene si **ese** tablero está abierto (el título de la ventana de Power BI es el
  nombre del tablero); otros tableros abiertos no estorban.
- En la forma B, la IA **no cambia el modelo** salvo que el analista lo pida. Si lo cambia, el cambio vive en
  Desktop hasta que el analista guarde (Ctrl + S); avisarlo siempre.
- **El analista no guarda durante el desarrollo** (decisión 2026-12-02). Al terminar una tanda de cambios, la IA le
  pide abrir, actualizar y revisar **sin guardar** y cerrar sin guardar. Motivo: al guardar, Power BI reescribe los
  archivos del reporte (sube versiones y agrega datos propios) y el programa de la regla 20 ya no puede aplicar el
  siguiente ajuste sin forzar, con riesgo de borrar cambios.
- **Se guarda una sola vez, en la revisión final** (fase 7), después de la última construcción y de la última revisión
  automática: el analista ingresa credenciales, deja la conexión real (`ModoSimulacion = false` si aplica), actualiza,
  revisa cifras y guarda en `01_ia`.
- Si el analista guardó antes de tiempo, la IA le pregunta si hizo cambios a mano: si **no**, reconstruye con
  `--forzar`; si **sí**, primero los pasa a la especificación (o al modelo con el servidor) y después reconstruye.

## 3. Modelo con el servidor (forma A)

### 3.1 Tablero nuevo

1. `database_operations Create` (sin conexión): nombre del tablero, `compatibilityLevel` **1606**.
2. `model_operations Update`: `culture` **es-CO** y `sourceQueryCulture` **es-CO**. El servidor pone `en-US` si no se le
   indica. `discourageImplicitMeasures` **true** (sección 3.3).
3. `model_operations Rename` → `Model`, como los tableros censados. `model_operations Update` con la anotación
   `__PBI_TimeIntelligenceEnabled` = `0`: **apaga «Fecha y hora automáticas»** (decisión 2026-12-01). Si queda
   encendida, Power BI crea al guardar una tabla de fechas oculta por cada columna de fecha (`LocalDateTable_…`,
   `DateTableTemplate_…`), que satura el modelo y duplica el `Calendario`. Si aparecen, se borran con el servidor:
   primero su relación, después cada tabla.
4. Tablas, parámetros, medidas y relaciones con sus herramientas, incluidas `Fecha De Actualización` con su medida
   (17 §2.3) y el `Calendario` estándar (regla 20 §3). En las **tablas calculadas** (como el Calendario), el servidor
   sin Power BI abierto no calcula las columnas: se declaran una por una con su origen entre corchetes, y para quitar
   una columna se borra la tabla y se vuelve a crear. Siguen la regla 16: simulación con `Sim_` / `Real_`
   / `Src_` y `ModoSimulacion`, o el camino sencillo de Excel.
5. `database_operations ExportToTmdlFolder` →
   `01_ia\[Nombre exacto BI]\[Nombre exacto BI].SemanticModel\definition`.

### 3.2 Seguir trabajando un modelo que ya está en `01_ia`

`database_operations ImportFromTmdlFolder` sobre esa carpeta → cambios → `ExportToTmdlFolder`. El servidor recuerda
la ruta. Antes de importar, confirmar que Power BI está cerrado y que el analista guardó sus últimos cambios.

### 3.3 Solo medidas en los gráficos

En el ensayo, una tarjeta armada a mano tomó la **columna sumada automáticamente** en vez de la medida, aunque se veía
igual. Por eso:
- columnas numéricas con `summarizeBy: none`;
- modelo con `discourageImplicitMeasures: true`;
- cada KPI y gráfico usa una **medida** aprobada (`Measure` en el `visual.json`, nunca `Aggregation` sobre una columna).

### 3.4 Lo que Power BI hace solo al guardar (no lo escribe la IA)

- carpeta `.pbi\` (`localSettings.json`, `cache.abf`, `editorSettings.json`): local, no se versiona;
- anotaciones `PBI_QueryOrder` y `PBI_ProTooling`; quita el nombre de `database.tmdl`;
- sube el esquema de `report.json` a la versión de su Desktop y agrega `linguisticSchemaSyncVersion`;
- convierte los saltos de línea a LF.

## 4. Reporte escrito por la IA (PBIR)

### 4.1 Archivos mínimos (validados en el ensayo)

```text
[BI]\
├── [BI].pbip                                  pbipProperties 1.0.0 · artifacts → report.path
├── [BI].SemanticModel\
│   ├── .platform                              type SemanticModel · logicalId GUID nuevo
│   ├── definition.pbism                       versión 4.2
│   └── definition\  (database.tmdl, model.tmdl, tables\*.tmdl, relationships.tmdl)  ← servidor
└── [BI].Report\
    ├── .platform                              type Report · logicalId GUID nuevo
    ├── definition.pbir                        versión 4.0 · datasetReference.byPath "../[BI].SemanticModel"
    ├── StaticResources\RegisteredResources\   tema Nebula y logo (regla 20)
    └── definition\
        ├── version.json                       2.0.0
        ├── report.json                        themeCollection (obligatorio) · settings · resourcePackages
        └── pages\
            ├── pages.json                     pageOrder · activePageName
            └── [id página]\page.json          1280 × 720 · FitToPage · fondo #F6F6F5
                └── visuals\[id visual]\visual.json
```

### 4.2 Cómo se escriben

- **Versiones de esquema:** las **últimas publicadas por Microsoft** (se pueden validar): `report` 3.3.0, `page` 2.1.0,
  `pagesMetadata` 1.1.0, `visualContainer` 2.13.0, `definitionProperties` del reporte 2.0.0 (versión 4.0),
  `platformProperties` 2.0.0. El Power BI del equipo escribe versiones más nuevas al guardar (`report` 3.4.0,
  `visualContainer` 2.15.0) que Microsoft aún no publica; abre sin problema las publicadas y las sube solo.
  Revisar la lista cuando Microsoft publique versiones nuevas.
- **Identificadores:** página y visual con 20 caracteres hexadecimales, únicos en el tablero (el programa los
  calcula estables: la misma pieza conserva su identificador entre construcciones);
  `logicalId` con un GUID nuevo por tablero (nunca copiado de otro).
- **Texto:** UTF-8 sin BOM, saltos de línea LF, JSON con sangría de 2 espacios.
- **Campos:** cada `visual.json` usa solo tablas, columnas y medidas que existen en el modelo, con el nombre exacto.
- **Posiciones y formatos:** `17_diccionario_formatos.md`; colores y letras: `02_diseno_corporativo.md`; cómo se
  escribe cada pieza (encabezado, segmentación, tarjeta, gráficos, tema, logo): `20_construccion_de_piezas.md`.
- **Programa:** el reporte se escribe con `01_Creacion/scripts/construir_reporte.py` (regla 20), no a mano.

### 4.3 Revisión antes de entregar al analista

Antes de pedir al analista que abra el tablero se ejecuta la **revisión automática**
(`21_revision_automatica.md`, programa `revisar_tablero.py`): esquema oficial, modelo, campos, solo medidas,
encabezado y filtros, contraseñas y rutas personales, codificación y cambios fuera de la especificación. Con un solo
error el tablero **no se entrega**.

## 5. Consultas con el tablero abierto (forma B)

1. El analista abre el tablero y actualiza.
2. `connection_operations ListLocalInstances` → `Connect` a la instancia del tablero (comprobar el nombre).
3. Consultas DAX de solo lectura (`dax_query_operations`). Ejemplos:
   - el largo máximo de los valores de una segmentación, para calcular su ancho:
     `EVALUATE ROW("L", MAXX(VALUES(T[c]), LEN(T[c])))`;
   - totales para cuadrar con la fuente de verdad;
   - el **perfil de los datos** del levantamiento (antes de proponer KPI, gráficos y filtros): filas por tabla
     (`COUNTROWS`), fecha mínima y máxima, vacíos por columna, valores distintos y valor más largo de las columnas
     candidatas a filtro.
   Con Athena o SQL, el perfil necesita datos reales: el analista abre el tablero, pone `ModoSimulacion = false`,
   ingresa sus credenciales y actualiza, **sin guardar**; al terminar cierra sin guardar.
4. Registrar el resultado en el levantamiento; `Disconnect` al terminar.

## 6. Requisitos de las herramientas

- Servidor `powerbi-modeling` (`@microsoft/powerbi-modeling-mcp@latest`) en `.mcp.json` (Claude Code) y
  `.kiro\settings\mcp.json` (Kiro). Licencia de Microsoft aceptada en el equipo (queda guardada por usuario de Windows).
- Servidor `microsoft-learn`: documentación oficial de PBIR, TMDL y DAX cuando haya dudas de formato.
- Si el servidor de Power BI no responde, se trabaja directo sobre los archivos TMDL y se declara en el levantamiento.

## 7. Prohibido

- Partir de una plantilla o copiar archivos del PBIP de otro tablero (sí se pueden consultar como evidencia).
- Escribir archivos con Power BI Desktop abierto.
- Escribir contraseñas, tokens o cadenas de conexión con secretos en el modelo o el reporte.
- Crear, modificar o borrar tablas o vistas en las bases de datos.
- Dar por buena una consulta, una conexión o un gráfico que el analista no abrió y revisó.
