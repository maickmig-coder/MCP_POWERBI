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
- «¿Ya tienes un modelo, boceto o imagen de cómo te imaginas el tablero?»: `Sí (adjuntar o indicar ruta)` / `No`. Si lo trae, la propuesta parte de él, ajustada al diseño corporativo; diferencias con el boceto:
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

### 3.1 Perfil de los datos (regla 19 §5; antes de proponer KPI, gráficos y filtros)
- Cómo se consultó: `Excel` / `Tablero abierto con la conexión real, sin guardar` — fecha:
- Filas por tabla:
- Columna de fecha principal y rango (mínima – máxima); si no hay ninguna fecha, decirlo (17 §4.2):
- Columnas con vacíos o valores raros:
- Columnas candidatas a filtro: valores distintos y valor más largo (para el ancho, 17 §4.1):
- Totales de control (para cuadrar cifras al final):

## 4. KPIs
- ¿Los define el analista o se proponen desde los datos?: `Analista / Propuesta desde la base / Pendiente`

Los KPI se agrupan **por tema**: cada página muestra los de su tema (ej.: «Resumen clientes» lleva los KPI de clientes). Sin cantidad máxima: van al centro, repartidos a lo ancho (17 §3).

| KPI | Página / tema | Color del valor (`neutro` / `informativo` / `positivo` / `negativo`) | Cifra (`completa` / `resumida`, solo dinero) | Pregunta (P#) | Qué mide | Fórmula en palabras | Columnas | Granularidad | Periodo/filtros | Cómo se valida | Origen | Decisión | Correo |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | `Analista / IA` | `Aprobado / Rechazado / Pendiente` | |

- Reglas de negocio (fechas, estados, duplicados, nulos, monedas):
- Fuente de verdad para conciliar cifras:

## 5. Páginas y gráficos
- ¿Los define el analista o se proponen según las preguntas?: `Analista / Propuesta / Pendiente`

Organización flexible (17 §3): cada fila lleva los gráficos que necesite según el volumen de datos; si no cabe todo
sin verse saturado, se reparte en varias páginas, vistas con marcadores o las dos (17 §3.2).

| Página | Pregunta (P#) | Tipo de pregunta (18, sección 3) | Gráfico | Campos/medidas | Fila y peso del ancho (`columnas`) | Decisión | Correo |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

- Nota de la página (opcional: aclaración de una regla de negocio o fuente de los datos):
- Botones de navegación a otras páginas (a la derecha, uno debajo del otro; los que hagan falta, 17 §3):

| Página | Texto del botón | Página destino | Variante (`menu` / `primario` / `texto`) |
|---|---|---|---|
| | | | |

- Vistas con marcadores (17 §3.2): `de un gráfico` (botones que cambian solo ese lugar; ej.: mismo gráfico con otra medida) o `de hoja completa` (botones a la izquierda de los KPI que cambian todo el cuerpo); por cada una: página, lugar, texto de cada botón y gráficos de cada vista:
- Drill-through / tooltips / exportaciones:

## 6. Filtros del header (segmentaciones)

Primero va siempre el filtro de fecha, que pone el programa (17 §4.2). Preguntar: **«¿Cómo quieres el filtro de fecha:
uno solo en jerarquía (Año → Mes → Día) o tres filtros aparte (Año, Mes y Día)?»**
- Respuesta: `Jerarquía (por defecto)` / `Año, Mes y Día aparte` / `Sin filtro de fecha (la fuente no tiene ninguna fecha; excepción)` — correo de quien decidió:

Año, Mes y Día no se repiten como filtros sueltos. Aquí van los demás, en el orden de la jerarquía del diseño 4.2.

| Orden | Filtro | Campo (Tabla[columna]) | Propuesto por | Valor más largo (medido con el tablero abierto) | Ancho calculado (17, 4.1) | Decisión |
|---|---|---|---|---|---|---|
| 1 | Fecha (jerarquía) — o Año / Mes / Día aparte | `Calendario[Año]` → `[Mes]` → `[Día]` | Estándar (siempre) | Septiembre (10) | 175 (aparte: 110 / 145 / 110) | Según respuesta |
| 2 | | | `Analista / IA (existe en la fuente; referencia guía §3)` | | | |

## 7. Modelo semántico
- Granularidad de cada tabla:
- Hechos / dimensiones / claves:
- Relaciones (cardinalidad y dirección):
- Calendario estándar (regla 20 §3): `Sí` / `No (fuente sin fecha, decisión registrada)`; columna de fecha principal de los hechos que se une a `Calendario[Fecha]`:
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
- Carpeta movida de `01_ia` a `01_versiones\00_original\[BI]\` (con especificación, construcción y revisión; `01_ia` vacía):
- Censo `Inicial` registrado (obligatorio): census_id
- Validación del censo con el dueño: `Hecha / Pendiente (Modificación y Depuración bloqueadas hasta hacerla)`
- Publicación: a cargo del analista
- Estado final: `En construcción / Bloqueado / Pendiente de censo / Listo para entrega`
