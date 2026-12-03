# AI-DLC — CREACIÓN

Versión V11.4.3 (2026-12-02).

## Propósito
Construir un BI nuevo **desde cero** que responda las preguntas del cliente, con fuentes, modelo, KPIs, gráficos,
filtros, diseño, validaciones y documentación trazables, avance en porcentaje y cierre con censo obligatorio. Kiro y
Claude Code siguen exactamente las mismas reglas y usan los mismos programas.

## Uso autónomo
Este DLC se usa solo para crear un BI nuevo. Si el trabajo parte de un BI existente, detenerse y clasificarlo como
Modificación o Depuración/Mejora según el objetivo. No usar este proceso para evadir el CENSO requerido en trabajos
sobre BI existentes.

## Forma de trabajar con el analista
- Español y lenguaje sencillo; los términos técnicos van al final como referencia.
- **Antes de modificar cualquier cosa, la IA propone el cambio y el analista decide.** Lo que el analista ya decidió
  en su mensaje se puede ejecutar.
- **No se escribe en la documentación sin autorización.** Lo nuevo que se prueba en un tablero de ensayo (piezas,
  formatos, reglas) primero se construye para que la persona lo revise en Power BI; solo con su aprobación se
  escribe en las reglas, plantillas y demás documentos. Mientras tanto solo se cambian los programas que hacen
  falta para la prueba, y se dice qué se documentará cuando se apruebe.
- Antes de escribir archivos del tablero, confirmar que el tablero está cerrado en Power BI Desktop.
- Informar el avance en % al cerrar cada fase.

## Disparadores
Frases que activan este proceso en Kiro y en Claude Code: `kiro/steering/disparadores-creacion.md` (menú de Creación,
«crear tablero …», «avance del tablero …», «actualiza guía de creación», «revisa tablero …», «cerrar tablero …»).

## Cómo se construye (resumen)

```text
Levantamiento aprobado
   │
   ├─ MODELO ── servidor de Power BI (powerbi-modeling), con Power BI cerrado ─────────── regla 19
   │            es-CO · compatibilidad 1606 · sin sumas automáticas · «Fecha y hora automáticas» apagada
   │            tablas de la fuente (o de simulación) · medidas aprobadas
   │            Calendario estándar · Fecha De Actualización con su medida
   │            → se guarda en 01_ia\[BI]\[BI].SemanticModel\definition
   │
   ├─ REPORTE ─ la IA escribe 01_ia\[BI]\[BI] - especificacion.json ──────────────────── regla 20
   │            y ejecuta construir_reporte.py (encabezado, filtros, KPI, gráficos, tema, logo)
   │
   ├─ REVISIÓN AUTOMÁTICA ─ revisar_tablero.py → [BI] - revision.md ─────────────────────── regla 21
   │            con un error no se entrega
   │
   └─ ANALISTA ─ en cada tanda: abre, actualiza y revisa SIN GUARDAR
                 ajustes → a la especificación → se reconstruye (no se arregla a mano en Power BI)
                 revisión final: credenciales, conexión real, actualiza y GUARDA UNA SOLA VEZ en 01_ia
```

Programas (desde la raíz `MCP_POWERBI`):

| Programa | Para qué | Comando |
|---|---|---|
| `scripts/guia_creacion.py` | Guía de filtros y formatos medida en los censos (al iniciar cada creación) | `python 00_dlc/02_ai_dlc_bi/01_Creacion/scripts/guia_creacion.py generar` |
| `scripts/construir_reporte.py` | Arma el reporte desde la especificación | `python 00_dlc/02_ai_dlc_bi/01_Creacion/scripts/construir_reporte.py construir --bi "01_bi/01_versiones/01_ia/[BI]"` |
| `scripts/revisar_tablero.py` | Revisión automática antes de entregar | `python 00_dlc/02_ai_dlc_bi/01_Creacion/scripts/revisar_tablero.py --bi "01_bi/01_versiones/01_ia/[BI]"` |

## Requisitos de un equipo o cuenta nueva

1. **Servidores MCP:**
   - Claude Code: `.mcp.json` (servidores `powerbi-modeling` y `microsoft-learn`); aprobarlos la primera vez que se
     abre el proyecto.
   - Kiro: `.kiro\settings\mcp.json`.
