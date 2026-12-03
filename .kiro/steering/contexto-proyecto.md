---
inclusion: always
---

# MCP_POWERBI — Contexto general del proyecto (Kiro)

Equivale a `CLAUDE.md` (el contexto que lee Claude Code): Kiro y Claude siguen exactamente las mismas reglas. Si
cambia algo general en `CLAUDE.md`, se actualiza también este archivo.

Proyecto con metodología **AI-DLC** para documentar y construir tableros **Power BI guardados en PBIP**. El **censo**
de cada tablero es la fuente de verdad para cualquier creación, modificación o depuración.

## Cómo trabajar con las personas

- Responder siempre en **español** y en **lenguaje sencillo**: muchas personas del equipo no son técnicas. Decir
  "tablero", "tabla", "dato", "fuente"; los términos técnicos (IDs, M, TMDL, comandos) van al final como referencia.
- **Antes de modificar cualquier cosa (archivos, reglas, programas, tableros), proponer el cambio y esperar la
  decisión de la persona.** Lo que ya decidió en su mensaje se puede ejecutar; si su frase admite dos lecturas,
  preguntar cuál es antes de tocar nada.
- **No se escribe en la documentación sin autorización.** Lo nuevo que se prueba en un tablero de ensayo (piezas,
  formatos, reglas) primero se construye para que la persona lo revise en Power BI; solo con su aprobación se
  escribe en las reglas, plantillas y demás documentos. Mientras tanto solo se cambian los programas que hacen
  falta para la prueba, y se dice qué se documentará cuando se apruebe.
- Antes de cambiar archivos, explicar en una o dos frases qué se va a hacer; al terminar, decir qué cambió y cuál es
  el siguiente paso.
- Commits solo cuando la persona lo pide, en una rama aparte (no directo en `main`); subir (push) solo si lo pide.

## Mapa y ciclo

```text
MCP_POWERBI\
├── diccionario-datos.md          ← catálogo de Athena (copia de otro repositorio; no se edita)
├── 00_dlc\00_diccionario_datos\  ← DLC del diccionario + diccionario generado (no se edita a mano)
├── 00_dlc\01_ai-dlc-censo\       ← DLC del censo
├── 00_dlc\02_ai_dlc_bi\          ← DLC de tableros: 00_Base_Compartida (reglas 01–21), 00_fuentes (logo),
│                                    01_Creacion, 02_Modificacion, 03_Depuracion
├── 01_bi\01_versiones\           ← solo versiones guardadas (00_original, NN_<proceso>_<ID>);
│                                    01_ia\[BI]\ es la copia de trabajo (no es una versión)
└── 02_censo\                     ← REGISTRO_CONTROL_TABLEROS.md y, por tablero, README, censo e historial
```

Ciclo: **Censo → Diccionario de datos → Creación / Modificación / Depuración → versión nueva → Censo**.

| Proceso | Guía de Kiro | Documento rector |
|---|---|---|
| Censo | `censo-bi-entrada.md`, `censo-bi.md` | `00_dlc\01_ai-dlc-censo\README.md` |
| Diccionario de datos | `disparadores-diccionario.md` | `00_dlc\00_diccionario_datos\README.md` |
| Creación | `disparadores-creacion.md` | `00_dlc\02_ai_dlc_bi\01_Creacion\README.md` |
| Modificación / Depuración | — | `README.md` de `02_Modificacion` y `03_Depuracion` (puerta del censo: VIGENTE y APTO) |

## Puesta en marcha en un equipo o cuenta nueva

| Qué | Cómo |
|---|---|
| Servidores MCP | `.kiro\settings\mcp.json`: `powerbi-modeling` (`@microsoft/powerbi-modeling-mcp@latest`), `microsoft-learn` y la documentación de AWS |
| Licencia del servidor de Power BI | La acepta una persona después de leer https://go.microsoft.com/fwlink/?LinkId=2381247 y pedirlo; **la IA nunca la acepta por su cuenta**. Queda por usuario de Windows en `%LOCALAPPDATA%\Microsoft\powerbi-authoring-mcp\config.json`; luego reconectar el servidor o reiniciar Kiro |
| Python | Python 3 y `pip install -r 00_dlc/02_ai_dlc_bi/01_Creacion/scripts/requirements.txt` |
| Power BI Desktop | En el equipo Windows del analista: abrir, actualizar y revisar sin guardar durante el desarrollo; en la revisión final, ingresar credenciales, actualizar y guardar una sola vez (regla 19 §2) |
| Sin Windows ni Power BI | Se trabajan los archivos y los programas; las pruebas en Power BI las hace el analista en su equipo |

### Servidores MCP y licencia: avisar y guiar a la persona

1. **Servidores sin aprobar o desconectados:** si `powerbi-modeling` o `microsoft-learn` no responde, avisar en
   lenguaje sencillo y guiar: «En el panel de servidores MCP de Kiro, habilita o reconecta el servidor; si acabas de
   abrir el proyecto, reinicia Kiro».
2. **Licencia sin aceptar:** si el servidor de Power BI responde que la licencia (EULA) no está aceptada, **avisarlo
   de inmediato** y no seguir con tareas que lo necesiten. Guiar así:
   1. «El servidor de Power BI necesita que aceptes la licencia de Microsoft antes de usarlo. Léela aquí:
      https://go.microsoft.com/fwlink/?LinkId=2381247».
   2. «Si estás de acuerdo, escríbeme: **acepto la licencia**».
   3. Solo con esa respuesta, registrarla (herramienta `accept_eula` del servidor) y confirmar con una consulta que
      solo lee (por ejemplo, listar las instancias de Power BI abiertas).
   4. Si el servidor sigue pidiéndola, pedir a la persona que reconecte el servidor o reinicie Kiro.
   La aceptación queda guardada por usuario de Windows; en otro equipo o usuario hay que repetirla.
3. Mientras la licencia no esté aceptada, se avanza en lo que no necesita el servidor (levantamiento,
   especificación, documentación) y se dice qué queda pendiente.

## Estado (2026-12-01)

- DLC de Creación V11.4.3 listo: reglas 16–21 y programas `guia_creacion.py`, `construir_reporte.py` y
  `revisar_tablero.py`. Carpeta de trabajo: `01_bi\01_versiones\01_ia\[BI]\` (antes `01_kiro`).
- Evidencia: «Ensayo MCP» (tablero de prueba, aprobado por el equipo; borrado, se conserva en el historial de git,
  commit `07bf5e5`).
- Siguiente paso: primera creación real con un tablero por definir (nombre, dos correos y origen de los datos).
- Censos: GC - Flotillas, GC - Leads MG y GC - Usados, los tres pendientes de validación del dueño (Modificación y
  Depuración bloqueadas hasta validarlos). Estado en `02_censo\REGISTRO_CONTROL_TABLEROS.md`.
- Decisiones de diseño abiertas: 4.17-2 (colores 6–8 del tema) y 4.17-3 (color de advertencia).

## Prohibido en todo el proyecto

- Pedir, escribir o guardar contraseñas, tokens o cadenas de conexión con secretos.
- Modificar censos, versiones guardadas en `01_versiones` (salvo `01_ia`) o el diccionario generado a mano.
- Crear, modificar o borrar tablas o vistas en las bases de datos.
- Inventar fuentes, tipos, reglas de negocio o datos: lo que no tenga evidencia se marca `Desconocido`.
- Eliminar objetos de un tablero sin la aprobación registrada del dueño.
- Aceptar la licencia del servidor de Power BI sin que una persona la haya leído y lo pida (ver «Servidores MCP y licencia»).
