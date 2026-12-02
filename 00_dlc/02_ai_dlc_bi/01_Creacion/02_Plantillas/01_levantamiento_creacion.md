# PLANTILLA — LEVANTAMIENTO DE BI NUEVO

Se guarda como `MCP_POWERBI\02_censo\[Nombre exacto BI]\[Nombre exacto BI] - levantamiento.md`.
Completar lo conocido; dejar explícito `Pendiente`, `No aplica` o `Por confirmar`. No inventar respuestas.

## 1. Identificación y avance
- Nombre exacto del BI:
- Título del header y su ancho calculado (`17_diccionario_formatos.md` 2.1; título corto solo si pasa de ~40 caracteres):
- Correo de quien trabaja/diseña:
- Correo de quien solicita/es dueño:
- Fecha de inicio:
- Avance: `5 % / 20 % / 35 % / 55 % / 80 % / 90 % / 95 % / 100 %` — fase actual:
- CENSO del BI: `No aplica` (BI nuevo) / `Reclasificar solicitud` si parte de un BI existente.
- Guía de filtros y formatos usada: `guia_id`
- Diccionario de datos usado: `diccionario_id` / `No aplica (solo Excel)`
- Ruta de trabajo: `MCP_POWERBI\01_bi\01_versiones\01_ia\[Nombre exacto BI]\`
- Especificación del reporte: `01_ia\[Nombre exacto BI]\[Nombre exacto BI] - especificacion.json` (regla 20)

## 2. Qué quiere saber el cliente
- ¿Qué decisiones va a tomar con el tablero?
- Público y frecuencia de uso:
- ¿Contra qué se compara? (periodo anterior, meta, otro centro…)

| # | Pregunta que debe responder el tablero | Prioridad |
|---|---|---|
| P1 | | |

- Alcance incluido:
- Fuera de alcance:
- Criterios de aceptación:
- Supuestos pendientes:

## 3. Origen de los datos

¿De dónde vamos a tomar los datos? (marcar todas las que apliquen)
- [ ] Excel / CSV
- [ ] DWH (Athena)
- [ ] Base SQL (indicar cuál: PSC u otra)
- [ ] Otra:

| Fuente | Tipo | Servidor/DSN, base y tabla — o ruta del archivo y hoja | Conexión | Origen del dato de conexión | Estado |
|---|---|---|---|---|---|
| | Excel / Athena / SQL / Otra | | `Replicada de [tablero]` / `Nueva` | `Diccionario (objeto_id)` / `Catálogo de Athena, sin uso previo` / `Encabezados del archivo` / `Esquema suministrado por [correo]` | `Escrita y revisada por la IA` / `Verificada por el analista [fecha]` |

- Columnas incluidas y excluidas (con motivo; datos personales solo con decisión registrada):
- Filtros de carga (qué filas se traen), decididos por el analista:
- Filtros de carga que usan otros tableros (solo referencia; decisión para este BI):
- Consultas SQL de otros tableros reutilizadas: filtros quitados / conservados (Paso 3.1 de la regla 16):
- Excel: ruta acordada, hoja o tabla, dueño del archivo, cada cuánto se reemplaza:
- Diferencias entre el diccionario y la conexión real (para reportar):
- Dependencias externas (tablas o archivos que aún no existen):
- No registrar contraseñas, tokens, secretos ni credenciales.

## 4. KPIs
- ¿Los define el analista o se proponen desde los datos?: `Analista / Propuesta desde la base / Pendiente`

| KPI | Pregunta (P#) | Qué mide | Fórmula en palabras | Columnas | Granularidad | Periodo/filtros | Cómo se valida | Origen | Decisión | Correo |
|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | `Analista / IA` | `Aprobado / Rechazado / Pendiente` | |

- Reglas de negocio (fechas, estados, duplicados, nulos, monedas):
- Fuente de verdad para conciliar cifras:

## 5. Páginas y gráficos
- ¿Los define el analista o se proponen según las preguntas?: `Analista / Propuesta / Pendiente`

| Página | Pregunta (P#) | Tipo de pregunta (18, sección 3) | Gráfico | Campos/medidas | Posición (17, sección 3) | Decisión | Correo |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

- Botones, navegación, marcadores:
- Drill-through / tooltips / exportaciones:

## 6. Filtros del header (segmentaciones)

Primero va siempre el filtro de fecha, que pone el programa (17 §4.2). Preguntar: **«¿Cómo quieres el filtro de fecha:
uno solo en jerarquía (Año → Mes → Día) o tres filtros aparte (Año, Mes y Día)?»**
- Respuesta: `Jerarquía (por defecto)` / `Año, Mes y Día aparte` — correo de quien decidió:

Año, Mes y Día no se repiten como filtros sueltos. Aquí van los demás, en el orden de la jerarquía del diseño 4.2.

| Orden | Filtro | Campo (Tabla[columna]) | Propuesto por | Valor más largo (medido con el tablero abierto) | Ancho calculado (17, 4.1) | Decisión |
|---|---|---|---|---|---|---|
| 1 | Fecha (jerarquía) — o Año / Mes / Día aparte | `Calendario[Año]` → `[Mes]` → `[Día]` | Estándar (siempre) | Septiembre (10) | 175 (aparte: 110 / 145 / 110) | Según respuesta |
| 2 | | | `Analista / IA (existe en la fuente; referencia guía §3)` | | | |

## 7. Modelo semántico
- Granularidad de cada tabla:
- Hechos / dimensiones / claves:
- Relaciones (cardinalidad y dirección):
- Calendario estándar (regla 20 §3): `Sí`; columna de fecha principal de los hechos que se une a `Calendario[Fecha]`:
- Tabla `Fecha De Actualización` con la medida `Última Actualización` en `AM/PM` (17, 2.3): `Sí`
- «Fecha y hora automáticas» apagada (regla 19 §3.1): `Sí`
- Medidas reutilizadas de otros censos:
- Transformaciones Power Query/SQL:
- Volumen aproximado:

## 8. Diseño
- Logo Nebula disponible en `00_dlc\02_ai_dlc_bi\00_fuentes\Logo_Nebula.png`:
- Excepciones al estándar solicitadas y aprobación:
- Decisiones abiertas del estándar, solo si este tablero las necesita: colores 6–8 del tema (4.17-2), color de advertencia (4.17-3):

## 9. Seguridad y operación
- RLS / perfiles:
- Sensibilidad de datos:
- Frecuencia de actualización:
- Notas para la publicación que hará el analista (puerta de enlace, ruta del Excel, credenciales administradas):

## 10. Registro de decisiones
| Fecha | Tema | Requisito o propuesta IA | Impacto/riesgo | Decisión | Correo decisor | Motivo |
|---|---|---|---|---|---|---|
| | | | | `Aprobado / Rechazado / Pendiente` | | |

## 11. Revisión y cierre
- Revisión automática (`revisar_tablero.py`, regla 21): fecha, resultado (`0 errores`) y avisos explicados al analista:
- Desarrollo terminado y confirmado con el analista (90 %): fecha
- Revisión del analista: conexión verificada, cifras conciliadas, ajustes (95 %): fecha
- Versión guardada en `01_versiones\00_original\[BI]\` (con especificación, construcción y revisión):
- Censo `Inicial` registrado (obligatorio): census_id
- Validación del censo con el dueño: `Hecha / Pendiente (Modificación y Depuración bloqueadas hasta hacerla)`
- Publicación: a cargo del analista
- Estado final: `En construcción / Bloqueado / Pendiente de censo / Listo para entrega`