2. **Licencia del servidor de Power BI:** la debe aceptar una persona, después de leerla en
   https://go.microsoft.com/fwlink/?LinkId=2381247, y pedirle a la IA que la acepte. La IA no la acepta sola.
   Queda guardada por usuario de Windows en `%LOCALAPPDATA%\Microsoft\powerbi-authoring-mcp\config.json`. Después,
   reconectar el servidor o reiniciar Kiro / Claude Code.
   **Si no está aceptada**, la IA lo avisa de inmediato y guía a la persona paso a paso: enlace para leerla, escribir
   «acepto la licencia», la IA la registra y confirma, y si hace falta se reconecta el servidor (`CLAUDE.md` sección 5
   y `.kiro\steering\contexto-proyecto.md`). Mientras tanto se avanza en lo que no necesita el servidor.
3. **Python 3** y `pip install -r 00_dlc/02_ai_dlc_bi/01_Creacion/scripts/requirements.txt`.
4. **Power BI Desktop** en el equipo del analista, para abrir, ingresar credenciales, actualizar y revisar.
5. Para que la IA lo arme sola, el servidor de Power BI necesita el equipo Windows del analista. En un entorno en la
   nube sin Power BI ni Windows, el modelo se trabaja sobre los archivos TMDL (regla 19 §6) y las pruebas en Power BI
   las hace el analista en su equipo.

## Orden de lectura obligatorio
Las reglas comunes están en `../00_Base_Compartida/` (una sola base para Creación, Modificación y Depuración).

1. `../00_Base_Compartida/06_principios_y_controles.md`
2. `../00_Base_Compartida/01_rutas_y_censo.md`
3. `01_Reglas_del_Proceso/03_creacion.md`
4. `02_Plantillas/01_levantamiento_creacion.md`
5. `../00_Base_Compartida/18_kpis_y_graficos.md` (preguntas del cliente, KPIs y elección de gráficos)
6. `../00_Base_Compartida/16_diccionario_datos_y_simulacion.md` (origen de los datos; requiere el diccionario de
   `MCP_POWERBI\00_dlc\00_diccionario_datos` para Athena/SQL)
7. `../00_Base_Compartida/02_diseno_corporativo.md` y `../00_Base_Compartida/17_diccionario_formatos.md`
8. `../00_Base_Compartida/19_construccion_con_mcp.md` (modelo con el servidor, reporte escrito por la IA),
   `20_construccion_de_piezas.md` (cada pieza, Calendario, especificación y `construir_reporte.py`) y
   `21_revision_automatica.md` (`revisar_tablero.py`)
9. `guia/guia-filtros-y-formatos.md` (generada; regenerarla al iniciar)
10. `../00_Base_Compartida/03_integridad_validacion.md` y `04_archivos_y_encoding.md`
11. `../00_Base_Compartida/05_control_trazabilidad_tableros.md` y plantillas `10_plantilla_readme_tablero.md`,
    `11_plantilla_registro_central.md`, `12_plantilla_registro_cambio.md`
12. `../00_Base_Compartida/15_rendimiento_y_DAX.md` cuando aplique
13. `03_Flujo_y_Checklists/flujo_operativo.md` y `checklist_integral.md`

