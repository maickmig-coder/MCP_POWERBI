# FLUJO OPERATIVO — CREACIÓN

```text
FASE 1 · INICIO ............................................................. 5 %
  Solicitud de BI nuevo → ¿es nuevo? (si parte de uno existente: reclasificar)
  Nombre exacto + correo de quien diseña + correo del dueño
  Crear README, levantamiento y fila en el registro central (02_censo)
  Crear carpeta de trabajo 01_ia\[BI]
  Actualizar la guía de filtros y formatos (guia_creacion.py)

FASE 2 · LEVANTAMIENTO ..................................................... 20 %
  ¿Trae un modelo, boceto o imagen? → sí: la propuesta parte de él · no: preguntas y propuesta de la IA
  ¿Qué quiere saber el cliente? → preguntas P1, P2…
  ¿De dónde vienen los datos? (Excel/CSV · DWH Athena · SQL de PSC u otra · otra)
  Perfil de los datos (consulta sin cambiar nada: filas, fechas, vacíos, valores de filtros)
  ¿KPIs definidos o propuestos desde la base? → aprobar
  ¿Gráficos definidos o propuestos según cada pregunta? → revisar que sean los adecuados → aprobar
  Filtro de fecha: ¿uno en jerarquía (Año → Mes → Día, por defecto) o Año, Mes y Día aparte?
  Demás filtros: los da el analista; la IA propone los que existen en la fuente (guía §3) → aprobar
  Alcance, criterios de aceptación, reglas de negocio

FASE 3 · FUENTES ........................................................... 35 %
  Excel/CSV ── ruta acordada → encabezados y tipos → parámetro RutaArchivo
  Athena/SQL ─ diccionario vigente → buscar fuente (tableros + catálogo)
               ├── Conexión ya usada en otro tablero → replicarla igual
               ├── Consulta SQL de otro tablero → usar tabla original o quitar sus filtros con decisión
               ├── Ambigua → mostrar opciones
               └── No encontrada → fuente nueva (datos no secretos o columnas)
             → columnas, datos personales y filtros de carga con el analista
             → modo simulación (ModoSimulacion · Sim_ / Real_ / Src_)
  Consultas escritas y revisadas por la IA

FASE 4 · MODELO ............................................................ 55 %
  Power BI cerrado → servidor de Power BI: modelo desde cero (es-CO · 1606 · solo medidas)
  Tablas, relaciones, calendario, Fecha De Actualización, medidas aprobadas → exportar a 01_ia (19 §3)

FASE 5 · PÁGINAS ........................................................... 80 %
  Power BI cerrado → la IA escribe [BI] - especificacion.json y ejecuta construir_reporte.py (regla 20)
  El analista abre, actualiza y revisa SIN GUARDAR · ajustes → a la especificación → reconstruir (no a mano en Power BI)
  Header (17 §2) · segmentaciones con ancho calculado (17 §4) · KPIs y gráficos (17 §3, 18)
  (Tablero abierto solo para consultar datos reales: 19 §5)

FASE 6 · VALIDACIÓN TÉCNICA ................................................ 90 %
  Revisión automática: revisar_tablero.py → [BI] - revision.md (regla 21); con un error no se entrega
  Checklist integral · sin referencias rotas · UTF-8 sin BOM
  Confirmar con el analista: «¿Damos por terminado el desarrollo para revisarlo juntos?»

FASE 7 · REVISIÓN DEL ANALISTA ............................................. 95 %
  El analista abre en Power BI Desktop, ingresa credenciales, guarda la conexión,
  (ModoSimulacion = false si aplica), actualiza y GUARDA UNA SOLA VEZ en 01_ia
  Verificar esquema real · conciliar cifras · ajustes · aprobación

FASE 8 · VERSIÓN Y CENSO (OBLIGATORIO, NO SE CANCELA) ..................... 100 %
  MOVER 01_ia\[BI] a 01_versiones\00_original\[BI] (PBIP + especificación, construcción y revisión; 01_ia queda vacía)
  Censo Inicial con el DLC del censo → actualiza el diccionario
  Ofrecer validación del censo con el dueño
  README y registro central al 100 % · publicación: la hace el analista
```

## Secuencia obligatoria

1. **Clasificación:** si el BI ya existe y el trabajo lo altera o depura, no continuar como creación.
2. **Trazabilidad:** solo los dos correos; README, levantamiento y registro central en `02_censo`.
3. **Avance:** informar el porcentaje al cerrar cada fase y cuando la persona lo pregunte; nunca subirlo por estimación.
4. **Preguntas antes que gráficos:** ningún KPI ni gráfico sin una pregunta del cliente que responda (`18_kpis_y_graficos.md`).
5. **Origen de los datos:** preguntarlo siempre; Excel por el camino sencillo, Athena/SQL por el diccionario (`16_diccionario_datos_y_simulacion.md`). No crear objetos en la base de datos; no editar el diccionario.
6. **Conexión:** la IA deja las consultas revisadas; en la revisión final el analista abre, ingresa credenciales, actualiza y guarda. Sin su confirmación la conexión no está verificada.
7. **Construcción (19):** desde cero, sin plantillas; modelo con el servidor y reporte escrito por la IA, siempre con Power BI cerrado; durante el desarrollo el analista abre, actualiza y revisa **sin guardar**; guarda una sola vez, en la revisión final.
8. **Formatos:** posiciones y tamaños de `17_diccionario_formatos.md`; la IA calcula el ancho de cada segmentación.
9. **Aprobaciones:** no convertir propuestas de IA en requisitos ni construir lo pendiente.
10. **Validación:** registrar pruebas y evidencia. No declarar que una prueba pasó si no fue ejecutada.
11. **Cierre:** versión `00_original` + censo `Inicial` obligatorios; sin censo el tablero queda en 95 % «Pendiente de censo».

## Cierre

`Listo para entrega` (100 %) solo cuando los criterios de aceptación están satisfechos, el analista verificó la conexión y aprobó, la versión `00_original` está guardada, el censo `Inicial` quedó registrado y el README y el registro central están al día. Los controles no aplicables se justifican.