## Inicio obligatorio
1. Confirmar que se trata de un BI nuevo.
2. Confirmar nombre exacto y solicitar únicamente los dos correos: quien trabaja/diseña y quien solicita/es dueño.
3. Crear en `MCP_POWERBI\02_censo\[Nombre exacto BI]\` el `README.md` y el `[Nombre exacto BI] - levantamiento.md`;
   actualizar `02_censo\REGISTRO_CONTROL_TABLEROS.md`.
4. Crear la copia de trabajo en `MCP_POWERBI\01_bi\01_versiones\01_ia\[Nombre exacto BI]\`.
5. Regenerar la guía de filtros y formatos (`guia_creacion.py generar`).
6. Levantamiento en este orden: ¿modelo o boceto del analista? → preguntas del cliente → origen de los datos →
   perfil de los datos → KPIs (por tema) → gráficos → filtros (primero la forma del filtro de fecha).
7. Construir (modelo con el servidor, especificación, `construir_reporte.py`) informando el avance por fase.
8. Revisión automática (`revisar_tablero.py`): sin errores antes de entregar.
9. Confirmar con el analista el fin del desarrollo; el analista abre, ingresa credenciales, actualiza y revisa.
10. **Mover** la carpeta de `01_ia` (que queda vacía; no se copia) a la versión base `01_versiones\00_original\[Nombre exacto BI]\` (el PBIP con su especificación, su
    registro de construcción y su última revisión automática) y **censarla (tipo `Inicial`),
    obligatorio y sin opción de cancelarlo**.
11. Actualizar README y registro central al 100 %. La publicación la hace el analista.

## Reglas de bloqueo
- No construir como creación si la solicitud realmente es modificación/depuración de un BI existente.
- No desarrollar en `01_versiones` (ni en `00_original`); el trabajo ocurre en `01_ia`.
- No partir de plantillas ni copiar el PBIP de otro tablero: se arma desde cero (reglas 19 y 20).
- No escribir archivos del tablero con ese tablero abierto en Power BI Desktop.
- No arreglar el reporte a mano en Power BI: los ajustes van a la especificación y se reconstruye.
- No entregar al analista con errores en la revisión automática (regla 21).
- No elegir KPIs ni gráficos sin la pregunta del cliente que responden; no construir propuestas sin aprobación.
- No definir una conexión de Athena/SQL fuera del diccionario de datos vigente (salvo fuente nueva declarada); no
  copiar el SQL de otro tablero con sus filtros sin decisión.
- No dar por verificada una conexión sin la confirmación del analista; no guardar secretos o credenciales.
- No crear tablas ni vistas en la base de datos.
- No declarar listo con bloqueantes, validaciones sin ejecutar o sin el censo `Inicial` registrado.

## Estructura
- `../00_Base_Compartida/`: reglas transversales comunes a los tres procesos (16 fuentes, 17 formatos, 18 KPI y
  gráficos, 19 construcción con el servidor, 20 piezas, 21 revisión automática).
- `01_Reglas_del_Proceso/`: reglas específicas de creación.
- `02_Plantillas/`: levantamiento.
- `03_Flujo_y_Checklists/`: flujo por fases con avance y checklist integral (único).
- `scripts/`: `guia_creacion.py`, `construir_reporte.py`, `revisar_tablero.py` y `requirements.txt`.
- `guia/`: guía de filtros y formatos generada (no se edita a mano).
- `kiro/steering/`: disparadores para Kiro (copia instalada en `.kiro\steering\`; si se cambia aquí, volver a copiarla).
- `04_Control_de_Versiones/`: historial de auditoría y evolución.

## Alcance de diseño
Diseño corporativo V10.2 (`02_diseno_corporativo.md`) y posiciones exactas del diccionario de formatos
(`17_diccionario_formatos.md` 1.3):
- encabezado de 156 con el título, un separador de 2 px donde termina el título y la «Última actualización» con su
  línea, siempre pegada al separador;
- solo el logo Nebula de alta resolución;
- filtro de fecha siempre primero (por defecto Año → Mes → Día, abierto hasta el mes; o Año, Mes y Día aparte si el
  analista lo pide) y filtros oscuros de radio 6 con ancho calculado por la IA;
- gráficos de tiempo por «Mes Año»;
- cuerpo con organización flexible sin cantidades máximas (17 §3): KPI al centro repartidos a lo ancho, botones de navegación a la derecha uno debajo del otro, filtros en una sola fila salvo casos atípicos, filas de gráficos según el volumen de datos y página siempre de 1280 × 720 (si no cabe: más páginas o vistas con marcadores).

## Estado actual (2026-12-01)
- Pasos 1 a 5 del plan de puesta en marcha hechos: herramientas, prueba mínima, regla 19, piezas (regla 20 y
  `construir_reporte.py`) y revisión automática (regla 21 y `revisar_tablero.py`).
- Evidencia: tablero de ensayo «Ensayo MCP» (datos escritos a mano, sin conexión), aprobado por el equipo en Power BI
  Desktop. Era solo de prueba: se borró y se conserva en el historial de git (commit `07bf5e5`).
- Carpeta de trabajo: `01_bi\01_versiones\01_ia\[Nombre exacto BI]\` (se llamaba `01_kiro` hasta el 2026-12-01).
- Siguiente: primera creación real con un tablero **por definir**. Para empezar se necesitan el nombre, los dos
  correos (quien diseña y dueño) y el origen de los datos. «Cotizaciones» queda solo como referencia del diseño del
  cuerpo de la página.
- Decisiones de diseño aún abiertas: 4.17-2 (colores 6–8 del tema) y 4.17-3 (color de advertencia); se preguntan solo
  si el tablero los necesita.
