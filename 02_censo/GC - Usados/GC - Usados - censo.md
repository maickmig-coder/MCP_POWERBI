# 0. Control obligatorio previo

- **Correo de quien realiza el CENSO:** miguel.b@nebula.com.co
- **Correo del dueño/responsable del tablero:** loana@nebula.com.co

Ambos correos se registraron antes de leer el PBIP (R02).

---

# Censo BI — GC - Usados

> Estado: Completado pendiente de validación
>
> census_id: 20261124T184949-gc-usados
>
> Fecha y hora de ejecución: 2026-11-24T18:49:49-05:00
>
> Versión analizada: 00_original
>
> Huella del PBIP: sha256:e31e46ac50cd98b382c1e63384be6ed0b7a6c18b32eb384be10b99a9b47b79ce (361 archivos)
>
> Tipo de CENSO: Inicial
>
> Versión del ritual: 2.3.14

Convenciones de todo el documento: los IDs son nativos y completos (CAT-15); `—` = no aplica o no disponible; las rutas de evidencia se indican una vez por tabla, relativas a la carpeta del BI. Cada dato aparece en un solo lugar; las demás secciones lo citan por su ID.

---

# 1. Identificación

| Campo | Valor |
|---|---|
| census_id | 20261124T184949-gc-usados |
| census_id del censo anterior | No aplica |
| Nombre BI | GC - Usados |
| Archivo .pbip | GC - Usados.pbip |
| Área | Comercial: vehículos usados y mercado de traspasos (Inferido: nombre del BI, filtro de página `Tipo = Usados` y fuentes de inventario VO) |
| Tecnología | Power BI PBIP — reporte PBIR, modelo TMDL, compatibilityLevel 1606 |
| Repositorio | No identificado en el PBIP |
| Ambiente | No identificado en el PBIP |
| Archivos de salida | `GC - Usados - censo.md`, `historial-censos.md` |

# 2. Objetivo y alcance

## 2.1 Objetivo del BI

El tablero muestra, para los vehículos usados, las unidades entregadas a clientes, el inventario, los vehículos facturados no entregados, la recurrencia de los clientes y la comparación de las entregas con los traspasos de Finandina y las matrículas del RUNT. Quién lo consume no está en el PBIP (V-A02). Grano (Inferido, no se vieron datos): una fila por entrega, por vehículo en inventario o por traspaso, según la tabla (5.1); los filtros de carga dejan datos desde 2024 o 2025 según la tabla (14). Certeza: Inferido.

## 2.2 Pregunta central

¿Cuántos vehículos usados se entregan, cuánto inventario hay, qué tan recurrentes son los clientes y cómo se comparan las entregas con los traspasos y matrículas del mercado?

## 2.3 Alcance del censo

Lectura de solo lectura de todo el PBIP con `scripts/censo.py borrador`: modelo TMDL (tablas, columnas, medidas, relaciones, jerarquías, roles, particiones M), reporte PBIR (páginas, visuales, bindings, filtros, interacciones, bookmarks, botones, recursos y tema), contenido de las tablas embebidas y comparación de cada fuente con su estructura real en el catálogo de Athena (3.2). No incluye datos de las bases (filas), el servicio Power BI ni consumidores externos.

## 2.4 Fuentes inspeccionadas

| Elemento | Ruta | Objetos leídos |
|---|---|---:|
| Tablas TMDL | GC - Usados.SemanticModel/definition/tables/ | 52 |
| Relaciones | GC - Usados.SemanticModel/definition/relationships.tmdl | 45 |
| Roles | GC - Usados.SemanticModel/definition/roles/ | 1 |
| Páginas | GC - Usados.Report/definition/pages/ | 9 |
| Visuales | GC - Usados.Report/definition/pages/*/visuals/ | 271 |
| Bookmarks | GC - Usados.Report/definition/bookmarks/ | 10 |
| Recursos | GC - Usados.Report/StaticResources/ | 3 |

# 3. Fuentes de datos y conexiones

Todas las tablas del modelo con su origen: bases de datos, tablas escritas a mano (embebidas), tablas calculadas y tablas de fecha automáticas. 3.2 compara cada base con su estructura real; 3.3 muestra el contenido de las tablas embebidas; 3.4 detalla las tablas de fecha automáticas; 3.5 inventaría el código desactivado (comentado), con sus conexiones (R61–R63).

## 3.1 Fuentes y conexiones

Evidencia: particiones en `GC - Usados.SemanticModel/definition/tables/<Tabla>.tmdl`.

| fuente_id | Tabla del modelo | Partición | Modo | Tipo | Conector | Servidor, base o archivo | Navegación |
|---|---|---|---|---|---|---|---|
| F01 | _Medidas | _Medidas | import | Tabla embebida | Tabla embebida vacía (sin filas; 3.3) | Escrita a mano en el PBIP | — |
| F02 | buybags_view | buybags_view | import | Origen | AmazonAthena.Databases | DSN `Athena_ODBC2` | AwsDataCatalog / batuu_backend_db / buybags_view |
| F03 | CustodioCompras | CustodioCompras | import | Origen (PowerPlatform.Dataflows) | PowerPlatform.Dataflows | Área de trabajo `b2ee365d-2f16-431d-a22b-a3d39f915104` · flujo de datos `b8a56a41-261b-47ff-8085-1fc406ba92de` · entidad `Custodio` | b2ee365d-2f16-431d-a22b-a3d39f915104 / b8a56a41-261b-47ff-8085-1fc406ba92de / Custodio |
| F04 | entregas_totales | entregas_totales | import | Origen | AmazonAthena.Databases | DSN `Athena_ODBC2` | AwsDataCatalog / bi_materialized_data / entregas_totales |
| F05 | FacturadosNoEntregadosVN_VO | FacturadosNoEntregadosVN_VO | import | Origen | Sql.Database · consulta SQL nativa (4.5; tablas que lee en 3.2) | Servidor `USCVMCPSCB-10\PSCNOMINABD3` · base `pscservice_db` · el SQL lee además la base `DBMLC_0190` del mismo servidor · además usa `Consignados` (F17) | — |
| F06 | FECHA ACTUALIZACIÓN | FECHA ACTUALIZACIÓN | import | Calculada en Power Query | Sin conector | No lee ninguna fuente: la consulta calcula su valor (fecha y hora del momento de la actualización) | — |
| F07 | Inventario VO | Inventario VO | import | Origen (PowerPlatform.Dataflows) | PowerPlatform.Dataflows | Área de trabajo `b2ee365d-2f16-431d-a22b-a3d39f915104` · flujo de datos `b8a56a41-261b-47ff-8085-1fc406ba92de` · entidad `Inventario_VO` | b2ee365d-2f16-431d-a22b-a3d39f915104 / b8a56a41-261b-47ff-8085-1fc406ba92de / Inventario_VO |
| F08 | Inventarios_VN | Inventarios_VN | import | Origen (PowerPlatform.Dataflows) | PowerPlatform.Dataflows | Área de trabajo `b2ee365d-2f16-431d-a22b-a3d39f915104` · flujo de datos `b8a56a41-261b-47ff-8085-1fc406ba92de` · entidad `Inventarios_VN` | b2ee365d-2f16-431d-a22b-a3d39f915104 / b8a56a41-261b-47ff-8085-1fc406ba92de / Inventarios_VN |
| F09 | license_plates_view | license_plates_view | import | Origen | AmazonAthena.Databases | DSN `Athena_ODBC2` | AwsDataCatalog / alaris_db / purchase_transfer_view |
| F10 | runt_final | runt_final | import | Origen | AmazonAthena.Databases | DSN `Athena_ODBC2` | AwsDataCatalog / runt / runt_final |
| F11 | spiga_Compras_SEL_StockVO | spiga_Compras_SEL_StockVO | import | Origen (PowerPlatform.Dataflows) | PowerPlatform.Dataflows | Área de trabajo `b2ee365d-2f16-431d-a22b-a3d39f915104` · flujo de datos `b8a56a41-261b-47ff-8085-1fc406ba92de` · entidad `Stock_VO` | b2ee365d-2f16-431d-a22b-a3d39f915104 / b8a56a41-261b-47ff-8085-1fc406ba92de / Stock_VO |
| F12 | Stock_VO | Stock_VO | import | Origen (PowerPlatform.Dataflows) | PowerPlatform.Dataflows | Área de trabajo `b2ee365d-2f16-431d-a22b-a3d39f915104` · flujo de datos `b8a56a41-261b-47ff-8085-1fc406ba92de` · entidad `Stock_VO` | b2ee365d-2f16-431d-a22b-a3d39f915104 / b8a56a41-261b-47ff-8085-1fc406ba92de / Stock_VO |
| F13 | Terceros | Terceros | import | Origen | Sql.Database · consulta SQL nativa (4.13; tablas que lee en 3.2) | Servidor `USCVMCPSCB-10\PSCNOMINABD3` · base `PSCService_DB` | — |
| F14 | Tipo | Tipo | import | Tabla embebida | Tabla embebida (base64; contenido en 3.3) | Escrita a mano en el PBIP | — |
| F15 | VO | VO | import | Combina consultas compartidas | Sin conector propio | Lee `2025` (F22), `2026` (F23) | — |
| F16 | vw_UnidadDeNegocio (2) | vw_UnidadDeNegocio (2) | import | Origen (PowerPlatform.Dataflows) | PowerPlatform.Dataflows | Área de trabajo `b2ee365d-2f16-431d-a22b-a3d39f915104` · flujo de datos `b6a86eb7-0a71-4ced-9fa8-c73e818d8701` · entidad `vw_UnidadDeNegocio` | b2ee365d-2f16-431d-a22b-a3d39f915104 / b6a86eb7-0a71-4ced-9fa8-c73e818d8701 / vw_UnidadDeNegocio |
| F17 | Consignados | — | — | Consulta compartida — la usa: FacturadosNoEntregadosVN_VO | Tabla embebida (base64; contenido en 3.3) | Escrita a mano en el PBIP | — |
| F18 | Terceros Colombia | — | — | Consulta compartida sin uso — ninguna tabla la carga | Sql.Database · consulta SQL nativa (4.18; tablas que lee en 3.2) | Servidor `USCVMCPSCB-10\PSCNOMINABD3` · base `PSCService_DB` | — |
| F19 | Terceros Perú | — | — | Consulta compartida sin uso — ninguna tabla la carga | Sql.Database · consulta SQL nativa (4.19; tablas que lee en 3.2) | Servidor `USCVMCPSCB-10\PSCNOMINABD3` · base `PSCService_DB` | — |
| F20 | spiga_InventarioVO | — | — | Consulta compartida sin uso — ninguna tabla la carga | PowerPlatform.Dataflows | Área de trabajo `b2ee365d-2f16-431d-a22b-a3d39f915104` · flujo de datos `b8a56a41-261b-47ff-8085-1fc406ba92de` · entidad `Inventario_VO` | b2ee365d-2f16-431d-a22b-a3d39f915104 / b8a56a41-261b-47ff-8085-1fc406ba92de / Inventario_VO |
| F21 | spiga_FacturadosNoEntregadosVO | — | — | Consulta compartida sin uso — ninguna tabla la carga | Sql.Databases · consulta SQL nativa (4.21; tablas que lee en 3.2) | Servidor `USCVMCPSCB-10\PSCNOMINABD3` · base `PSCService_DB` · tabla `dbo.spiga_FacturadosNoEntregadosVO` | PSCService_DB / spiga_FacturadosNoEntregadosVO |
| F22 | 2025 | — | — | Consulta compartida — la usa: VO | SharePoint.Files | Sitio `https://casatoro2.sharepoint.com/sites/BellpiData/` · archivo `Finandina.xlsx` · hoja `BD2` | Finandina.xlsx / BD2 |
| F23 | 2026 | — | — | Consulta compartida — la usa: VO | SharePoint.Files | Sitio `https://casatoro2.sharepoint.com/sites/BellpiData/` · archivo `Finandina.xlsx` · hoja `BD3` | Finandina.xlsx / BD3 |
| F24 | 2024 | — | — | Consulta compartida sin uso — ninguna tabla la carga | SharePoint.Files | Sitio `https://casatoro2.sharepoint.com/sites/BellpiData/` · archivo `Finandina.xlsx` · hoja `BD1` | Finandina.xlsx / BD1 |
| F25 | Calendario | Calendario | import | Tabla calculada DAX | Expresión DAX (6.1) | Calculada en el modelo | Lee: LinkTable |
| F26 | LinkTable | LinkTable | import | Tabla calculada DAX | Expresión DAX (6.1) | Calculada en el modelo | Lee: CustodioCompras, FacturadosNoEntregadosVN_VO, Inventario VO, Inventarios_VN, VO, entregas_totales, runt_final, spiga_Compras_SEL_StockVO |
| F27 | Tercero | Tercero | import | Tabla calculada DAX | Expresión DAX (6.1) | Calculada en el modelo | Lee: FacturadosNoEntregadosVN_VO, entregas_totales |
| F28 | DateTableTemplate_59843563-01d2-4298-8339-7c76c71dab6e | DateTableTemplate_59843563-01d2-4298-8339-7c76c71dab6e | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Plantilla (sin relación) |
| F29 | LocalDateTable_0bd017bb-958b-437d-a4e4-f1d8181af785 | LocalDateTable_0bd017bb-958b-437d-a4e4-f1d8181af785 | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de Inventario VO[FechaFactura] |
| F30 | LocalDateTable_1997422b-301e-407c-b06e-a5969b431445 | LocalDateTable_1997422b-301e-407c-b06e-a5969b431445 | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de entregas_totales[fechamatriculacion] |
| F31 | LocalDateTable_1a6f0714-28d6-48cf-a1f7-08e767e2d422 | LocalDateTable_1a6f0714-28d6-48cf-a1f7-08e767e2d422 | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de FacturadosNoEntregadosVN_VO[FechaFacturaPrincipal] |
| F32 | LocalDateTable_1d34ebb3-e5df-46cf-a065-7ad89747cb22 | LocalDateTable_1d34ebb3-e5df-46cf-a065-7ad89747cb22 | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de Calendario[Fecha] |
| F33 | LocalDateTable_297d685a-3029-4779-ac84-f935fc11a3bd | LocalDateTable_297d685a-3029-4779-ac84-f935fc11a3bd | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de entregas_totales[fechadecorte] |
| F34 | LocalDateTable_2b5ce7f8-dd8a-423a-b1c8-f4090442f8b0 | LocalDateTable_2b5ce7f8-dd8a-423a-b1c8-f4090442f8b0 | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de FECHA ACTUALIZACIÓN[Fecha] |
| F35 | LocalDateTable_3b334399-f423-4340-963f-b627defa1ebf | LocalDateTable_3b334399-f423-4340-963f-b627defa1ebf | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de spiga_Compras_SEL_StockVO[Inicio de mes] |
| F36 | LocalDateTable_4da35f37-b556-4017-adb3-82fd633cb2d4 | LocalDateTable_4da35f37-b556-4017-adb3-82fd633cb2d4 | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de FacturadosNoEntregadosVN_VO[FechaEntregaCliente] |
| F37 | LocalDateTable_504fdba9-182a-48ff-83b2-01fe8d3d91aa | LocalDateTable_504fdba9-182a-48ff-83b2-01fe8d3d91aa | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de CustodioCompras[FechaAlta] |
| F38 | LocalDateTable_5506d67c-3620-498b-b6d1-ac540de0ce21 | LocalDateTable_5506d67c-3620-498b-b6d1-ac540de0ce21 | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de entregas_totales[fechafactura] |
| F39 | LocalDateTable_59b1ab63-a0e5-44fa-9eb7-70a253611d62 | LocalDateTable_59b1ab63-a0e5-44fa-9eb7-70a253611d62 | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de Inventario VO[FechaDeCorte] |
| F40 | LocalDateTable_6782c623-dedf-4a0d-a43e-56e8ba3d48df | LocalDateTable_6782c623-dedf-4a0d-a43e-56e8ba3d48df | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de Inventario VO[Fecha] |
| F41 | LocalDateTable_67b2e102-bfb4-49a1-85ff-61fba9d9d389 | LocalDateTable_67b2e102-bfb4-49a1-85ff-61fba9d9d389 | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de FacturadosNoEntregadosVN_VO[FechaVenta] |
| F42 | LocalDateTable_71f2c9a5-7e05-4f6c-a48f-c1f2c23a8cfd | LocalDateTable_71f2c9a5-7e05-4f6c-a48f-c1f2c23a8cfd | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de VO[FECHA] |
| F43 | LocalDateTable_7713ebb4-2adf-4e60-a978-a98a05e700ad | LocalDateTable_7713ebb4-2adf-4e60-a978-a98a05e700ad | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de FacturadosNoEntregadosVN_VO[FechaDeCorte] |
| F44 | LocalDateTable_8866e266-07ef-4ea1-a59a-9b59a89873b4 | LocalDateTable_8866e266-07ef-4ea1-a59a-9b59a89873b4 | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de CustodioCompras[fechadecorte] |
| F45 | LocalDateTable_88e658dd-ea51-409b-b97f-1fa708dec5f3 | LocalDateTable_88e658dd-ea51-409b-b97f-1fa708dec5f3 | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de entregas_totales[fechaentregacliente] |
| F46 | LocalDateTable_8ca04138-3e89-48ea-a942-22f3410aeb84 | LocalDateTable_8ca04138-3e89-48ea-a942-22f3410aeb84 | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de Stock_VO[FechaDeCorte] |
| F47 | LocalDateTable_941c151a-9d7f-484f-b6bd-680e798f1d35 | LocalDateTable_941c151a-9d7f-484f-b6bd-680e798f1d35 | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de spiga_Compras_SEL_StockVO[FechaRecepcion] |
| F48 | LocalDateTable_951461f7-24e2-4270-88ab-5e76994dd265 | LocalDateTable_951461f7-24e2-4270-88ab-5e76994dd265 | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de Inventarios_VN[FechaDeCorte] |
| F49 | LocalDateTable_99149921-54f2-4f62-9041-9e79dca338c5 | LocalDateTable_99149921-54f2-4f62-9041-9e79dca338c5 | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de entregas_totales[fechamod] |
| F50 | LocalDateTable_a7e944ca-bee1-43c3-a140-d475369f027d | LocalDateTable_a7e944ca-bee1-43c3-a140-d475369f027d | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de entregas_totales[Inicio del mes] |
| F51 | LocalDateTable_a877fcdc-95cd-4948-b112-1b892e631a9d | LocalDateTable_a877fcdc-95cd-4948-b112-1b892e631a9d | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de Inventarios_VN[Fecha] |
| F52 | LocalDateTable_a879bf02-d46e-42c0-ad14-ca4fffe9b177 | LocalDateTable_a879bf02-d46e-42c0-ad14-ca4fffe9b177 | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de spiga_Compras_SEL_StockVO[FechaDeCorte] |
| F53 | LocalDateTable_aaa88875-d2ac-4fc2-a385-a65ebcc25743 | LocalDateTable_aaa88875-d2ac-4fc2-a385-a65ebcc25743 | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de CustodioCompras[Inicio de Mes] |
| F54 | LocalDateTable_bac0e2b5-91dd-4334-9173-92ef06c1a6fc | LocalDateTable_bac0e2b5-91dd-4334-9173-92ef06c1a6fc | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de runt_final[#Fecha] |
| F55 | LocalDateTable_c719db26-a888-463b-ac8f-b42854648c6b | LocalDateTable_c719db26-a888-463b-ac8f-b42854648c6b | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de Inventarios_VN[FechaFactura] |
| F56 | LocalDateTable_e27c67c8-303b-4b92-a7df-0540b05cd583 | LocalDateTable_e27c67c8-303b-4b92-a7df-0540b05cd583 | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de VO[FECHA FINAL] |
| F57 | LocalDateTable_ea517c7a-50b7-48bc-9421-fc41f51f92bd | LocalDateTable_ea517c7a-50b7-48bc-9421-fc41f51f92bd | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de FacturadosNoEntregadosVN_VO[Inicio De Mes] |
| F58 | LocalDateTable_f16a6e6f-bb75-4c23-8207-9ffe5540fd9d | LocalDateTable_f16a6e6f-bb75-4c23-8207-9ffe5540fd9d | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de CustodioCompras[FechaAsiento] |
| F59 | LocalDateTable_f1c833da-827f-486c-b595-4623a7dd3eac | LocalDateTable_f1c833da-827f-486c-b595-4623a7dd3eac | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de FacturadosNoEntregadosVN_VO[Fecha nueva] |
| F60 | LocalDateTable_f91e47a0-6ec9-4757-8b8c-194a67c9ebb7 | LocalDateTable_f91e47a0-6ec9-4757-8b8c-194a67c9ebb7 | import | Tabla de fecha automática (Power BI) | Calendario DAX (3.4) | Generada por Power BI | Fechas de spiga_Compras_SEL_StockVO[FechaAlta] |
| F61 | runt_final | runt_final | — | Fuente desactivada (código comentado, 3.5) | AmazonRedshift.Database | Servidor `nebula-ds-redshift-cluster01.ci4nlgkja79o.us-west-2.redshift.amazonaws.com` · base `runt` | public / runt_final |

El código M completo de cada consulta está en la sección 4; el de las consultas compartidas (expresiones de `expressions.tmdl`, sin tabla propia), en 4.17 a 4.24.

**Parámetros M:** ninguno.

Credenciales: el PBIP no contiene credenciales; no se registran (R06). Frecuencia de actualización y propietario: ver sección 16.

## 3.2 Estructura real de las fuentes

Catálogo de Athena: diccionario-datos.md (654 tablas), configurado en `00_dlc/00_diccionario_datos/config.json`. Es una copia del catálogo; si está desactualizado, una columna puede figurar como «No está en el catálogo» sin que falte en la base.

### buybags_view

`batuu_backend_db.buybags_view`: 21 columnas en la base. Resultado: No se carga 19, Igual 2.

| Columna en la base | Tipo real | Columna en el tablero | Tipo en el tablero | Resultado | Posible dato personal |
|---|---|---|---|---|---|
| id | decimal(20,0) | — | — | No se carga | — |
| plate | string | buybags_view[plate] | string | Igual | Sí (por el nombre) |
| sede | string | — | — | No se carga | — |
| id_empresa | int | — | — | No se carga | — |
| id_centro | int | — | — | No se carga | — |
| id_line | string | — | — | No se carga | — |
| created_at | timestamp | — | — | No se carga | — |
| adviser_name | string | — | — | No se carga | Sí (por el nombre) |
| adviser_document | string | — | — | No se carga | Sí (por el nombre) |
| adviser_email | string | — | — | No se carga | Sí (por el nombre) |
| buyer_name | string | — | — | No se carga | Sí (por el nombre) |
| buyer_document | string | — | — | No se carga | Sí (por el nombre) |
| standard | string | buybags_view[standard] | string | Igual | — |
| first_quote_date | timestamp | — | — | No se carga | — |
| expertise_date | timestamp | — | — | No se carga | — |
| state | string | — | — | No se carga | — |
| state_date | timestamp | — | — | No se carga | — |
| last_quote_date | timestamp | — | — | No se carga | — |
| centro | string | — | — | No se carga | — |
| estimated_expertise_value | decimal(10,2) | — | — | No se carga | — |
| expertise_description | string | — | — | No se carga | — |

### CustodioCompras

Flujo de datos de Power BI: Área de trabajo `b2ee365d-2f16-431d-a22b-a3d39f915104` · flujo de datos `b8a56a41-261b-47ff-8085-1fc406ba92de` · entidad `Custodio`. El catálogo de Athena no incluye flujos de datos: su estructura real no se pudo comparar; posible equivalente en Athena, por nombre: `bi_materialized_data.custodio` (19 de 21 columnas del tablero coinciden). Las columnas que carga el tablero, con su tipo, están en la Matriz A (6.1).

### entregas_totales

`bi_materialized_data.entregas_totales`: 47 columnas en la base. Resultado: Igual 47, Se crea en Power Query 4. La consulta combina varios orígenes: la comparación es solo orientativa.

| Columna en la base | Tipo real | Columna en el tablero | Tipo en el tablero | Resultado | Posible dato personal |
|---|---|---|---|---|---|
| fechadecorte | timestamp | entregas_totales[fechadecorte] | dateTime | Igual | — |
| idempresas | int | entregas_totales[idempresas] | int64 | Igual | — |
| año | int | entregas_totales[año] | int64 | Igual | — |
| codigoempresa | int | entregas_totales[codigoempresa] | int64 | Igual | — |
| empresa | string | entregas_totales[empresa] | string | Igual | — |
| codigocentro | int | entregas_totales[codigocentro] | int64 | Igual | — |
| centro | string | entregas_totales[centro] | string | Igual | — |
| codigoseccion | int | entregas_totales[codigoseccion] | int64 | Igual | — |
| seccion | string | entregas_totales[seccion] | string | Igual | — |
| codigomarca | int | entregas_totales[codigomarca] | int64 | Igual | — |
| marca | string | entregas_totales[marca] | string | Igual | — |
| codigogama | int | entregas_totales[codigogama] | int64 | Igual | — |
| gama | string | entregas_totales[gama] | string | Igual | — |
| codigomodelo | string | entregas_totales[codigomodelo] | string | Igual | — |
| añomodelo | string | entregas_totales[añomodelo] | string | Igual | — |
| modelo | string | entregas_totales[modelo] | string | Igual | — |
| cedulavendedor | string | entregas_totales[cedulavendedor] | string | Igual | Sí (por el nombre) |
| nombrevendedor | string | entregas_totales[nombrevendedor] | string | Igual | Sí (por el nombre) |
| nit | string | entregas_totales[nit] | string | Igual | Sí (por el nombre) |
| nombretercero | string | entregas_totales[nombretercero] | string | Igual | Sí (por el nombre) |
| cantidad | int | entregas_totales[cantidad] | int64 | Igual | — |
| valor | double | entregas_totales[valor] | double | Igual | — |
| tipo | string | entregas_totales[tipo] | string | Igual | — |
| fechaentregacliente | timestamp | entregas_totales[fechaentregacliente] | dateTime | Igual | — |
| fechafactura | timestamp | entregas_totales[fechafactura] | dateTime | Igual | — |
| fechamod | timestamp | entregas_totales[fechamod] | dateTime | Igual | — |
| vin | string | entregas_totales[VIN] | string | Igual | — |
| entrega | string | entregas_totales[entrega] | string | Igual | — |
| placa | string | entregas_totales[placa] | string | Igual | Sí (por el nombre) |
| fechamatriculacion | timestamp | entregas_totales[fechamatriculacion] | dateTime | Igual | — |
| combustible | string | entregas_totales[combustible] | string | Igual | — |
| procedencia | string | entregas_totales[procedencia] | string | Igual | — |
| procedenciadetalle | string | entregas_totales[procedenciadetalle] | string | Igual | — |
| tipooportunidad | string | entregas_totales[tipooportunidad] | string | Igual | — |
| correo | string | entregas_totales[correo] | string | Igual | Sí (por el nombre) |
| telefono | string | entregas_totales[telefono] | string | Igual | Sí (por el nombre) |
| codunidadnegocio | int | entregas_totales[codunidadnegocio] | int64 | Igual | — |
| nombreunidadnegocio | string | entregas_totales[nombreunidadnegocio] | string | Igual | — |
| tipocliente | string | entregas_totales[tipocliente] | string | Igual | — |
| nombrevendedorhomologado | string | entregas_totales[nombrevendedorhomologado] | string | Igual | Sí (por el nombre) |
| clase | string | entregas_totales[clase] | string | Igual | — |
| color | string | entregas_totales[color] | string | Igual | — |
| esultimamodificacion | int | entregas_totales[esultimamodificacion] | int64 | Igual | — |
| emailvendedor | string | entregas_totales[emailvendedor] | string | Igual | Sí (por el nombre) |
| tipoventa_vista | string | entregas_totales[tipoventa_vista] | string | Igual | — |
| rowhash | string | entregas_totales[rowhash] | string | Igual | — |
| extractionid | bigint | entregas_totales[extractionid] | int64 | Igual | — |
| — | — | entregas_totales[ECS] | string | Se crea en Power Query: columnas combinadas | — |
| — | — | entregas_totales[Inicio del mes] | dateTime | Se crea en Power Query: copia de «fechaentregacliente» | — |
| — | — | entregas_totales[vw_UnidadDeNegocio (2).NombreUnidadNegocio] | string | Se crea en Power Query: viene de «NombreUnidadNegocio» de la consulta `vw_UnidadDeNegocio (2)` (paso 10 «Se expandió vw_UnidadDeNegocio (2)») | — |
| — | — | entregas_totales[CaseUnidadNegocio] | string | Se crea en Power Query: viene de «Permisos_Marcas» de la consulta `vw_UnidadDeNegocio (2)` (paso 10 «Se expandió vw_UnidadDeNegocio (2)») | — |

### FacturadosNoEntregadosVN_VO

Servidor `USCVMCPSCB-10\PSCNOMINABD3` · base `pscservice_db`. Consulta SQL nativa (texto completo en 4.5). Lee 4 tabla(s), cada una con su base: `pscservice_db.dbo.spiga_FacturadosNoEntregadosVO` (base `pscservice_db`; no está en el catálogo de Athena; posible equivalente en Athena, por nombre: `spiga.spiga_facturadosnoentregadosvo` (19 de 27 columnas del tablero coinciden), `spiga_dbmlc.spiga_facturadosnoentregadosvo` (19 de 27 columnas del tablero coinciden), `stage.spiga_facturadosnoentregadosvo` (19 de 27 columnas del tablero coinciden)); `DBMLC_0190.dbo.Empresas` (base `DBMLC_0190`, otra base del mismo servidor; no está en el catálogo de Athena; posible equivalente en Athena, por nombre: `spiga_dbmlc.empresas` (1 de 27 columnas del tablero coinciden), `stage.empresas` (1 de 27 columnas del tablero coinciden)); `PSCService_DB.dbo.spiga_VehiculosEntregados` (base `PSCService_DB`; no está en el catálogo de Athena; posible equivalente en Athena, por nombre: `spiga.spiga_vehiculosentregados` (6 de 27 columnas del tablero coinciden), `spiga_dbmlc.spiga_vehiculosentregados` (6 de 27 columnas del tablero coinciden), `stage.spiga_vehiculosentregados` (6 de 27 columnas del tablero coinciden), `spiga_materialized_data.vehiculos_entregados` (5 de 27 columnas del tablero coinciden)); `pscservice_db.dbo.spiga_FacturadosNoEntregadosVN` (base `pscservice_db`; no está en el catálogo de Athena; posible equivalente en Athena, por nombre: `spiga.spiga_facturadosnoentregadosvn` (19 de 27 columnas del tablero coinciden), `spiga_dbmlc.spiga_facturadosnoentregadosvn` (19 de 27 columnas del tablero coinciden), `stage.spiga_facturadosnoentregadosvn` (19 de 27 columnas del tablero coinciden)). Cada columna que el tablero carga se busca en esas tablas. Resultado: No verificable 25, Se crea en Power Query 3.

| Tabla leída | Columna en la base | Tipo real | Columna en el tablero | Tipo en el tablero | Resultado | Posible dato personal |
|---|---|---|---|---|---|---|
| — | IdEmpresas | — | FacturadosNoEntregadosVN_VO[IdEmpresas] | string | No verificable: alguna tabla leída no está en el catálogo | — |
| — | NombreEmpresa | — | FacturadosNoEntregadosVN_VO[NombreEmpresa] | string | No verificable: alguna tabla leída no está en el catálogo | — |
| — | IdCentros | — | FacturadosNoEntregadosVN_VO[IdCentros] | string | No verificable: alguna tabla leída no está en el catálogo | — |
| — | NombreCentro | — | FacturadosNoEntregadosVN_VO[NombreCentro] | string | No verificable: alguna tabla leída no está en el catálogo | — |
| — | NombreMarca | — | FacturadosNoEntregadosVN_VO[NombreMarca] | string | No verificable: alguna tabla leída no está en el catálogo | — |
| — | IdGamas | — | FacturadosNoEntregadosVN_VO[IdGamas] | int64 | No verificable: alguna tabla leída no está en el catálogo | — |
| — | NombreGama | — | FacturadosNoEntregadosVN_VO[NombreGama] | string | No verificable: alguna tabla leída no está en el catálogo | — |
| — | FechaDeCorte | — | FacturadosNoEntregadosVN_VO[FechaDeCorte] | dateTime | No verificable: alguna tabla leída no está en el catálogo | — |
| — | FechaFacturaPrincipal | — | FacturadosNoEntregadosVN_VO[FechaFacturaPrincipal] | dateTime | No verificable: alguna tabla leída no está en el catálogo | — |
| — | FechaVenta | — | FacturadosNoEntregadosVN_VO[FechaVenta] | dateTime | No verificable: alguna tabla leída no está en el catálogo | — |
| — | DescripcionCompraEstados | — | FacturadosNoEntregadosVN_VO[DescripcionCompraEstados] | string | No verificable: alguna tabla leída no está en el catálogo | — |
| — | DescripcionCompraTipos | — | FacturadosNoEntregadosVN_VO[DescripcionCompraTipos] | string | No verificable: alguna tabla leída no está en el catálogo | — |
| — | NifCifPrincipal | — | FacturadosNoEntregadosVN_VO[NifCifPrincipal] | string | No verificable: alguna tabla leída no está en el catálogo | Sí (por el nombre) |
| — | NombreTerceroPrincipal | — | FacturadosNoEntregadosVN_VO[NombreTerceroPrincipal] | string | No verificable: alguna tabla leída no está en el catálogo | Sí (por el nombre) |
| — | NifCifVendedor | — | FacturadosNoEntregadosVN_VO[NifCifVendedor] | string | No verificable: alguna tabla leída no está en el catálogo | Sí (por el nombre) |
| — | NombreVendedor | — | FacturadosNoEntregadosVN_VO[NombreVendedor] | string | No verificable: alguna tabla leída no está en el catálogo | Sí (por el nombre) |
| — | VIN | — | FacturadosNoEntregadosVN_VO[VIN] | string | No verificable: alguna tabla leída no está en el catálogo | — |
| — | tabla | — | FacturadosNoEntregadosVN_VO[tabla] | string | No verificable: alguna tabla leída no está en el catálogo | — |
| — | FechaEntregaCliente | — | FacturadosNoEntregadosVN_VO[FechaEntregaCliente] | dateTime | No verificable: alguna tabla leída no está en el catálogo | — |
| — | CaseUnidadNegocio | — | FacturadosNoEntregadosVN_VO[CaseUnidadNegocio] | string | No verificable: alguna tabla leída no está en el catálogo | — |
| — | TotalVenta | — | FacturadosNoEntregadosVN_VO[TotalVenta] | double | No verificable: alguna tabla leída no está en el catálogo | — |
| — | NombreModelo | — | FacturadosNoEntregadosVN_VO[NombreModelo] | string | No verificable: alguna tabla leída no está en el catálogo | — |
| — | estadoentrega | — | FacturadosNoEntregadosVN_VO[estadoentrega] | string | No verificable: alguna tabla leída no está en el catálogo | — |
| — | — | — | FacturadosNoEntregadosVN_VO[Omitir] | string | Se crea en Power Query: columnas combinadas | — |
| — | Cantidad | — | FacturadosNoEntregadosVN_VO[Cantidad] | int64 | No verificable: alguna tabla leída no está en el catálogo | — |
| — | Tabla | — | FacturadosNoEntregadosVN_VO[Tabla 2] | string | No verificable: alguna tabla leída no está en el catálogo | — |
| — | — | — | FacturadosNoEntregadosVN_VO[Fecha nueva] | dateTime | Se crea en Power Query: columna agregada | — |
| — | — | — | FacturadosNoEntregadosVN_VO[Inicio De Mes] | dateTime | Se crea en Power Query: copia de «Fecha nueva» | — |

### Inventario VO

Flujo de datos de Power BI: Área de trabajo `b2ee365d-2f16-431d-a22b-a3d39f915104` · flujo de datos `b8a56a41-261b-47ff-8085-1fc406ba92de` · entidad `Inventario_VO`. El catálogo de Athena no incluye flujos de datos: su estructura real no se pudo comparar; posible equivalente en Athena, por nombre: `bi_materialized_data.inventario_vo` (24 de 26 columnas del tablero coinciden), `spiga.spiga_inventariovo` (17 de 26 columnas del tablero coinciden), `spiga_dbmlc.spiga_inventariovo` (17 de 26 columnas del tablero coinciden), `stage.spiga_inventariovo` (17 de 26 columnas del tablero coinciden). Las columnas que carga el tablero, con su tipo, están en la Matriz A (6.1).

### Inventarios_VN

Flujo de datos de Power BI: Área de trabajo `b2ee365d-2f16-431d-a22b-a3d39f915104` · flujo de datos `b8a56a41-261b-47ff-8085-1fc406ba92de` · entidad `Inventarios_VN`. El catálogo de Athena no incluye flujos de datos: su estructura real no se pudo comparar; posible equivalente en Athena, por nombre: `bi_materialized_data.inventarios_vn` (21 de 22 columnas del tablero coinciden). Las columnas que carga el tablero, con su tipo, están en la Matriz A (6.1).

### license_plates_view

`alaris_db.purchase_transfer_view`: 35 columnas en la base. Resultado: No se carga 34, Igual 1, No está en el catálogo 1.

| Columna en la base | Tipo real | Columna en el tablero | Tipo en el tablero | Resultado | Posible dato personal |
|---|---|---|---|---|---|
| id | decimal(20,0) | — | — | No se carga | — |
| placa | string | license_plates_view[placa] | string | Igual | Sí (por el nombre) |
| asignacion_placa | string | — | — | No se carga | Sí (por el nombre) |
| marca | string | — | — | No se carga | — |
| cf | string | — | — | No se carga | — |
| ch | string | — | — | No se carga | — |
| vehicle_price | decimal(15,2) | — | — | No se carga | — |
| empresa | string | — | — | No se carga | — |
| empresa_id | int | — | — | No se carga | — |
| linea | string | — | — | No se carga | — |
| linea_id | string | — | — | No se carga | — |
| sede | string | — | — | No se carga | — |
| sede_id | int | — | — | No se carga | — |
| asesor | string | — | — | No se carga | Sí (por el nombre) |
| cedula_asesor | string | — | — | No se carga | Sí (por el nombre) |
| analista | string | — | — | No se carga | Sí (por el nombre) |
| cedula_analista | string | — | — | No se carga | Sí (por el nombre) |
| correo_analista | string | — | — | No se carga | Sí (por el nombre) |
| fecha_solicitud | timestamp | — | — | No se carga | — |
| fecha_de_inicio | timestamp | — | — | No se carga | — |
| prenda | string | — | — | No se carga | — |
| entidad_financiera | string | — | — | No se carga | — |
| estado_pagos | string | — | — | No se carga | — |
| estado_paz_y_salvo | string | — | — | No se carga | — |
| fecha_de_pte_documentos | timestamp | — | — | No se carga | — |
| fecha_de_en_radicacion | timestamp | — | — | No se carga | — |
| fecha_de_pte_entrega_tp | timestamp | — | — | No se carga | — |
| fecha_de_finalizado | timestamp | — | — | No se carga | — |
| estado_actual | string | — | — | No se carga | — |
| fecha_rechazo | timestamp | — | — | No se carga | — |
| motivo_rechazo | string | — | — | No se carga | — |
| fecha_novedad_1 | timestamp | — | — | No se carga | — |
| motivo_novedad_1 | string | — | — | No se carga | — |
| fecha_novedad_2 | timestamp | — | — | No se carga | — |
| motivo_novedad_2 | string | — | — | No se carga | — |
| tipo_de_compra | — | license_plates_view[tipo_de_compra] | string | No está en el catálogo | — |

### runt_final

`runt.runt_final`: 67 columnas en la base. Resultado: Igual 62, Quitada 4, Cambia de tipo 1, Se crea en Power Query 1.

| Columna en la base | Tipo real | Columna en el tablero | Tipo en el tablero | Resultado | Posible dato personal |
|---|---|---|---|---|---|
| consecutivo | int | runt_final[CONSECUTIVO] | int64 | Igual | — |
| anio_mi | int | runt_final[AÑO MI] | int64 | Igual | — |
| mes_mi | int | runt_final[MES MI] | int64 | Igual | — |
| clase | string | runt_final[CLASE] | string | Igual | — |
| carroceria | string | runt_final[CARROCERIA] | string | Igual | — |
| marca | string | runt_final[MARCA] | string | Igual | — |
| marca_otras | string | runt_final[MARCA OTRAS] | string | Igual | — |
| linea | string | runt_final[LINEA] | string | Igual | — |
| linea_consolidada | string | runt_final[LINEA CONSOLIDAD] | string | Igual | — |
| modelo | int | runt_final[MODELO] | int64 | Igual | — |
| servicio | string | runt_final[SERVICIO] | string | Igual | — |
| nacional_importado | string | runt_final[NACIONAL/IMPORTADO] | string | Igual | — |
| color | string | runt_final[COLOR] | string | Igual | — |
| segmento | string | runt_final[SEGMENTO] | string | Igual | — |
| sub_segmentos | string | runt_final[SUB-SEGMENTOS] | string | Igual | — |
| cilindraje | string | runt_final[CILINDRAJE] | string | Igual | — |
| cantidad_ejes | string | runt_final[CANTIDAD EJES] | string | Igual | — |
| puertas | string | runt_final[PUERTAS] | string | Igual | — |
| pasajeros_sentados | string | runt_final[PASAJEROS SENTADOS] | string | Igual | — |
| capacidad_carga | string | runt_final[CAPACIDAD CARGA] | string | Igual | — |
| peso | string | runt_final[PESO] | string | Igual | — |
| departamento | string | runt_final[DEPARTAMENTO] | string | Igual | — |
| region | string | runt_final[REGION] | string | Igual | — |
| municipio_ciudad | string | runt_final[MINICIPIO/CIUDAD] | string | Igual | — |
| combustible | string | runt_final[COMBUSTIBLE] | string | Igual | — |
| combust_nev | string | runt_final[COMBUST NEV] | string | Igual | — |
| tipo_matricula | string | runt_final[TIPO MATRICULA] | string | Igual | — |
| prenda_si_no | string | runt_final[PRENDA(SI/NO)] | string | Igual | — |
| nombre_entidad_prenda | string | runt_final[NOMBRE ENTIDAD PRENDA] | string | Igual | — |
| ciudad_residencia_propietario | string | runt_final[CIUDAD RESIDENCIA PROPIETARIO] | string | Igual | — |
| modalidad_transporte | string | runt_final[MODALIDAD TRANSPORTE] | string | Igual | — |
| a_c | string | runt_final[A/C] | string | Igual | — |
| airbags | string | runt_final[AIRBAGS] | string | Igual | — |
| transmision | string | runt_final[TRANSMISION] | string | Igual | — |
| nivel_emisiones | string | runt_final[NIVEL EMISIONES] | string | Igual | — |
| tipo_aspiracion | string | runt_final[TIPO ASPIRACION] | string | Igual | — |
| apoyacabezas | string | runt_final[APOYACABEZAS] | string | Igual | — |
| tipo_freno | string | runt_final[TIPO FRENO] | string | Igual | — |
| tipo_traccion | string | runt_final[TIPO TRACCION] | string | Igual | — |
| leasing | string | runt_final[LEASING] | string | Igual | — |
| nombre_entidad_leasing | string | runt_final[NOMBRE ENTIDAD LEASING] | string | Igual | — |
| nit_leasing | string | runt_final[NIT LEASING] | string | Igual | Sí (por el nombre) |
| acreedor | string | runt_final[ACREEDOR] | string | Igual | — |
| nombre_aseguradora | string | runt_final[NOMBRE ASEGURADORA] | string | Igual | — |
| claraboya_sunroof | string | runt_final[CLARABOYA SUNROOF] | string | Igual | — |
| identificador_combustible | string | runt_final[IDENTIFICADOR COMBUSTIBLE] | string | Igual | — |
| fecha | date | runt_final[#Fecha] | dateTime | Igual | — |
| origen | string | — | — | Quitada en el paso 20 «Columnas quitadas» (4) | — |
| iso_ue | string | runt_final[Origen] | string | Igual | — |
| byd_rel | string | runt_final[BYD_Rel] | string | Igual | — |
| cantidad | string | runt_final[Cantidad] | int64 | Cambia de tipo: texto → número | — |
| concatenado | string | runt_final[CONCATENADO] | string | Igual | — |
| concatenado2 | string | runt_final[CONCATENADO2] | string | Igual | — |
| segmento_x | string | — | — | Quitada en el paso 23 «Columnas quitadas1» (4) | — |
| segmento_e | string | — | — | Quitada en el paso 23 «Columnas quitadas1» (4) | — |
| body_style | string | — | — | Quitada en el paso 23 «Columnas quitadas1» (4) | — |
| representante_importador_vc | string | runt_final[Representante / Importador VC] | string | Igual | — |
| representante_importador_nev | string | runt_final[Representante / Importador NEV] | string | Igual | — |
| seg_tamanio | string | runt_final[SEGMENTO TAMAÑO] | string | Igual | — |
| crucetamanio | string | runt_final[CruceTamaño] | string | Igual | — |
| llavepais | string | runt_final[LLAVEPAIS] | string | Igual | — |
| llave_mt | string | runt_final[llave_mt] | string | Igual | — |
| minitrucks | string | runt_final[minitrucks] | string | Igual | — |
| sub_segmento_vhc | string | runt_final[sub_segmento_vhc] | string | Igual | — |
| segmento_vhc | string | runt_final[segmento_vhc] | string | Igual | — |
| sub_sub_segmento_vhc | string | runt_final[sub_sub_segmento_vhc] | string | Igual | — |
| filtro_carroceria | string | runt_final[filtro_carroceria] | string | Igual | — |
| — | — | runt_final[sub_segmento_vhc_2] | string | Se crea en Power Query: copia de «sub_segmento_vhc» | — |

### spiga_Compras_SEL_StockVO

Flujo de datos de Power BI: Área de trabajo `b2ee365d-2f16-431d-a22b-a3d39f915104` · flujo de datos `b8a56a41-261b-47ff-8085-1fc406ba92de` · entidad `Stock_VO`. El catálogo de Athena no incluye flujos de datos: su estructura real no se pudo comparar; posible equivalente en Athena, por nombre: `bi_materialized_data.stock_vo` (18 de 22 columnas del tablero coinciden). Las columnas que carga el tablero, con su tipo, están en la Matriz A (6.1).

### Stock_VO

Flujo de datos de Power BI: Área de trabajo `b2ee365d-2f16-431d-a22b-a3d39f915104` · flujo de datos `b8a56a41-261b-47ff-8085-1fc406ba92de` · entidad `Stock_VO`. El catálogo de Athena no incluye flujos de datos: su estructura real no se pudo comparar; posible equivalente en Athena, por nombre: `bi_materialized_data.stock_vo` (11 de 15 columnas del tablero coinciden). Las columnas que carga el tablero, con su tipo, están en la Matriz A (6.1).

### Terceros

Servidor `USCVMCPSCB-10\PSCNOMINABD3` · base `PSCService_DB`. Consulta SQL nativa (texto completo en 4.13). Lee 2 tabla(s), cada una con su base: `PSCService_DB.dbo.spiga_terceros` (base `PSCService_DB`; no está en el catálogo de Athena; posible equivalente en Athena, por nombre: `spiga.spiga_terceros` (3 de 7 columnas del tablero coinciden), `spiga_dbmlc.spiga_terceros` (3 de 7 columnas del tablero coinciden), `stage.spiga_terceros` (3 de 7 columnas del tablero coinciden)); `PSCService_DB.dbo.spiga_tercerosCorreos` (base `PSCService_DB`; no está en el catálogo de Athena; posible equivalente en Athena, por nombre: `spiga.spiga_terceroscorreos` (0 de 7 columnas del tablero coinciden), `spiga_dbmlc.spiga_terceroscorreos` (0 de 7 columnas del tablero coinciden), `stage.spiga_terceroscorreos` (0 de 7 columnas del tablero coinciden)). Cada columna que el tablero carga se busca en esas tablas. Resultado: No verificable 6, Se crea en Power Query 1.

| Tabla leída | Columna en la base | Tipo real | Columna en el tablero | Tipo en el tablero | Resultado | Posible dato personal |
|---|---|---|---|---|---|---|
| — | FkTerceroClases | — | Terceros[FkTerceroClases] | string | No verificable: alguna tabla leída no está en el catálogo | — |
| — | NifCif | — | Terceros[NifCif] | string | No verificable: alguna tabla leída no está en el catálogo | Sí (por el nombre) |
| — | PkTerceros | — | Terceros[PkTerceros] | string | No verificable: alguna tabla leída no está en el catálogo | — |
| — | Nombres | — | Terceros[Nombres] | string | No verificable: alguna tabla leída no está en el catálogo | Sí (por el nombre) |
| — | Genero | — | Terceros[Genero] | string | No verificable: alguna tabla leída no está en el catálogo | Sí (por el nombre) |
| — | Email_Corporativo | — | Terceros[Email_Corporativo] | string | No verificable: alguna tabla leída no está en el catálogo | Sí (por el nombre) |
| — | — | — | Terceros[Combinada] | string | Se crea en Power Query: columna agregada | — |

### vw_UnidadDeNegocio (2)

Flujo de datos de Power BI: Área de trabajo `b2ee365d-2f16-431d-a22b-a3d39f915104` · flujo de datos `b6a86eb7-0a71-4ced-9fa8-c73e818d8701` · entidad `vw_UnidadDeNegocio`. El catálogo de Athena no incluye flujos de datos: su estructura real no se pudo comparar; posible equivalente en Athena, por nombre: `spiga_dbmlc.vw_unidaddenegocio` (9 de 23 columnas del tablero coinciden), `spiga_materialized_data.vw_unidaddenegocio` (9 de 23 columnas del tablero coinciden), `stage.vw_unidaddenegocio` (9 de 23 columnas del tablero coinciden). Las columnas que carga el tablero, con su tipo, están en la Matriz A (6.1).

### Terceros Colombia (consulta compartida)

**Sin uso:** ninguna tabla del modelo la carga; se describe para que la fuente quede identificada. Código en 4.18.

Servidor `USCVMCPSCB-10\PSCNOMINABD3` · base `PSCService_DB`. Consulta SQL nativa (texto completo en 4.18). Lee 2 tabla(s), cada una con su base: `PSCService_DB.dbo.spiga_terceros` (base `PSCService_DB`; no está en el catálogo de Athena; posible equivalente en Athena, por nombre: `spiga.spiga_terceros`, `spiga_dbmlc.spiga_terceros`, `stage.spiga_terceros`); `PSCService_DB.dbo.spiga_tercerosCorreos` (base `PSCService_DB`; no está en el catálogo de Athena; posible equivalente en Athena, por nombre: `spiga.spiga_terceroscorreos`, `spiga_dbmlc.spiga_terceroscorreos`, `stage.spiga_terceroscorreos`).

### Terceros Perú (consulta compartida)

**Sin uso:** ninguna tabla del modelo la carga; se describe para que la fuente quede identificada. Código en 4.19.

Servidor `USCVMCPSCB-10\PSCNOMINABD3` · base `PSCService_DB`. Consulta SQL nativa (texto completo en 4.19). Lee 2 tabla(s), cada una con su base: `PSCService_DB.dbo.spiga_Terceros_Peru` (base `PSCService_DB`; no está en el catálogo de Athena; posible equivalente en Athena, por nombre: `spiga_dbmlc.spiga_terceros_peru`); `PSCService_DB.dbo.spiga_tercerosCorreos_Peru` (base `PSCService_DB`; no está en el catálogo de Athena; posible equivalente en Athena, por nombre: `spiga_dbmlc.spiga_terceroscorreos_peru`).

### spiga_InventarioVO (consulta compartida)

**Sin uso:** ninguna tabla del modelo la carga; se describe para que la fuente quede identificada. Código en 4.20.

Flujo de datos de Power BI: Área de trabajo `b2ee365d-2f16-431d-a22b-a3d39f915104` · flujo de datos `b8a56a41-261b-47ff-8085-1fc406ba92de` · entidad `Inventario_VO`. El catálogo de Athena no incluye flujos de datos: su estructura real no se pudo comparar; posible equivalente en Athena, por nombre: `bi_materialized_data.inventario_vo`, `spiga.spiga_inventariovo`, `spiga_dbmlc.spiga_inventariovo`, `stage.spiga_inventariovo`. Las columnas que carga el tablero, con su tipo, están en la Matriz A (6.1).

### spiga_FacturadosNoEntregadosVO (consulta compartida)

**Sin uso:** ninguna tabla del modelo la carga; se describe para que la fuente quede identificada. Código en 4.21.

Servidor `USCVMCPSCB-10\PSCNOMINABD3` · base `PSCService_DB` · tabla `dbo.spiga_FacturadosNoEntregadosVO`. Consulta SQL nativa (texto completo en 4.21). Lee 1 tabla(s), cada una con su base: `PSCService_DB.dbo.spiga_FacturadosNoEntregadosVO` (base `PSCService_DB`; no está en el catálogo de Athena; posible equivalente en Athena, por nombre: `spiga.spiga_facturadosnoentregadosvo`, `spiga_dbmlc.spiga_facturadosnoentregadosvo`, `stage.spiga_facturadosnoentregadosvo`).

### 2025 (consulta compartida)

La cargan: `VO`. Código en 4.22.

SharePoint: Sitio `https://casatoro2.sharepoint.com/sites/BellpiData/` · archivo `Finandina.xlsx` · hoja `BD2`. Un archivo no tiene catálogo: su estructura es la que fija la propia consulta en el cambio de tipo (4.22): 40 columnas — `CONSECUTIVO`, `AÑO MI`, `MES MI`, `DIA MI`, `TRIMESTRE`, `CLASE`, `CARROCERIA`, `MARCA`, `MARCA SIMPLE`, `LINEA`, `MODELO`, `SERVICIO`, `ORIGEN`, `COLOR`, `SEGMENTO`, `CILINDRAJE`, `CANTIDAD EJES`, `PUERTAS`, `PASAJEROS SENTADOS`, `CAPACIDAD CARGA`, `DEPARTAMENTO`, `MUNICIPIO`, `REGIONAL`, `MES`, `FECHA`, `ENTIDAD`, `FINANCIACIÓN`, `FECHA FINAL`, `ENTIDAD  2`, `ESTADO VEHICULO`, `TIPO CREDITO`, `GMICA`, `CIUDAD RESIDENCIA DEL PROPIETARIO`, `COMBUSTIBLE `, `RAZON SOCIAL`, `FINANCIACIÓN1`, `REGIONAL ANGELA DUQUE`, `MERCADO OBJETIVO ANGELA DUQUE `, `MERCADO OBJ`, `Tipo`. Posible dato personal (por el nombre): ninguno.

### 2026 (consulta compartida)

La cargan: `VO`. Código en 4.23.

SharePoint: Sitio `https://casatoro2.sharepoint.com/sites/BellpiData/` · archivo `Finandina.xlsx` · hoja `BD3`. Un archivo no tiene catálogo: su estructura es la que fija la propia consulta en el cambio de tipo (4.23): 40 columnas — `CONSECUTIVO`, `AÑO MI`, `MES MI`, `DIA MI`, `TRIMESTRE`, `CLASE`, `CARROCERIA`, `MARCA`, `MARCA SIMPLE`, `LINEA`, `MODELO`, `SERVICIO`, `ORIGEN`, `COLOR`, `SEGMENTO`, `CILINDRAJE`, `CANTIDAD EJES`, `PUERTAS`, `PASAJEROS SENTADOS`, `CAPACIDAD CARGA`, `DEPARTAMENTO`, `MUNICIPIO`, `REGIONAL`, `MES`, `FECHA`, `ENTIDAD`, `FINANCIACIÓN`, `FECHA FINAL`, `ENTIDAD  2`, `ESTADO VEHICULO`, `TIPO CREDITO`, `GMICA`, `CIUDAD RESIDENCIA DEL PROPIETARIO`, `COMBUSTIBLE `, `RAZON SOCIAL`, `FINANCIACIÓN1`, `REGIONAL ANGELA DUQUE`, `MERCADO OBJETIVO ANGELA DUQUE `, `MERCADO OBJ`, `Tipo`. Posible dato personal (por el nombre): ninguno.

### 2024 (consulta compartida)

**Sin uso:** ninguna tabla del modelo la carga; se describe para que la fuente quede identificada. Código en 4.24.

SharePoint: Sitio `https://casatoro2.sharepoint.com/sites/BellpiData/` · archivo `Finandina.xlsx` · hoja `BD1`. Un archivo no tiene catálogo: su estructura es la que fija la propia consulta en el cambio de tipo (4.24): 40 columnas — `CONSECUTIVO`, `AÑO MI`, `MES MI`, `DIA MI`, `TRIMESTRE`, `CLASE`, `CARROCERIA`, `MARCA`, `MARCA SIMPLE`, `LINEA`, `MODELO`, `SERVICIO`, `ORIGEN`, `COLOR`, `SEGMENTO`, `CILINDRAJE`, `CANTIDAD EJES`, `PUERTAS`, `PASAJEROS SENTADOS`, `CAPACIDAD CARGA`, `DEPARTAMENTO`, `MUNICIPIO`, `REGIONAL`, `MES`, `FECHA`, `ENTIDAD`, `FINANCIACIÓN`, `FECHA FINAL`, `ENTIDAD  2`, `ESTADO VEHICULO`, `TIPO CREDITO`, `GMICA`, `CIUDAD RESIDENCIA DEL PROPIETARIO`, `COMBUSTIBLE `, `RAZON SOCIAL`, `FINANCIACIÓN1`, `REGIONAL ANGELA DUQUE`, `MERCADO OBJETIVO ANGELA DUQUE `, `MERCADO OBJ`, `Tipo`. Posible dato personal (por el nombre): ninguno.

## 3.3 Contenido de las tablas embebidas

### _Medidas

Evidencia: `GC - Usados.SemanticModel/definition/tables/_Medidas.tmdl`. Tabla vacía (0 filas): no tiene contenido que validar. El modelo la usa para agrupar 57 medida(s) (sección 7).

### Tipo

Evidencia: `GC - Usados.SemanticModel/definition/tables/Tipo.tmdl` (literal en base64 de la sección 4). 2 filas, 1 columnas. Es parte de la lógica del tablero: el dueño valida que la lista esté completa y vigente.

| # | Origen |
|---:|---|
| 1 | Nuevos |
| 2 | Usados |

### Consignados (consulta compartida)

La usa: `FacturadosNoEntregadosVN_VO`.

Evidencia: `GC - Usados.SemanticModel/definition/expressions.tmdl` (literal en base64 de la sección 4). 176 filas, 8 columnas. Es parte de la lógica del tablero: el dueño valida que la lista esté completa y vigente.

| # | fecha  | Centro | Id Centro | Descripcion | Cantidad | empresa | Id Empresa | Tipo |
|---:|---|---|---|---|---|---|---|---|
| 1 | 01/01/2024 | av 68 | 3 | Inventario Propio | 46 | CasaToro | 1 | Usados |
| 2 | 01/02/2024 | av 68 | 3 | Inventario Propio | 37 | CasaToro | 1 | Usados |
| 3 | 01/03/2024 | av 68 | 3 | Inventario Propio | 49 | CasaToro | 1 | Usados |
| 4 | 01/04/2024 | av 68 | 3 | Inventario Propio | 45 | CasaToro | 1 | Usados |
| 5 | 01/05/2024 | av 68 | 3 | Inventario Propio | 60 | CasaToro | 1 | Usados |
| 6 | 01/06/2024 | av 68 | 3 | Inventario Propio | 59 | CasaToro | 1 | Usados |
| 7 | 01/07/2024 | av 68 | 3 | Inventario Propio | 66 | CasaToro | 1 | Usados |
| 8 | 01/08/2024 | av 68 | 3 | Inventario Propio | 55 | CasaToro | 1 | Usados |
| 9 | 01/09/2024 | av 68 | 3 | Inventario Propio | 53 | CasaToro | 1 | Usados |
| 10 | 01/01/2024 | av 68 | 3 | Consignacion | 5 | CasaToro | 1 | Usados |
| 11 | 01/02/2024 | av 68 | 3 | Consignacion | 13 | CasaToro | 1 | Usados |
| 12 | 01/03/2024 | av 68 | 3 | Consignacion | 16 | CasaToro | 1 | Usados |
| 13 | 01/04/2024 | av 68 | 3 | Consignacion | 16 | CasaToro | 1 | Usados |
| 14 | 01/05/2024 | av 68 | 3 | Consignacion | 11 | CasaToro | 1 | Usados |
| 15 | 01/06/2024 | av 68 | 3 | Consignacion | 5 | CasaToro | 1 | Usados |
| 16 | 01/07/2024 | av 68 | 3 | Consignacion | 10 | CasaToro | 1 | Usados |
| 17 | 01/08/2024 | av 68 | 3 | Consignacion | 8 | CasaToro | 1 | Usados |
| 18 | 01/09/2024 | av 68 | 3 | Consignacion | 18 | CasaToro | 1 | Usados |
| 19 | 01/01/2024 | PTA | 52 | Inventario Propio | 31 | CasaToro | 1 | Usados |
| 20 | 01/02/2024 | PTA | 52 | Inventario Propio | 21 | CasaToro | 1 | Usados |
| 21 | 01/03/2024 | PTA | 52 | Inventario Propio | 29 | CasaToro | 1 | Usados |
| 22 | 01/04/2024 | PTA | 52 | Inventario Propio | 21 | CasaToro | 1 | Usados |
| 23 | 01/05/2024 | PTA | 52 | Inventario Propio | 31 | CasaToro | 1 | Usados |
| 24 | 01/06/2024 | PTA | 52 | Inventario Propio | 24 | CasaToro | 1 | Usados |
| 25 | 01/07/2024 | PTA | 52 | Inventario Propio | 20 | CasaToro | 1 | Usados |
| 26 | 01/08/2024 | PTA | 52 | Inventario Propio | 25 | CasaToro | 1 | Usados |
| 27 | 01/09/2024 | PTA | 52 | Inventario Propio | 26 | CasaToro | 1 | Usados |
| 28 | 01/01/2024 | PTA | 52 | Consignacion | 1 | CasaToro | 1 | Usados |
| 29 | 01/02/2024 | PTA | 52 | Consignacion | 0 | CasaToro | 1 | Usados |
| 30 | 01/03/2024 | PTA | 52 | Consignacion | 0 | CasaToro | 1 | Usados |
| 31 | 01/04/2024 | PTA | 52 | Consignacion | 0 | CasaToro | 1 | Usados |
| 32 | 01/05/2024 | PTA | 52 | Consignacion | 1 | CasaToro | 1 | Usados |
| 33 | 01/06/2024 | PTA | 52 | Consignacion | 0 | CasaToro | 1 | Usados |
| 34 | 01/07/2024 | PTA | 52 | Consignacion | 1 | CasaToro | 1 | Usados |
| 35 | 01/08/2024 | PTA | 52 | Consignacion | 2 | CasaToro | 1 | Usados |
| 36 | 01/09/2024 | PTA | 52 | Consignacion | 4 | CasaToro | 1 | Usados |
| 37 | 01/01/2024 | CALLE 135 | 14 | Inventario Propio | 21 | CasaToro | 1 | Usados |
| 38 | 01/02/2024 | CALLE 135 | 14 | Inventario Propio | 0 | CasaToro | 1 | Usados |
| 39 | 01/03/2024 | CALLE 135 | 14 | Inventario Propio | 0 | CasaToro | 1 | Usados |
| 40 | 01/04/2024 | CALLE 135 | 14 | Inventario Propio | 0 | CasaToro | 1 | Usados |
| 41 | 01/05/2024 | CALLE 135 | 14 | Inventario Propio | 0 | CasaToro | 1 | Usados |
| 42 | 01/06/2024 | CALLE 135 | 14 | Inventario Propio | 0 | CasaToro | 1 | Usados |
| 43 | 01/07/2024 | CALLE 135 | 14 | Inventario Propio | 0 | CasaToro | 1 | Usados |
| 44 | 01/08/2024 | CALLE 135 | 14 | Inventario Propio | 0 | CasaToro | 1 | Usados |
| 45 | 01/09/2024 | CALLE 135 | 14 | Inventario Propio | 0 | CasaToro | 1 | Usados |
| 46 | 01/01/2024 | CALLE 135 | 14 | Consignacion | 9 | CasaToro | 1 | Usados |
| 47 | 01/02/2024 | CALLE 135 | 14 | Consignacion | 0 | CasaToro | 1 | Usados |
| 48 | 01/03/2024 | CALLE 135 | 14 | Consignacion | 0 | CasaToro | 1 | Usados |
| 49 | 01/04/2024 | CALLE 135 | 14 | Consignacion | 0 | CasaToro | 1 | Usados |
| 50 | 01/05/2024 | CALLE 135 | 14 | Consignacion | 0 | CasaToro | 1 | Usados |
| 51 | 01/06/2024 | CALLE 135 | 14 | Consignacion | 0 | CasaToro | 1 | Usados |
| 52 | 01/07/2024 | CALLE 135 | 14 | Consignacion | 0 | CasaToro | 1 | Usados |
| 53 | 01/08/2024 | CALLE 135 | 14 | Consignacion | 0 | CasaToro | 1 | Usados |
| 54 | 01/09/2024 | CALLE 135 | 14 | Consignacion | 0 | CasaToro | 1 | Usados |
| 55 | 01/01/2024 | PREMIUM 183 | 148 | Inventario Propio | 15 | CasaToro | 1 | Usados |
| 56 | 01/02/2024 | PREMIUM 183 | 148 | Inventario Propio | 9 | CasaToro | 1 | Usados |
| 57 | 01/03/2024 | PREMIUM 183 | 148 | Inventario Propio | 13 | CasaToro | 1 | Usados |
| 58 | 01/04/2024 | PREMIUM 183 | 148 | Inventario Propio | 5 | CasaToro | 1 | Usados |
| 59 | 01/05/2024 | PREMIUM 183 | 148 | Inventario Propio | 18 | CasaToro | 1 | Usados |
| 60 | 01/06/2024 | PREMIUM 183 | 148 | Inventario Propio | 8 | CasaToro | 1 | Usados |
| 61 | 01/07/2024 | PREMIUM 183 | 148 | Inventario Propio | 12 | CasaToro | 1 | Usados |
| 62 | 01/08/2024 | PREMIUM 183 | 148 | Inventario Propio | 14 | CasaToro | 1 | Usados |
| 63 | 01/09/2024 | PREMIUM 183 | 148 | Inventario Propio | 10 | CasaToro | 1 | Usados |
| 64 | 01/01/2024 | PREMIUM 183 | 148 | Consignacion | 0 | CasaToro | 1 | Usados |
| 65 | 01/02/2024 | PREMIUM 183 | 148 | Consignacion | 0 | CasaToro | 1 | Usados |
| 66 | 01/03/2024 | PREMIUM 183 | 148 | Consignacion | 0 | CasaToro | 1 | Usados |
| 67 | 01/04/2024 | PREMIUM 183 | 148 | Consignacion | 0 | CasaToro | 1 | Usados |
| 68 | 01/05/2024 | PREMIUM 183 | 148 | Consignacion | 0 | CasaToro | 1 | Usados |
| 69 | 01/06/2024 | PREMIUM 183 | 148 | Consignacion | 0 | CasaToro | 1 | Usados |
| 70 | 01/07/2024 | PREMIUM 183 | 148 | Consignacion | 0 | CasaToro | 1 | Usados |
| 71 | 01/08/2024 | PREMIUM 183 | 148 | Consignacion | 0 | CasaToro | 1 | Usados |
| 72 | 01/09/2024 | PREMIUM 183 | 148 | Consignacion | 2 | CasaToro | 1 | Usados |
| 73 | 01/01/2024 | PREMIUM 116 | 185 | Inventario Propio | 7 | CasaToro | 1 | Usados Usados Usados Usados Usados Usados Usados Usados Usados Usados Usados Usados Usados Usados Usados Usados Usados Usados |
| 74 | 01/02/2024 | PREMIUM 116 | 185 | Inventario Propio | 5 | CasaToro | 1 | Usados |
| 75 | 01/03/2024 | PREMIUM 116 | 185 | Inventario Propio | 6 | CasaToro | 1 | Usados |
| 76 | 01/04/2024 | PREMIUM 116 | 185 | Inventario Propio | 8 | CasaToro | 1 | Usados |
| 77 | 01/05/2024 | PREMIUM 116 | 185 | Inventario Propio | 10 | CasaToro | 1 | Usados |
| 78 | 01/06/2024 | PREMIUM 116 | 185 | Inventario Propio | 8 | CasaToro | 1 | Usados |
| 79 | 01/07/2024 | PREMIUM 116 | 185 | Inventario Propio | 15 | CasaToro | 1 | Usados |
| 80 | 01/08/2024 | PREMIUM 116 | 185 | Inventario Propio | 10 | CasaToro | 1 | Usados |
| 81 | 01/09/2024 | PREMIUM 116 | 185 | Inventario Propio | 6 | CasaToro | 1 | Usados |
| 82 | 01/01/2024 | PREMIUM 116 | 185 | Consignacion | 0 | CasaToro | 1 | Usados |
| 83 | 01/02/2024 | PREMIUM 116 | 185 | Consignacion | 0 | CasaToro | 1 | Usados |
| 84 | 01/03/2024 | PREMIUM 116 | 185 | Consignacion | 0 | CasaToro | 1 | Usados |
| 85 | 01/04/2024 | PREMIUM 116 | 185 | Consignacion | 0 | CasaToro | 1 | Usados |
| 86 | 01/05/2024 | PREMIUM 116 | 185 | Consignacion | 0 | CasaToro | 1 | Usados |
| 87 | 01/06/2024 | PREMIUM 116 | 185 | Consignacion | 0 | CasaToro | 1 | Usados |
| 88 | 01/07/2024 | PREMIUM 116 | 185 | Consignacion | 0 | CasaToro | 1 | Usados |
| 89 | 01/08/2024 | PREMIUM 116 | 185 | Consignacion | 1 | CasaToro | 1 | Usados |
| 90 | 01/09/2024 | PREMIUM 116 | 185 | Consignacion | 3 | CasaToro | 1 | Usados |
| 91 | 01/01/2024 | chia | 60 | Inventario Propio | 36 | CasaToro | 1 | Usados |
| 92 | 01/02/2024 | chia | 60 | Inventario Propio | 29 | CasaToro | 1 | Usados |
| 93 | 01/03/2024 | chia | 60 | Inventario Propio | 31 | CasaToro | 1 | Usados |
| 94 | 01/04/2024 | chia | 60 | Inventario Propio | 20 | CasaToro | 1 | Usados |
| 95 | 01/05/2024 | chia | 60 | Inventario Propio | 33 | CasaToro | 1 | Usados |
| 96 | 01/06/2024 | chia | 60 | Inventario Propio | 21 | CasaToro | 1 | Usados |
| 97 | 01/07/2024 | chia | 60 | Inventario Propio | 22 | CasaToro | 1 | Usados |
| 98 | 01/08/2024 | chia | 60 | Inventario Propio | 26 | CasaToro | 1 | Usados |
| 99 | 01/09/2024 | chia | 60 | Inventario Propio | 20 | CasaToro | 1 | Usados |
| 100 | 01/01/2024 | chia | 60 | Consignacion | 1 | CasaToro | 1 | Usados |
| 101 | 01/02/2024 | chia | 60 | Consignacion | 2 | CasaToro | 1 | Usados |
| 102 | 01/03/2024 | chia | 60 | Consignacion | 3 | CasaToro | 1 | Usados |
| 103 | 01/04/2024 | chia | 60 | Consignacion | 2 | CasaToro | 1 | Usados |
| 104 | 01/05/2024 | chia | 60 | Consignacion | 1 | CasaToro | 1 | Usados |
| 105 | 01/06/2024 | chia | 60 | Consignacion | 0 | CasaToro | 1 | Usados |
| 106 | 01/07/2024 | chia | 60 | Consignacion | 1 | CasaToro | 1 | Usados |
| 107 | 01/08/2024 | chia | 60 | Consignacion | 1 | CasaToro | 1 | Usados |
| 108 | 01/09/2024 | chia | 60 | Consignacion | 9 | CasaToro | 1 | Usados |
| 109 | 01/01/2024 | av cali | 151 | Inventario Propio | 27 | CasaToro | 1 | Usados |
| 110 | 01/02/2024 | av cali | 151 | Inventario Propio | 17 | CasaToro | 1 | Usados |
| 111 | 01/03/2024 | av cali | 151 | Inventario Propio | 24 | CasaToro | 1 | Usados |
| 112 | 01/04/2024 | av cali | 151 | Inventario Propio | 19 | CasaToro | 1 | Usados |
| 113 | 01/05/2024 | av cali | 151 | Inventario Propio | 37 | CasaToro | 1 | Usados |
| 114 | 01/06/2024 | av cali | 151 | Inventario Propio | 25 | CasaToro | 1 | Usados |
| 115 | 01/07/2024 | av cali | 151 | Inventario Propio | 17 | CasaToro | 1 | Usados |
| 116 | 01/08/2024 | av cali | 151 | Inventario Propio | 22 | CasaToro | 1 | Usados |
| 117 | 01/09/2024 | av cali | 151 | Inventario Propio | 18 | CasaToro | 1 | Usados |
| 118 | 01/01/2024 | av cali | 151 | Consignacion | 4 | CasaToro | 1 | Usados |
| 119 | 01/02/2024 | av cali | 151 | Consignacion | 0 | CasaToro | 1 | Usados |
| 120 | 01/03/2024 | av cali | 151 | Consignacion | 2 | CasaToro | 1 | Usados |
| 121 | 01/04/2024 | av cali | 151 | Consignacion | 1 | CasaToro | 1 | Usados |
| 122 | 01/05/2024 | av cali | 151 | Consignacion | 0 | CasaToro | 1 | Usados |
| 123 | 01/06/2024 | av cali | 151 | Consignacion | 1 | CasaToro | 1 | Usados |
| 124 | 01/07/2024 | av cali | 151 | Consignacion | 1 | CasaToro | 1 | Usados |
| 125 | 01/08/2024 | av cali | 151 | Consignacion | 3 | CasaToro | 1 | Usados |
| 126 | 01/09/2024 | av cali | 151 | Consignacion | 2 | CasaToro | 1 | Usados |
| 127 | 01/01/2024 | compras | 134 | Inventario Propio | 2 | CasaToro | 1 | Usados |
| 128 | 01/02/2024 | compras | 134 | Inventario Propio | 1 | CasaToro | 1 | Usados |
| 129 | 01/03/2024 | compras | 134 | Inventario Propio | 0 | CasaToro | 1 | Usados |
| 130 | 01/04/2024 | compras | 134 | Inventario Propio | 1 | CasaToro | 1 | Usados |
| 131 | 01/05/2024 | compras | 134 | Inventario Propio | 1 | CasaToro | 1 | Usados |
| 132 | 01/06/2024 | compras | 134 | Inventario Propio | 7 | CasaToro | 1 | Usados |
| 133 | 01/07/2024 | compras | 134 | Inventario Propio | 3 | CasaToro | 1 | Usados |
| 134 | 01/08/2024 | compras | 134 | Inventario Propio | 5 | CasaToro | 1 | Usados |
| 135 | 01/09/2024 | compras | 134 | Inventario Propio | 3 | CasaToro | 1 | Usados |
| 136 | 01/01/2024 | compras | 134 | Consignacion | 0 | CasaToro | 1 | Usados |
| 137 | 01/02/2024 | compras | 134 | Consignacion | 0 | CasaToro | 1 | Usados |
| 138 | 01/03/2024 | compras | 134 | Consignacion | 0 | CasaToro | 1 | Usados |
| 139 | 01/04/2024 | compras | 134 | Consignacion | 0 | CasaToro | 1 | Usados |
| 140 | 01/05/2024 | compras | 134 | Consignacion | 0 | CasaToro | 1 | Usados |
| 141 | 01/06/2024 | compras | 134 | Consignacion | 0 | CasaToro | 1 | Usados |
| 142 | 01/07/2024 | compras | 134 | Consignacion | 0 | CasaToro | 1 | Usados |
| 143 | 01/08/2024 | compras | 134 | Consignacion | 0 | CasaToro | 1 | Usados |
| 144 | 01/09/2024 | compras | 134 | Consignacion | 0 | CasaToro | 1 | Usados |
| 145 | 01/01/2024 | Fuera std | 63 | Inventario Propio | 8 | CasaToro | 1 | Usados |
| 146 | 01/02/2024 | Fuera std | 63 | Inventario Propio | 5 | CasaToro | 1 | Usados |
| 147 | 01/03/2024 | Fuera std | 63 | Inventario Propio | 3 | CasaToro | 1 | Usados |
| 148 | 01/04/2024 | Fuera std | 63 | Inventario Propio | 7 | CasaToro | 1 | Usados |
| 149 | 01/05/2024 | Fuera std | 63 | Inventario Propio | 15 | CasaToro | 1 | Usados |
| 150 | 01/06/2024 | Fuera std | 63 | Inventario Propio | 13 | CasaToro | 1 | Usados |
| 151 | 01/07/2024 | Fuera std | 63 | Inventario Propio | 9 | CasaToro | 1 | Usados |
| 152 | 01/08/2024 | Fuera std | 63 | Inventario Propio | 4 | CasaToro | 1 | Usados |
| 153 | 01/09/2024 | Fuera std | 63 | Inventario Propio | 2 | CasaToro | 1 | Usados |
| 154 | 01/01/2024 | Fuera std | 63 | Consignacion | 0 | CasaToro | 1 | Usados |
| 155 | 01/02/2024 | Fuera std | 63 | Consignacion | 0 | CasaToro | 1 | Usados |
| 156 | 01/03/2024 | Fuera std | 63 | Consignacion | 0 | CasaToro | 1 | Usados |
| 157 | 01/04/2024 | Fuera std | 63 | Consignacion | 0 | CasaToro | 1 | Usados |
| 158 | 01/05/2024 | Fuera std | 63 | Consignacion | 0 | CasaToro | 1 | Usados |
| 159 | 01/06/2024 | Fuera std | 63 | Consignacion | 0 | CasaToro | 1 | Usados |
| 160 | 01/07/2024 | Fuera std | 63 | Consignacion | 0 | CasaToro | 1 | Usados |
| 161 | 01/08/2024 | Fuera std | 63 | Consignacion | 0 | CasaToro | 1 | Usados |
| 162 | 01/09/2024 | Fuera std | 63 | Consignacion | 0 | CasaToro | 1 | Usados |
| 163 | 01/01/2024 | Subasta | 1234 | Consignacion | 30 | CasaToro | 1 | Usados |
| 164 | 01/02/2024 | Subasta | 1234 | Consignacion | 61 | CasaToro | 1 | Usados |
| 165 | 01/03/2024 | Subasta | 1234 | Consignacion | 59 | CasaToro | 1 | Usados |
| 166 | 01/04/2024 | Subasta | 1234 | Consignacion | 47 | CasaToro | 1 | Usados |
| 167 | 01/05/2024 | Subasta | 1234 | Consignacion | 81 | CasaToro | 1 | Usados |
| 168 | 01/06/2024 | Subasta | 1234 | Consignacion | 43 | CasaToro | 1 | Usados |
| 169 | 01/07/2024 | Subasta | 1234 | Consignacion | 87 | CasaToro | 1 | Usados |
| 170 | 01/08/2024 | Subasta | 1234 | Consignacion | 86 | CasaToro | 1 | Usados |
| 171 | 01/09/2024 | Subasta | 1234 | Consignacion | 89 | CasaToro | 1 | Usados |
| 172 | 01/10/2024 | Subasta | 1234 | Consignacion | 27 | CasaToro | 1 | Usados |
| 173 | 01/10/2024 | Fuera std | 63 | Consignacion | 2 | CasaToro | 1 | Usados |
| 174 | 01/10/2024 | 170 | 224 | Consignacion | 2 | CasaToro | 1 | Usados |
| 175 | 01/10/2024 | chia | 60 | Consignacion | 1 | CasaToro | 1 | Usados |
| 176 | 01/10/2024 | av 68 | 3 | Consignacion | 1 | CasaToro | 1 | Usados |

## 3.4 Tablas de fecha automáticas

Las crea Power BI por cada columna de fecha cuando la inteligencia de tiempo automática está activa (5.4); no vienen de una base. Cada una cubre los años completos entre la fecha mínima y la máxima de su columna de origen. Columnas e IDs en 6.2.

| Tabla | Columna de fecha que la origina | Rango (expresión DAX) | Columnas | Estado de uso de sus columnas |
|---|---|---|---:|---|
| DateTableTemplate_59843563-01d2-4298-8339-7c76c71dab6e | Plantilla (sin relación) | `Calendar(Date(2015,1,1), Date(2015,1,1))` | 7 | Uso desconocido 1, Uso técnico 6 |
| LocalDateTable_0bd017bb-958b-437d-a4e4-f1d8181af785 | Inventario VO[FechaFactura] | `Calendar(Date(Year(MIN('Inventario VO'[FechaFactura])), 1, 1), Date(Year(MAX('Inventario VO'[FechaFactura])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_1997422b-301e-407c-b06e-a5969b431445 | entregas_totales[fechamatriculacion] | `Calendar(Date(Year(MIN('entregas_totales'[fechamatriculacion])), 1, 1), Date(Year(MAX('entregas_totales'[fechamatriculacion])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_1a6f0714-28d6-48cf-a1f7-08e767e2d422 | FacturadosNoEntregadosVN_VO[FechaFacturaPrincipal] | `Calendar(Date(Year(MIN('FacturadosNoEntregadosVN_VO'[FechaFacturaPrincipal])), 1, 1), Date(Year(MAX('FacturadosNoEntregadosVN_VO'[FechaFacturaPrincipal])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_1d34ebb3-e5df-46cf-a065-7ad89747cb22 | Calendario[Fecha] | `Calendar(Date(Year(MIN('Calendario'[Fecha])), 1, 1), Date(Year(MAX('Calendario'[Fecha])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_297d685a-3029-4779-ac84-f935fc11a3bd | entregas_totales[fechadecorte] | `Calendar(Date(Year(MIN('entregas_totales'[fechadecorte])), 1, 1), Date(Year(MAX('entregas_totales'[fechadecorte])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_2b5ce7f8-dd8a-423a-b1c8-f4090442f8b0 | FECHA ACTUALIZACIÓN[Fecha] | `Calendar(Date(Year(MIN('FECHA ACTUALIZACIÓN'[Fecha])), 1, 1), Date(Year(MAX('FECHA ACTUALIZACIÓN'[Fecha])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_3b334399-f423-4340-963f-b627defa1ebf | spiga_Compras_SEL_StockVO[Inicio de mes] | `Calendar(Date(Year(MIN('spiga_Compras_SEL_StockVO'[Inicio de mes])), 1, 1), Date(Year(MAX('spiga_Compras_SEL_StockVO'[Inicio de mes])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_4da35f37-b556-4017-adb3-82fd633cb2d4 | FacturadosNoEntregadosVN_VO[FechaEntregaCliente] | `Calendar(Date(Year(MIN('FacturadosNoEntregadosVN_VO'[FechaEntregaCliente])), 1, 1), Date(Year(MAX('FacturadosNoEntregadosVN_VO'[FechaEntregaCliente])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_504fdba9-182a-48ff-83b2-01fe8d3d91aa | CustodioCompras[FechaAlta] | `Calendar(Date(Year(MIN('CustodioCompras'[FechaAlta])), 1, 1), Date(Year(MAX('CustodioCompras'[FechaAlta])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_5506d67c-3620-498b-b6d1-ac540de0ce21 | entregas_totales[fechafactura] | `Calendar(Date(Year(MIN('entregas_totales'[fechafactura])), 1, 1), Date(Year(MAX('entregas_totales'[fechafactura])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_59b1ab63-a0e5-44fa-9eb7-70a253611d62 | Inventario VO[FechaDeCorte] | `Calendar(Date(Year(MIN('Inventario VO'[FechaDeCorte])), 1, 1), Date(Year(MAX('Inventario VO'[FechaDeCorte])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_6782c623-dedf-4a0d-a43e-56e8ba3d48df | Inventario VO[Fecha] | `Calendar(Date(Year(MIN('Inventario VO'[Fecha])), 1, 1), Date(Year(MAX('Inventario VO'[Fecha])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_67b2e102-bfb4-49a1-85ff-61fba9d9d389 | FacturadosNoEntregadosVN_VO[FechaVenta] | `Calendar(Date(Year(MIN('FacturadosNoEntregadosVN_VO'[FechaVenta])), 1, 1), Date(Year(MAX('FacturadosNoEntregadosVN_VO'[FechaVenta])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_71f2c9a5-7e05-4f6c-a48f-c1f2c23a8cfd | VO[FECHA] | `Calendar(Date(Year(MIN('VO'[FECHA])), 1, 1), Date(Year(MAX('VO'[FECHA])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_7713ebb4-2adf-4e60-a978-a98a05e700ad | FacturadosNoEntregadosVN_VO[FechaDeCorte] | `Calendar(Date(Year(MIN('FacturadosNoEntregadosVN_VO'[FechaDeCorte])), 1, 1), Date(Year(MAX('FacturadosNoEntregadosVN_VO'[FechaDeCorte])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_8866e266-07ef-4ea1-a59a-9b59a89873b4 | CustodioCompras[fechadecorte] | `Calendar(Date(Year(MIN('CustodioCompras'[fechadecorte])), 1, 1), Date(Year(MAX('CustodioCompras'[fechadecorte])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_88e658dd-ea51-409b-b97f-1fa708dec5f3 | entregas_totales[fechaentregacliente] | `Calendar(Date(Year(MIN('entregas_totales'[fechaentregacliente])), 1, 1), Date(Year(MAX('entregas_totales'[fechaentregacliente])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_8ca04138-3e89-48ea-a942-22f3410aeb84 | Stock_VO[FechaDeCorte] | `Calendar(Date(Year(MIN('Stock_VO'[FechaDeCorte])), 1, 1), Date(Year(MAX('Stock_VO'[FechaDeCorte])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_941c151a-9d7f-484f-b6bd-680e798f1d35 | spiga_Compras_SEL_StockVO[FechaRecepcion] | `Calendar(Date(Year(MIN('spiga_Compras_SEL_StockVO'[FechaRecepcion])), 1, 1), Date(Year(MAX('spiga_Compras_SEL_StockVO'[FechaRecepcion])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_951461f7-24e2-4270-88ab-5e76994dd265 | Inventarios_VN[FechaDeCorte] | `Calendar(Date(Year(MIN('Inventarios_VN'[FechaDeCorte])), 1, 1), Date(Year(MAX('Inventarios_VN'[FechaDeCorte])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_99149921-54f2-4f62-9041-9e79dca338c5 | entregas_totales[fechamod] | `Calendar(Date(Year(MIN('entregas_totales'[fechamod])), 1, 1), Date(Year(MAX('entregas_totales'[fechamod])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_a7e944ca-bee1-43c3-a140-d475369f027d | entregas_totales[Inicio del mes] | `Calendar(Date(Year(MIN('entregas_totales'[Inicio del mes])), 1, 1), Date(Year(MAX('entregas_totales'[Inicio del mes])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_a877fcdc-95cd-4948-b112-1b892e631a9d | Inventarios_VN[Fecha] | `Calendar(Date(Year(MIN('Inventarios_VN'[Fecha])), 1, 1), Date(Year(MAX('Inventarios_VN'[Fecha])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_a879bf02-d46e-42c0-ad14-ca4fffe9b177 | spiga_Compras_SEL_StockVO[FechaDeCorte] | `Calendar(Date(Year(MIN('spiga_Compras_SEL_StockVO'[FechaDeCorte])), 1, 1), Date(Year(MAX('spiga_Compras_SEL_StockVO'[FechaDeCorte])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_aaa88875-d2ac-4fc2-a385-a65ebcc25743 | CustodioCompras[Inicio de Mes] | `Calendar(Date(Year(MIN('CustodioCompras'[Inicio de Mes])), 1, 1), Date(Year(MAX('CustodioCompras'[Inicio de Mes])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_bac0e2b5-91dd-4334-9173-92ef06c1a6fc | runt_final[#Fecha] | `Calendar(Date(Year(MIN('runt_final'[#Fecha])), 1, 1), Date(Year(MAX('runt_final'[#Fecha])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_c719db26-a888-463b-ac8f-b42854648c6b | Inventarios_VN[FechaFactura] | `Calendar(Date(Year(MIN('Inventarios_VN'[FechaFactura])), 1, 1), Date(Year(MAX('Inventarios_VN'[FechaFactura])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_e27c67c8-303b-4b92-a7df-0540b05cd583 | VO[FECHA FINAL] | `Calendar(Date(Year(MIN('VO'[FECHA FINAL])), 1, 1), Date(Year(MAX('VO'[FECHA FINAL])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_ea517c7a-50b7-48bc-9421-fc41f51f92bd | FacturadosNoEntregadosVN_VO[Inicio De Mes] | `Calendar(Date(Year(MIN('FacturadosNoEntregadosVN_VO'[Inicio De Mes])), 1, 1), Date(Year(MAX('FacturadosNoEntregadosVN_VO'[Inicio De Mes])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_f16a6e6f-bb75-4c23-8207-9ffe5540fd9d | CustodioCompras[FechaAsiento] | `Calendar(Date(Year(MIN('CustodioCompras'[FechaAsiento])), 1, 1), Date(Year(MAX('CustodioCompras'[FechaAsiento])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_f1c833da-827f-486c-b595-4623a7dd3eac | FacturadosNoEntregadosVN_VO[Fecha nueva] | `Calendar(Date(Year(MIN('FacturadosNoEntregadosVN_VO'[Fecha nueva])), 1, 1), Date(Year(MAX('FacturadosNoEntregadosVN_VO'[Fecha nueva])), 12, 31))` | 7 | Uso técnico 7 |
| LocalDateTable_f91e47a0-6ec9-4757-8b8c-194a67c9ebb7 | spiga_Compras_SEL_StockVO[FechaAlta] | `Calendar(Date(Year(MIN('spiga_Compras_SEL_StockVO'[FechaAlta])), 1, 1), Date(Year(MAX('spiga_Compras_SEL_StockVO'[FechaAlta])), 12, 31))` | 7 | Uso técnico 7 |

## 3.5 Código desactivado (comentado)

Código que está en el PBIP pero no se ejecuta porque está comentado (`/* … */`, `//` o `--`). No es la fuente ni la lógica activa del tablero, pero se inventaría: muestra conexiones, filtros y cálculos que existieron o que alguien dejó como referencia. Las conexiones desactivadas también figuran en 3.1. El código completo, con sus comentarios, está en la sección indicada en «Dónde ver». Los comentarios que son notas en lenguaje natural (2) no se listan.

| # | Objeto | Lenguaje | Qué es | Línea | Inicio del código | Dónde ver |
|---:|---|---|---|---:|---|---|
| 1 | entregas_totales | Power Query (M) | Paso desactivado: Filtro de filas | 15 | #"Filas filtradas2" = Table.SelectRows(#"Filas filtradas1", each ([#"vw_UnidadDeNegocio (2).Permisos_Marcas"] = "Usados")), | 4.4 |
| 2 | runt_final | Power Query (M) | Conexión desactivada: AmazonRedshift.Database · Servidor `nebula-ds-redshift-cluster01.ci4nlgkja79o.us-west-2.redshift.amazonaws.com` · base `runt` | 1 | let Origen = AmazonRedshift.Database("nebula-ds-redshift-cluster01.ci4nlgkja79o.us-west-2.redshift.amazonaws.com","runt"), public = Origen{[Name="public"]}[Data [sigue] | 4.10 |
| 3 | [#_Entregas] | DAX | Expresión DAX desactivada | 3 | DISTINCTCOUNTNOBLANK(FacturadosNoEntregadosVN_VO[vin Consignación]) +SUM(entregas_totales[Cantidad]) +SUM(FacturadosNoEntregadosVN_VO[Cantidad]) | 7 |
| 4 | [#_Precio] | DAX | Expresión DAX desactivada | 1 | + SUM(Inventario_VO[valorCompra]) + SUM(Inventarios_VN[valorcompra]) | 7 |
| 5 | [#_Traspasos] | DAX | Expresión DAX desactivada | 4 | CALCULATE( SUM('VO'), USERELATIONSHIP( 'LinkTable'[Llave VO], 'VO - Excluyente'[Llave VO] ) ) CALCULATE( DISTINCTCOUNT('Trámites'[id]), FILTER('Trámites',[estad [sigue] | 7 |
| 6 | [#_Matrículas] | DAX | Expresión DAX desactivada | 2 | CALCULATE( SUM('runt_final'[Cantidad]), USERELATIONSHIP( 'LinkTable'[Llave Runt], 'runt_final'[Llave Runt] ) ) | 7 |
| 7 | [#_InventarioDisponible] | DAX | Expresión DAX desactivada | 1 | CALCULATE(DISTINCTCOUNT(Inventarios_VN[vin]),Inventarios_VN[DescripcionCompraEstados]="Disponible", Inventarios_VN[UsoDestino]<>"En Consignacion", Inventarios_V [sigue] | 7 |
| 8 | [#_InventarioDisponible] | DAX | Expresión DAX desactivada (comentario sin cierre: llega hasta el final) | 7 | CALCULATE(DISTINCTCOUNT(Inventario_VO[vin]),Inventario_VO[DescripcionCompraEstados]="Disponible",Inventario_VO[UsoDestino]<>"Fuera de Standar",Inventario_VO[pac [sigue] | 7 |
| 9 | [#_Clientes] | DAX | Expresión DAX desactivada | 2 | + DISTINCTCOUNTNOBLANK(FacturadosNoEntregadosVN_VO[Llave Tercero]) | 7 |
| 10 | [#_Recurrencia] | DAX | Expresión DAX desactivada | 1 | AVERAGE(Tercero[Entregas]) | 7 |
| 11 | LinkTable (tabla calculada) | DAX | Expresión DAX desactivada | 4 | SELECTCOLUMNS('CustodioCompras',"Llave",[Llave]), | 6.1 |
| 12 | LinkTable (tabla calculada) | DAX | Expresión DAX desactivada | 7 | SELECTCOLUMNS('spiga_Compras_SEL_StockVO',"Llave",[Llave]), | 6.1 |
| 13 | Tercero (tabla calculada) | DAX | Expresión DAX desactivada | 2 | ,SELECTCOLUMNS(FacturadosNoEntregadosVN_VO,"Llave",[Llave Tercero]))) | 6.1 |
| 14 | Tercero[Entregas] | DAX | Expresión DAX desactivada | 2 | CALCULATE(SUM(FacturadosNoEntregadosVN_VO[cantidad]),FILTER(FacturadosNoEntregadosVN_VO,[Llave Tercero]='Tercero'[Llave])) | 6.1 |
| 15 | Tercero[Recurrencia] | DAX | Expresión DAX desactivada | 6 | [Entregas] <= 20, "Ocasional (11-20 Entregas)", | 6.1 |
| 16 | Tercero[Orden Recurrencia] | DAX | Expresión DAX desactivada | 6 | [Entregas] <= 20, "Ocasional (11-20 Entregas)", | 6.1 |
| 17 | Tercero[Días Entre Visitas] | DAX | Expresión DAX desactivada | 3 | VAR MinFact = CALCULATE(min(FacturadosNoEntregadosVN_VO[Fecha nueva]),FILTER(FacturadosNoEntregadosVN_VO,[Llave Tercero]='Tercero'[Llave])) VAR MaxFact = CALCUL [sigue] | 6.1 |
| 18 | Tercero[Última Visita a Hoy] | DAX | Expresión DAX desactivada | 2 | VAR MaxFact = CALCULATE(max(FacturadosNoEntregadosVN_VO[Fecha nueva]),FILTER(FacturadosNoEntregadosVN_VO,[Llave Tercero]='Tercero'[Llave])) COALESCE(MAX(MaxEntr [sigue] | 6.1 |

# 4. Transformaciones (Power Query/M)

El código M completo de cada consulta está aquí una sola vez. Los renombres y tipos finales por columna están en la Matriz A (columnas «Nombre en origen» y «Tipo»), no se repiten en la tabla de pasos.

## 4.1 _Medidas (partición `_Medidas`, 2 pasos)

Evidencia: `GC - Usados.SemanticModel/definition/tables/_Medidas.tmdl`.

```m
let
    Origen = Table.FromRows(Json.Document(Binary.Decompress(Binary.FromText("i44FAA==", BinaryEncoding.Base64), Compression.Deflate)), let _t = ((type nullable text) meta [Serialized.Text = true]) in type table [Columna1 = _t]),
    #"Tipo cambiado" = Table.TransformColumnTypes(Origen,{{"Columna1", type text}})
in
    #"Tipo cambiado"
```

| # | Paso | Operación | Columnas afectadas |
|---:|---|---|---|
| 1 | Origen | Tabla embebida | — |
| 2 | Tipo cambiado | Cambio de tipo | 1 cambio(s) de tipo: Columna1 |

## 4.2 buybags_view (partición `buybags_view`, 6 pasos)

Evidencia: `GC - Usados.SemanticModel/definition/tables/buybags_view.tmdl`.

```m
let
    Origen = AmazonAthena.Databases("Athena_ODBC2", null, []),
    AwsDataCatalog_Database = Origen{[Name="AwsDataCatalog",Kind="Database"]}[Data],
    batuu_backend_db_Schema = AwsDataCatalog_Database{[Name="batuu_backend_db",Kind="Schema"]}[Data],
    buybags_view_Table = batuu_backend_db_Schema{[Name="buybags_view",Kind="Table"]}[Data],
    #"Otras columnas quitadas" = Table.SelectColumns(buybags_view_Table,{"plate", "standard"}),
    #"Duplicados quitados" = Table.Distinct(#"Otras columnas quitadas", {"plate"})
in
    #"Duplicados quitados"
```

| # | Paso | Operación | Columnas afectadas |
|---:|---|---|---|
| 1 | Origen | Origen | — |
| 2 | AwsDataCatalog_Database | Navegación | — |
| 3 | batuu_backend_db_Schema | Navegación | — |
| 4 | buybags_view_Table | Navegación | — |
| 5 | Otras columnas quitadas | Selección de columnas | plate, standard |
| 6 | Duplicados quitados | Quitar duplicados | — |

## 4.3 CustodioCompras (partición `CustodioCompras`, 10 pasos)

Evidencia: `GC - Usados.SemanticModel/definition/tables/CustodioCompras.tmdl`.

```m
let
    Origen = PowerPlatform.Dataflows(null),
    Workspaces = Origen{[Id="Workspaces"]}[Data],
    #"b2ee365d-2f16-431d-a22b-a3d39f915104" = Workspaces{[workspaceId="b2ee365d-2f16-431d-a22b-a3d39f915104"]}[Data],
    #"b8a56a41-261b-47ff-8085-1fc406ba92de" = #"b2ee365d-2f16-431d-a22b-a3d39f915104"{[dataflowId="b8a56a41-261b-47ff-8085-1fc406ba92de"]}[Data],
    Custodio_ = #"b8a56a41-261b-47ff-8085-1fc406ba92de"{[entity="Custodio",version=""]}[Data],
    #"Columna duplicada" = Table.DuplicateColumn(Custodio_, "fechadecorte", "fechadecorte - Copia"),
    #"Inicio del mes calculado" = Table.TransformColumns(#"Columna duplicada",{{"fechadecorte - Copia", Date.StartOfMonth, type datetime}}),
    #"Columnas con nombre cambiado" = Table.RenameColumns(#"Inicio del mes calculado",{{"fechadecorte - Copia", "Inicio de Mes"}}),
    #"Tipo cambiado" = Table.TransformColumnTypes(#"Columnas con nombre cambiado",{{"Inicio de Mes", type date}}),
    #"Filas filtradas" = Table.SelectRows(#"Tipo cambiado", each [Inicio de Mes] >= #date(2025, 1, 1))
in
    #"Filas filtradas"
```

| # | Paso | Operación | Columnas afectadas |
|---:|---|---|---|
| 1 | Origen | Origen (PowerPlatform.Dataflows) | — |
| 2 | Workspaces | Navegación | — |
| 3 | b2ee365d-2f16-431d-a22b-a3d39f915104 | Navegación | — |
| 4 | b8a56a41-261b-47ff-8085-1fc406ba92de | Expresión | Data |
| 5 | Custodio_ | Expresión | Data |
| 6 | Columna duplicada | Duplicar columna | — |
| 7 | Inicio del mes calculado | Transformación de columnas | fechadecorte - Copia |
| 8 | Columnas con nombre cambiado | Renombrado | 1 renombre(s) |
| 9 | Tipo cambiado | Cambio de tipo | 1 cambio(s) de tipo: Inicio de Mes |
| 10 | Filas filtradas | Filtro de filas | Inicio de Mes |

## 4.4 entregas_totales (partición `entregas_totales`, 21 pasos)

Evidencia: `GC - Usados.SemanticModel/definition/tables/entregas_totales.tmdl`.

```m
let
    Origen = AmazonAthena.Databases("Athena_ODBC2", null, []),
    AwsDataCatalog_Database = Origen{[Name="AwsDataCatalog",Kind="Database"]}[Data],
    bi_materialized_data_Schema = AwsDataCatalog_Database{[Name="bi_materialized_data",Kind="Schema"]}[Data],
    entregas_totales_Table = bi_materialized_data_Schema{[Name="entregas_totales",Kind="Table"]}[Data],
    #"Columna duplicada" = Table.DuplicateColumn(entregas_totales_Table, "idempresas", "idempresas - Copia"),
    #"Columna duplicada1" = Table.DuplicateColumn(#"Columna duplicada", "codigocentro", "codigocentro - Copia"),
    #"Columna duplicada2" = Table.DuplicateColumn(#"Columna duplicada1", "codigoseccion", "codigoseccion - Copia"),
    #"Columnas combinadas" = Table.CombineColumns(Table.TransformColumnTypes(#"Columna duplicada2", {{"idempresas - Copia", type text}, {"codigocentro - Copia", type text}, {"codigoseccion - Copia", type text}}, "es-CO"),{"idempresas - Copia", "codigocentro - Copia", "codigoseccion - Copia"},Combiner.CombineTextByDelimiter("", QuoteStyle.None),"ECS"),
    #"Consultas combinadas" = Table.NestedJoin(#"Columnas combinadas", {"ECS"}, #"vw_UnidadDeNegocio (2)", {"ECS"}, "vw_UnidadDeNegocio (2)", JoinKind.LeftOuter),
    #"Se expandió vw_UnidadDeNegocio (2)" = Table.ExpandTableColumn(#"Consultas combinadas", "vw_UnidadDeNegocio (2)", {"NombreUnidadNegocio", "Permisos_Marcas"}, {"vw_UnidadDeNegocio (2).NombreUnidadNegocio", "vw_UnidadDeNegocio (2).Permisos_Marcas"}),
    #"Filas filtradas" = Table.SelectRows(#"Se expandió vw_UnidadDeNegocio (2)", each ([esultimamodificacion] = 1)),
    #"Tipo cambiado" = Table.TransformColumnTypes(#"Filas filtradas",{{"fechaentregacliente", type date}}),
    #"Filas filtradas1" = Table.SelectRows(#"Tipo cambiado", each [fechaentregacliente] >= #date(2025, 1, 1)),
    /*#"Filas filtradas2" = Table.SelectRows(#"Filas filtradas1", each ([#"vw_UnidadDeNegocio (2).Permisos_Marcas"] = "Usados")),*/
    #"Columnas con nombre cambiado" = Table.RenameColumns(#"Filas filtradas1",{{"vin", "VIN"}, {"vw_UnidadDeNegocio (2).Permisos_Marcas", "CaseUnidadNegocio"}}),
    #"Columna duplicada3" = Table.DuplicateColumn(#"Columnas con nombre cambiado", "fechaentregacliente", "fechaentregacliente - Copia"),
    #"Inicio del mes calculado" = Table.TransformColumns(#"Columna duplicada3",{{"fechaentregacliente - Copia", Date.StartOfMonth, type date}}),
    #"Columnas con nombre cambiado1" = Table.RenameColumns(#"Inicio del mes calculado",{{"fechaentregacliente - Copia", "Inicio del mes"}}),
    #"Poner En Mayúsculas Cada Palabra" = Table.TransformColumns(#"Columnas con nombre cambiado1",{{"combustible", Text.Proper, type text}}),
    #"Valor reemplazado" = Table.ReplaceValue(
    #"Poner En Mayúsculas Cada Palabra",
    null,
    "N/A",
    Replacer.ReplaceValue,
    {"combustible"}
),
    #"Valor reemplazado1" = Table.ReplaceValue(#"Valor reemplazado","Sin Especificar","N/A",Replacer.ReplaceText,{"combustible"}),
    #"Filas filtradas2" = Table.SelectRows(#"Valor reemplazado1", each ([idempresas] <> 101))
in
    #"Filas filtradas2"
```

| # | Paso | Operación | Columnas afectadas |
|---:|---|---|---|
| 1 | Origen | Origen | — |
| 2 | AwsDataCatalog_Database | Navegación | — |
| 3 | bi_materialized_data_Schema | Navegación | — |
| 4 | entregas_totales_Table | Navegación | — |
| 5 | Columna duplicada | Duplicar columna | — |
| 6 | Columna duplicada1 | Duplicar columna | — |
| 7 | Columna duplicada2 | Duplicar columna | — |
| 8 | Columnas combinadas | Combinar columnas | idempresas - Copia, codigocentro - Copia, codigoseccion - Copia |
| 9 | Consultas combinadas | Combinación | ECS |
| 10 | Se expandió vw_UnidadDeNegocio (2) | Expansión | vw_UnidadDeNegocio (2).NombreUnidadNegocio, vw_UnidadDeNegocio (2).Permisos_Marcas |
| 11 | Filas filtradas | Filtro de filas | esultimamodificacion |
| 12 | Tipo cambiado | Cambio de tipo | 1 cambio(s) de tipo: fechaentregacliente |
| 13 | Filas filtradas1 | Filtro de filas | fechaentregacliente |
| 14 | Columnas con nombre cambiado | Renombrado | 2 renombre(s) |
| 15 | Columna duplicada3 | Duplicar columna | — |
| 16 | Inicio del mes calculado | Transformación de columnas | fechaentregacliente - Copia |
| 17 | Columnas con nombre cambiado1 | Renombrado | 1 renombre(s) |
| 18 | Poner En Mayúsculas Cada Palabra | Transformación de columnas | combustible |
| 19 | Valor reemplazado | Reemplazo de valores | — |
| 20 | Valor reemplazado1 | Reemplazo de valores | — |
| 21 | Filas filtradas2 | Filtro de filas | idempresas |

## 4.5 FacturadosNoEntregadosVN_VO (partición `FacturadosNoEntregadosVN_VO`, 25 pasos)

Evidencia: `GC - Usados.SemanticModel/definition/tables/FacturadosNoEntregadosVN_VO.tmdl`.

```m
let
    Origen = Sql.Database("USCVMCPSCB-10\PSCNOMINABD3", "pscservice_db", [Query="[[SQL de 5835 caracteres: ver «Consulta SQL» debajo]]"]),
    #"Columna duplicada" = Table.DuplicateColumn(Origen, "NombreVendedor", "NombreVendedor - Copia"),
    #"Columna duplicada1" = Table.DuplicateColumn(#"Columna duplicada", "DescripcionCompraTipos", "DescripcionCompraTipos - Copia"),
    #"Tipo cambiado" = Table.TransformColumnTypes(#"Columna duplicada1",{{"FechaDeCorte", type date}}),
    #"Filas filtradas" = Table.SelectRows(#"Tipo cambiado", each [FechaDeCorte] >= #date(2024, 1, 1)),
    #"Columnas quitadas" = Table.RemoveColumns(#"Filas filtradas",{"Matricula"}),
    #"Tipo cambiado1" = Table.TransformColumnTypes(#"Columnas quitadas",{{"IdGamas", Int64.Type}}),
    #"Consulta anexada" = Table.Combine({#"Tipo cambiado1", Consignados}),
    #"Tipo cambiado2" = Table.TransformColumnTypes(#"Consulta anexada",{{"FechaVenta", type date}}),
    #"Poner En Mayúsculas Cada Palabra" = Table.TransformColumns(#"Tipo cambiado2",{{"NombreTerceroPrincipal", Text.Proper, type text}}),
    #"Columna duplicada2" = Table.DuplicateColumn(#"Poner En Mayúsculas Cada Palabra", "FechaVenta", "FechaDeCorte - Copia"),
    #"Columnas combinadas" = Table.CombineColumns(Table.TransformColumnTypes(#"Columna duplicada2", {{"FechaDeCorte - Copia", type text}}, "es-CO"),{"FechaDeCorte - Copia", "NombreVendedor - Copia", "DescripcionCompraTipos - Copia"},Combiner.CombineTextByDelimiter("", QuoteStyle.None),"Omitir"),
    #"Valor reemplazado" = Table.ReplaceValue(#"Columnas combinadas","Clientes Externos","Consigna",Replacer.ReplaceText,{"DescripcionCompraTipos"}),
    #"Columna condicional agregada" = Table.AddColumn(#"Valor reemplazado", "Personalizado", each if [tabla] <> "VN" then [FechaVenta] else [FechaDeCorte]),
    #"Columnas con nombre cambiado" = Table.RenameColumns(#"Columna condicional agregada",{{"Personalizado", "Fecha nueva"}}),
    #"Tipo cambiado3" = Table.TransformColumnTypes(#"Columnas con nombre cambiado",{{"Fecha nueva", type date}}),
    #"Columna duplicada3" = Table.DuplicateColumn(#"Tipo cambiado3", "Fecha nueva", "Fecha nueva - Copia"),
    #"Inicio del mes calculado" = Table.TransformColumns(#"Columna duplicada3",{{"Fecha nueva - Copia", Date.StartOfMonth, type date}}),
    #"Columnas con nombre cambiado1" = Table.RenameColumns(#"Inicio del mes calculado",{{"Fecha nueva - Copia", "Inicio De Mes"}}),
    #"Poner En Mayúsculas Cada Palabra1" = Table.TransformColumns(#"Columnas con nombre cambiado1",{{"NombreModelo", Text.Proper, type text}, {"NombreGama", Text.Proper, type text}}),
    #"Filas filtradas1" = Table.SelectRows(#"Poner En Mayúsculas Cada Palabra1", each [Fecha nueva] <> null and [Fecha nueva] <> ""),
    #"Texto en mayúsculas" = Table.TransformColumns(#"Filas filtradas1",{{"NombreVendedor", Text.Upper, type text}}),
    #"Valor reemplazado1" = Table.ReplaceValue(
    Table.ReplaceValue(
        Table.ReplaceValue(
            Table.ReplaceValue(
                Table.ReplaceValue(#"Texto en mayúsculas","Á","A",Replacer.ReplaceText,{"NombreVendedor"}),
            "É","E",Replacer.ReplaceText,{"NombreVendedor"}),
        "Í","I",Replacer.ReplaceText,{"NombreVendedor"}),
    "Ó","O",Replacer.ReplaceText,{"NombreVendedor"}),
"Ú","U",Replacer.ReplaceText,{"NombreVendedor"}),
    #"Valor reemplazado2" = Table.ReplaceValue(#"Valor reemplazado1","  "," ",Replacer.ReplaceText,{"NombreVendedor"}),
    #"Poner En Mayúsculas Cada Palabra2" = Table.TransformColumns(#"Valor reemplazado2",{{"NombreVendedor", Text.Proper, type text}})
in
    #"Poner En Mayúsculas Cada Palabra2"
```

Consulta SQL (texto completo de la consulta nativa):

```sql
WITH Facturados AS (

    SELECT DISTINCT
        a.IdEmpresas,
        a.IdCentros,
        a.NombreCentro,
        a.FechaDeCorte,
a. FechaFacturaPrincipal,
        a.FechaVenta,
        a.DescripcionCompraEstados,
        a.DescripcionCompraTipos,
        a.NifCifPrincipal,
        a.NombreTerceroPrincipal,
        a.NifCifVendedor,
        a.NombreVendedor,
        a.VIN,
        a.Matricula,
        a.NombreMarca,
        a.IdGamas,
        a.NombreGama,
        CASE 
            WHEN a.NombreGama = 'IMPLEMENTO' THEN 'Implementos y Aditamentos'
            WHEN a.NombreGama = 'ADITAMENTOS' THEN 'Implementos y Aditamentos'
            WHEN a.NombreGama = 'COSECHADORA COMBINADA'
                 AND a.NombreModelo IN ('C230 RICE','S430 RICE')
                THEN 'Implementos y Aditamentos'
            ELSE e.NombreEmpresa 
        END AS NombreEmpresa,
        'VO' AS tabla,
        b.FechaEntregaCliente,
        CASE 
            WHEN a.IdEmpresas = 24 THEN 'Bellpi'
            ELSE 'Usados' 
        END AS CaseUnidadNegocio,
        a.TotalVenta,
        a.NombreModelo
    FROM pscservice_db.dbo.spiga_FacturadosNoEntregadosVO a
    LEFT JOIN DBMLC_0190.dbo.Empresas e 
        ON e.CodigoEmpresa = a.IdEmpresas
    LEFT JOIN PSCService_DB.dbo.spiga_VehiculosEntregados b 
        ON a.NombreTerceroPrincipal = b.NombreTercero
       AND a.VIN = b.VIN
       AND b.Tipo = 'Usados'
    WHERE YEAR(a.FechaDeCorte) >= 2021
      AND b.FechaEntregaCliente IS NULL

    UNION ALL

    SELECT DISTINCT
        a.IdEmpresas,
        a.IdCentros,
        a.NombreCentro,
        a.FechaDeCorte,
a. FechaFacturaPrincipal,
        a.FechaVenta,
        a.DescripcionCompraEstados,
        a.DescripcionCompraTipos,
        a.NifCifPrincipal,
        a.NombreTerceroPrincipal,
        a.NifCifVendedor,
        a.NombreVendedor,
        a.VIN,
        a.Matricula,
        a.NombreMarca,
        a.IdGamas,
        a.NombreGama,
        CASE 
            WHEN a.NombreGama = 'IMPLEMENTO' THEN 'Implementos y Aditamentos'
            WHEN a.NombreGama = 'ADITAMENTOS' THEN 'Implementos y Aditamentos'
            WHEN a.NombreGama = 'COSECHADORA COMBINADA'
                 AND a.NombreModelo IN ('C230 RICE','S430 RICE')
                THEN 'Implementos y Aditamentos'
            ELSE e.NombreEmpresa 
        END AS NombreEmpresa,
        'VN' AS tabla,
        b.FechaEntregaCliente,
        CASE 
            WHEN a.NombreMarca = 'BYD' THEN 'BYD'
            WHEN a.NombreMarca = 'Seat' THEN 'Seat'
            WHEN a.NombreMarca = 'Cupra' THEN 'Cupra'
            WHEN a.NombreMarca = 'Ford' THEN 'Ford'
            WHEN a.NombreMarca = 'Forland' THEN 'Forland'
            WHEN a.NombreMarca IN ('Freightliner','FUSO') THEN 'Daimler VC'
            WHEN a.NombreMarca = 'Hamm' THEN 'Wirtgen'
            WHEN a.NombreMarca IN ('Implementos','John Deere Agrícola','John Deere Golf & Turf') THEN 'JD Agricola'
            WHEN a.NombreMarca = 'John Deere Construccion' THEN 'JD Construccion'
            WHEN a.NombreMarca = 'Mazda' THEN 'Mazda'
            WHEN a.NombreMarca IN ('Mercedes Trucks') THEN 'Daimler VC'
            WHEN a.NombreMarca = 'Mercedes Vans'
                 AND LEFT(a.NombreCentro,5) = 'DAI.V'
                THEN 'Daimler PC'
            WHEN a.NombreMarca = 'Mercedes Vans'
                 AND LEFT(a.NombreCentro,5) = 'DAI.C'
                THEN 'Daimler VC'
            WHEN a.NombreMarca = 'Mercedes-Benz' THEN 'Daimler PC'
            WHEN a.NombreMarca IN ('Mitsubishi','MITSUBISHI-FUSO') THEN 'Mitsubishi'
            WHEN a.NombreMarca = 'Renault' THEN 'Renault'
            WHEN a.NombreMarca = 'Volkswagen' THEN 'Volkswagen'
            WHEN a.NombreMarca = 'Volkswagen Comerciales' THEN 'Vw Comerciales'
            WHEN a.NombreMarca = 'WIRTGEN' THEN 'Wirtgen'
            ELSE a.NombreMarca 
        END AS CaseUnidadNegocio,
        a.TotalVenta,
        a.NombreModelo
    FROM pscservice_db.dbo.spiga_FacturadosNoEntregadosVN a
    LEFT JOIN DBMLC_0190.dbo.Empresas e 
        ON e.CodigoEmpresa = a.IdEmpresas
    LEFT JOIN PSCService_DB.dbo.spiga_VehiculosEntregados b 
        ON a.NombreTerceroPrincipal = b.NombreTercero
       AND a.VIN = b.VIN
       AND b.Tipo = 'Nuevos'
    WHERE YEAR(a.FechaDeCorte) >= 2021
      AND b.FechaEntregaCliente IS NULL
),

final AS (

    SELECT DISTINCT
        IdEmpresas,
        NombreEmpresa,
        IdCentros,
        NombreCentro,
        NombreMarca,
        IdGamas,

        CASE 
            WHEN NombreMarca = 'Forland'
                THEN NombreModelo
            ELSE NombreGama
        END AS NombreGama,

        FechaDeCorte,
FechaFacturaPrincipal,
        FechaVenta,
        DescripcionCompraEstados,
        DescripcionCompraTipos,

        NifCifPrincipal,
        NombreTerceroPrincipal,

        NifCifVendedor,
        NombreVendedor,

        VIN,
        Matricula,
        tabla,
        FechaEntregaCliente,

        CASE 
            WHEN NombreCentro LIKE '%Mayorista%'
                 AND NombreMarca = 'Mitsubishi'
                THEN 'Mit Mayorista'

            WHEN NombreCentro LIKE '%Mayorista%'
                 AND NombreMarca = 'BYD'
                THEN 'BYD Mayorista'

            ELSE CaseUnidadNegocio
        END AS CaseUnidadNegocio,

        TotalVenta,
        NombreModelo

    FROM Facturados
),

EntregaAgregada AS (

    SELECT 
        VIN,
        MAX(FechaEntregaCliente) AS maxFechaEntrega
    FROM PSCService_DB.dbo.spiga_VehiculosEntregados
    GROUP BY VIN
)

SELECT 
    f.*,

    CASE 
        WHEN ea.maxFechaEntrega IS NOT NULL
         AND f.FechaVenta IS NOT NULL
         AND ea.maxFechaEntrega > f.FechaVenta
            THEN 'entregado'
        ELSE 'no entregado'
    END AS estadoentrega

FROM final f

LEFT JOIN EntregaAgregada ea 
    ON f.VIN = ea.VIN;
```

| # | Paso | Operación | Columnas afectadas |
|---:|---|---|---|
| 1 | Origen | Origen | — |
| 2 | Columna duplicada | Duplicar columna | — |
| 3 | Columna duplicada1 | Duplicar columna | — |
| 4 | Tipo cambiado | Cambio de tipo | 1 cambio(s) de tipo: FechaDeCorte |
| 5 | Filas filtradas | Filtro de filas | FechaDeCorte |
| 6 | Columnas quitadas | Eliminación de columnas | Elimina: Matricula |
| 7 | Tipo cambiado1 | Cambio de tipo | 1 cambio(s) de tipo: IdGamas |
| 8 | Consulta anexada | Anexado | — |
| 9 | Tipo cambiado2 | Cambio de tipo | 1 cambio(s) de tipo: FechaVenta |
| 10 | Poner En Mayúsculas Cada Palabra | Transformación de columnas | NombreTerceroPrincipal |
| 11 | Columna duplicada2 | Duplicar columna | — |
| 12 | Columnas combinadas | Combinar columnas | FechaDeCorte - Copia |
| 13 | Valor reemplazado | Reemplazo de valores | — |
| 14 | Columna condicional agregada | Columna personalizada | Personalizado, tabla, FechaVenta, FechaDeCorte |
| 15 | Columnas con nombre cambiado | Renombrado | 1 renombre(s) |
| 16 | Tipo cambiado3 | Cambio de tipo | 1 cambio(s) de tipo: Fecha nueva |
| 17 | Columna duplicada3 | Duplicar columna | — |
| 18 | Inicio del mes calculado | Transformación de columnas | Fecha nueva - Copia |
| 19 | Columnas con nombre cambiado1 | Renombrado | 1 renombre(s) |
| 20 | Poner En Mayúsculas Cada Palabra1 | Transformación de columnas | NombreModelo, NombreGama |
| 21 | Filas filtradas1 | Filtro de filas | Fecha nueva |
| 22 | Texto en mayúsculas | Transformación de columnas | NombreVendedor |
| 23 | Valor reemplazado1 | Reemplazo de valores | — |
| 24 | Valor reemplazado2 | Reemplazo de valores | — |
| 25 | Poner En Mayúsculas Cada Palabra2 | Transformación de columnas | NombreVendedor |

## 4.6 FECHA ACTUALIZACIÓN (partición `FECHA ACTUALIZACIÓN`, 5 pasos)

Evidencia: `GC - Usados.SemanticModel/definition/tables/FECHA ACTUALIZACIÓN.tmdl`.

```m
let
    Origen = "",
    Personalizado1 = DateTimeZone.SwitchZone(DateTimeZone.LocalNow(),-5,0),
    #"Convertida en tabla" = #table(1, {{Personalizado1}}),
    #"Tipo cambiado" = Table.TransformColumnTypes(#"Convertida en tabla",{{"Column1", type datetimezone}}),
    #"Columnas con nombre cambiado" = Table.RenameColumns(#"Tipo cambiado",{{"Column1", "Fecha"}})
in
    #"Columnas con nombre cambiado"
```

| # | Paso | Operación | Columnas afectadas |
|---:|---|---|---|
| 1 | Origen | Origen (expresión) | — |
| 2 | Personalizado1 | DateTimeZone.SwitchZone | — |
| 3 | Convertida en tabla | Tabla literal | — |
| 4 | Tipo cambiado | Cambio de tipo | 1 cambio(s) de tipo: Column1 |
| 5 | Columnas con nombre cambiado | Renombrado | 1 renombre(s) |

## 4.7 Inventario VO (partición `Inventario VO`, 12 pasos)

Evidencia: `GC - Usados.SemanticModel/definition/tables/Inventario VO.tmdl`.

```m
let
    Origen = PowerPlatform.Dataflows(null),
    Workspaces = Origen{[Id="Workspaces"]}[Data],
    #"b2ee365d-2f16-431d-a22b-a3d39f915104" = Workspaces{[workspaceId="b2ee365d-2f16-431d-a22b-a3d39f915104"]}[Data],
    #"b8a56a41-261b-47ff-8085-1fc406ba92de" = #"b2ee365d-2f16-431d-a22b-a3d39f915104"{[dataflowId="b8a56a41-261b-47ff-8085-1fc406ba92de"]}     [Data],
    Inventario_VO_ = #"b8a56a41-261b-47ff-8085-1fc406ba92de"{[entity="Inventario_VO",version=""]}[Data],
    #"Tipo cambiado" = Table.TransformColumnTypes(Inventario_VO_,{{"Ano_Periodo", type text}, {"Mes_Periodo", type text}}),
    #"Personalizada agregada" = Table.AddColumn(#"Tipo cambiado", "Fecha", each "1"&"/"&[Mes_Periodo]&"/"&[Ano_Periodo]),
    #"Tipo cambiado1" = Table.TransformColumnTypes(#"Personalizada agregada",{{"Fecha", type date}}),
    #"Filas filtradas" = Table.SelectRows(#"Tipo cambiado1", each [Fecha] >= #date(2025, 1, 1)),
    #"Columnas quitadas" = Table.RemoveColumns(#"Filas filtradas",{"IdSecciones", "UltimaUbicacionVN", "UbicacionVNFechaInventario", "ECS", "Llave"}),
    #"Filas filtradas1" = Table.SelectRows(#"Columnas quitadas", each ([IdEmpresas] = 1) and ([CaseUnidadNegocio] = "Usados")),
    #"Filas filtradas2" = Table.SelectRows(#"Filas filtradas1", each Text.StartsWith([NombreCentro], "VO-"))
in
    #"Filas filtradas2"
```

| # | Paso | Operación | Columnas afectadas |
|---:|---|---|---|
| 1 | Origen | Origen (PowerPlatform.Dataflows) | — |
| 2 | Workspaces | Navegación | — |
| 3 | b2ee365d-2f16-431d-a22b-a3d39f915104 | Navegación | — |
| 4 | b8a56a41-261b-47ff-8085-1fc406ba92de | Expresión | Data |
| 5 | Inventario_VO_ | Expresión | Data |
| 6 | Tipo cambiado | Cambio de tipo | 2 cambio(s) de tipo: Ano_Periodo, Mes_Periodo |
| 7 | Personalizada agregada | Columna personalizada | Fecha, Mes_Periodo, Ano_Periodo |
| 8 | Tipo cambiado1 | Cambio de tipo | 1 cambio(s) de tipo: Fecha |
| 9 | Filas filtradas | Filtro de filas | Fecha |
| 10 | Columnas quitadas | Eliminación de columnas | Elimina: IdSecciones, UltimaUbicacionVN, UbicacionVNFechaInventario, ECS, Llave |
| 11 | Filas filtradas1 | Filtro de filas | IdEmpresas, CaseUnidadNegocio |
| 12 | Filas filtradas2 | Filtro de filas | NombreCentro |

## 4.8 Inventarios_VN (partición `Inventarios_VN`, 10 pasos)

Evidencia: `GC - Usados.SemanticModel/definition/tables/Inventarios_VN.tmdl`.

```m
let
    Origen = PowerPlatform.Dataflows(null),
    Workspaces = Origen{[Id="Workspaces"]}[Data],
    #"b2ee365d-2f16-431d-a22b-a3d39f915104" = Workspaces{[workspaceId="b2ee365d-2f16-431d-a22b-a3d39f915104"]}[Data],
    #"b8a56a41-261b-47ff-8085-1fc406ba92de" = #"b2ee365d-2f16-431d-a22b-a3d39f915104"{[dataflowId="b8a56a41-261b-47ff-8085-1fc406ba92de"]}[Data],
    Inventarios_VN_ = #"b8a56a41-261b-47ff-8085-1fc406ba92de"{[entity="Inventarios_VN",version=""]}[Data],
    #"Tipo cambiado" = Table.TransformColumnTypes(Inventarios_VN_,{{"Ano_Periodo", type text}, {"Mes_Periodo", type text}}),
    #"Personalizada agregada" = Table.AddColumn(#"Tipo cambiado", "Fecha", each "1"&"/"&[Mes_Periodo]&"/"&[Ano_Periodo]),
    #"Tipo cambiado1" = Table.TransformColumnTypes(#"Personalizada agregada",{{"Fecha", type date}}),
    #"Filas filtradas" = Table.SelectRows(#"Tipo cambiado1", each [Fecha] >= #date(2025, 1, 1)),
    #"Columnas quitadas" = Table.RemoveColumns(#"Filas filtradas",{"IdSecciones", "UltimaUbicacionVN", "UbicacionVNFechaInventario", "v2", "ECS", "Llave"})
in
    #"Columnas quitadas"
```

| # | Paso | Operación | Columnas afectadas |
|---:|---|---|---|
| 1 | Origen | Origen (PowerPlatform.Dataflows) | — |
| 2 | Workspaces | Navegación | — |
| 3 | b2ee365d-2f16-431d-a22b-a3d39f915104 | Navegación | — |
| 4 | b8a56a41-261b-47ff-8085-1fc406ba92de | Expresión | Data |
| 5 | Inventarios_VN_ | Expresión | Data |
| 6 | Tipo cambiado | Cambio de tipo | 2 cambio(s) de tipo: Ano_Periodo, Mes_Periodo |
| 7 | Personalizada agregada | Columna personalizada | Fecha, Mes_Periodo, Ano_Periodo |
| 8 | Tipo cambiado1 | Cambio de tipo | 1 cambio(s) de tipo: Fecha |
| 9 | Filas filtradas | Filtro de filas | Fecha |
| 10 | Columnas quitadas | Eliminación de columnas | Elimina: IdSecciones, UltimaUbicacionVN, UbicacionVNFechaInventario, v2, ECS, Llave |

## 4.9 license_plates_view (partición `license_plates_view`, 5 pasos)

Evidencia: `GC - Usados.SemanticModel/definition/tables/license_plates_view.tmdl`.

```m
let
    Origen = AmazonAthena.Databases("Athena_ODBC2", null, []),
    AwsDataCatalog_Database = Origen{[Name="AwsDataCatalog",Kind="Database"]}[Data],
    alaris_db_Schema = AwsDataCatalog_Database{[Name="alaris_db",Kind="Schema"]}[Data],
    purchase_transfer_view_Table = alaris_db_Schema{[Name="purchase_transfer_view",Kind="Table"]}[Data],
    #"Otras columnas quitadas" = Table.SelectColumns(purchase_transfer_view_Table,{"placa", "tipo_de_compra"})
in
    #"Otras columnas quitadas"
```

| # | Paso | Operación | Columnas afectadas |
|---:|---|---|---|
| 1 | Origen | Origen | — |
| 2 | AwsDataCatalog_Database | Navegación | — |
| 3 | alaris_db_Schema | Navegación | — |
| 4 | purchase_transfer_view_Table | Navegación | — |
| 5 | Otras columnas quitadas | Selección de columnas | placa, tipo_de_compra |

## 4.10 runt_final (partición `runt_final`, 60 pasos)

Evidencia: `GC - Usados.SemanticModel/definition/tables/runt_final.tmdl`.

```m
/*let
    Origen = AmazonRedshift.Database("nebula-ds-redshift-cluster01.ci4nlgkja79o.us-west-2.redshift.amazonaws.com","runt"),
    public = Origen{[Name="public"]}[Data],
    runt_final1 = public{[Name="runt_final"]}[Data],*/
let
    Origen = AmazonAthena.Databases("Athena_ODBC2", null, []),
    AwsDataCatalog_Database = Origen{[Name="AwsDataCatalog",Kind="Database"]}[Data],
    runt_Schema = AwsDataCatalog_Database{[Name="runt",Kind="Schema"]}[Data],
    runt_final_Table = runt_Schema{[Name="runt_final",Kind="Table"]}[Data],
    #"Filas filtradas" = Table.SelectRows(runt_final_Table, each [anio_mi] >= 2025),

    #"Valor reemplazado" = Table.ReplaceValue(#"Filas filtradas",null,"Sin Identificar",Replacer.ReplaceValue,{"puertas"}),
    #"Valor reemplazado1" = Table.ReplaceValue(#"Valor reemplazado",null,"Sin Identificar",Replacer.ReplaceValue,{"pasajeros_sentados"}),
    #"Valor reemplazado2" = Table.ReplaceValue(#"Valor reemplazado1",null,"Sin Identificar",Replacer.ReplaceValue,{"capacidad_carga"}),
    #"Valor reemplazado3" = Table.ReplaceValue(#"Valor reemplazado2",null,"Sin Identificar",Replacer.ReplaceValue,{"peso"}),
    #"Valor reemplazado4" = Table.ReplaceValue(#"Valor reemplazado3",".0","",Replacer.ReplaceText,{"airbags"}),
    #"Valor reemplazado5" = Table.ReplaceValue(#"Valor reemplazado4",null,"Sin Identificar",Replacer.ReplaceValue,{"transmision"}),
    #"Valor reemplazado6" = Table.ReplaceValue(#"Valor reemplazado5",null,"Sin Identificar",Replacer.ReplaceValue,{"nivel_emisiones"}),
    #"Valor reemplazado7" = Table.ReplaceValue(#"Valor reemplazado6",null,"Sin Identificar",Replacer.ReplaceValue,{"tipo_aspiracion"}),
    #"Valor reemplazado8" = Table.ReplaceValue(#"Valor reemplazado7",".0","",Replacer.ReplaceText,{"apoyacabezas"}),
    #"Valor reemplazado9" = Table.ReplaceValue(#"Valor reemplazado8",null,"Sin Identificar",Replacer.ReplaceValue,{"apoyacabezas"}),
    #"Valor reemplazado10" = Table.ReplaceValue(#"Valor reemplazado9",null,"Sin Identificar",Replacer.ReplaceValue,{"tipo_freno"}),
    #"Valor reemplazado11" = Table.ReplaceValue(#"Valor reemplazado10",null,"Sin Identificar",Replacer.ReplaceValue,{"tipo_traccion"}),
    #"Valor reemplazado12" = Table.ReplaceValue(#"Valor reemplazado11",".0","",Replacer.ReplaceText,{"identificador_combustible"}),
    #"Tipo cambiado" = Table.TransformColumnTypes(#"Valor reemplazado12",{{"cantidad", Int64.Type}}),
    #"Columnas quitadas" = Table.RemoveColumns(#"Tipo cambiado",{"origen"}),
    #"Columnas con nombre cambiado" = Table.RenameColumns(#"Columnas quitadas",{{"consecutivo", "CONSECUTIVO"}, {"anio_mi", "AÑO MI"}, {"mes_mi", "MES MI"}, {"clase", "CLASE"}, {"carroceria", "CARROCERIA"}, {"marca", "MARCA"}, {"marca_otras", "MARCA OTRAS"}, {"linea", "LINEA"}, {"linea_consolidada", "LINEA CONSOLIDAD"}, {"modelo", "MODELO"}, {"servicio", "SERVICIO"}, {"nacional_importado", "NACIONAL/IMPORTADO"}, {"color", "COLOR"}, {"segmento", "SEGMENTO"}, {"sub_segmentos", "SUB-SEGMENTOS"}, {"cilindraje", "CILINDRAJE"}, {"cantidad_ejes", "CANTIDAD EJES"}, {"puertas", "PUERTAS"}, {"pasajeros_sentados", "PASAJEROS SENTADOS"}, {"capacidad_carga", "CAPACIDAD CARGA"}, {"peso", "PESO"}, {"departamento", "DEPARTAMENTO"}, {"region", "REGION"}, {"municipio_ciudad", "MINICIPIO/CIUDAD"}, {"combustible", "COMBUSTIBLE"}, {"combust_nev", "COMBUST NEV"}, {"tipo_matricula", "TIPO MATRICULA"}, {"prenda_si_no", "PRENDA(SI/NO)"}, {"nombre_entidad_prenda", "NOMBRE ENTIDAD PRENDA"}, {"ciudad_residencia_propietario", "CIUDAD RESIDENCIA PROPIETARIO"}, {"modalidad_transporte", "MODALIDAD TRANSPORTE"}, {"a_c", "A/C"}, {"airbags", "AIRBAGS"}, {"transmision", "TRANSMISION"}, {"nivel_emisiones", "NIVEL EMISIONES"}, {"tipo_aspiracion", "TIPO ASPIRACION"}, {"apoyacabezas", "APOYACABEZAS"}, {"tipo_freno", "TIPO FRENO"}, {"tipo_traccion", "TIPO TRACCION"}, {"leasing", "LEASING"}, {"nombre_entidad_leasing", "NOMBRE ENTIDAD LEASING"}, {"nit_leasing", "NIT LEASING"}, {"acreedor", "ACREEDOR"}, {"nombre_aseguradora", "NOMBRE ASEGURADORA"}, {"claraboya_sunroof", "CLARABOYA SUNROOF"}, {"identificador_combustible", "IDENTIFICADOR COMBUSTIBLE"}, {"fecha", "#Fecha"}, {"iso_ue", "Origen"}, {"byd_rel", "BYD_Rel"}, {"cantidad", "Cantidad"}, {"concatenado", "CONCATENADO"}, {"concatenado2", "CONCATENADO2"}, {"representante_importador_vc", "Representante / Importador VC"}, {"representante_importador_nev", "Representante / Importador NEV"}, {"seg_tamanio", "SEGMENTO TAMAÑO"}, {"llavepais", "LLAVEPAIS"}, {"crucetamanio", "CruceTamaño"}}),
    #"Poner En Mayúsculas Cada Palabra" = Table.TransformColumns(#"Columnas con nombre cambiado",{{"CLASE", Text.Proper, type text}, {"CARROCERIA", Text.Proper, type text}, {"MARCA", Text.Proper, type text}, {"MARCA OTRAS", Text.Proper, type text}, {"LINEA", Text.Proper, type text}, {"LINEA CONSOLIDAD", Text.Proper, type text}, {"SERVICIO", Text.Proper, type text}, {"NACIONAL/IMPORTADO", Text.Proper, type text}, {"COLOR", Text.Proper, type text}, {"SEGMENTO", Text.Proper, type text}, {"SUB-SEGMENTOS", Text.Proper, type text}, {"DEPARTAMENTO", Text.Proper, type text}, {"REGION", Text.Proper, type text}, {"MINICIPIO/CIUDAD", Text.Proper, type text}, {"COMBUSTIBLE", Text.Proper, type text}, {"COMBUST NEV", Text.Proper, type text}, {"TIPO MATRICULA", Text.Proper, type text}, {"NOMBRE ENTIDAD PRENDA", Text.Proper, type text}, {"CIUDAD RESIDENCIA PROPIETARIO", Text.Proper, type text}, {"MODALIDAD TRANSPORTE", Text.Proper, type text}, {"TRANSMISION", Text.Proper, type text}, {"NIVEL EMISIONES", Text.Proper, type text}, {"TIPO ASPIRACION", Text.Proper, type text}, {"TIPO FRENO", Text.Proper, type text}, {"NOMBRE ENTIDAD LEASING", Text.Proper, type text}, {"NOMBRE ASEGURADORA", Text.Proper, type text}}),
    #"Columnas quitadas1" = Table.RemoveColumns(#"Poner En Mayúsculas Cada Palabra",{"segmento_x", "segmento_e", "body_style"}),
    #"Valor reemplazado13" = Table.ReplaceValue(#"Columnas quitadas1",null,"Sin Identificar",Replacer.ReplaceValue,{"CLASE"}),
    #"Valor reemplazado14" = Table.ReplaceValue(#"Valor reemplazado13",null,"Sin Identificar",Replacer.ReplaceValue,{"CARROCERIA"}),
    #"Valor reemplazado15" = Table.ReplaceValue(#"Valor reemplazado14",null,"Sin Identificar",Replacer.ReplaceValue,{"MARCA"}),
    #"Valor reemplazado16" = Table.ReplaceValue(#"Valor reemplazado15",null,"Sin Identificar",Replacer.ReplaceValue,{"MARCA OTRAS"}),
    #"Valor reemplazado17" = Table.ReplaceValue(#"Valor reemplazado16",null,"Sin Identificar",Replacer.ReplaceValue,{"LINEA"}),
    #"Valor reemplazado18" = Table.ReplaceValue(#"Valor reemplazado17",null,"Sin Identificar",Replacer.ReplaceValue,{"LINEA CONSOLIDAD"}),
    #"Valor reemplazado19" = Table.ReplaceValue(#"Valor reemplazado18",null,"Sin Identificar",Replacer.ReplaceValue,{"SERVICIO"}),
    #"Valor reemplazado20" = Table.ReplaceValue(#"Valor reemplazado19",null,"Sin Identificar",Replacer.ReplaceValue,{"NACIONAL/IMPORTADO"}),
    #"Valor reemplazado21" = Table.ReplaceValue(#"Valor reemplazado20",null,"Sin Identificar",Replacer.ReplaceValue,{"COLOR"}),
    #"Valor reemplazado22" = Table.ReplaceValue(#"Valor reemplazado21",null,"Sin Identificar",Replacer.ReplaceValue,{"SEGMENTO"}),
    #"Valor reemplazado23" = Table.ReplaceValue(#"Valor reemplazado22",null,"Sin Identificar",Replacer.ReplaceValue,{"SUB-SEGMENTOS"}),
    #"Valor reemplazado24" = Table.ReplaceValue(#"Valor reemplazado23",null,"Sin Identificar",Replacer.ReplaceValue,{"CILINDRAJE"}),
    #"Valor reemplazado25" = Table.ReplaceValue(#"Valor reemplazado24",null,"Sin Identificar",Replacer.ReplaceValue,{"CANTIDAD EJES"}),
    #"Valor reemplazado26" = Table.ReplaceValue(#"Valor reemplazado25",null,"Sin Identificar",Replacer.ReplaceValue,{"PUERTAS"}),
    #"Valor reemplazado27" = Table.ReplaceValue(#"Valor reemplazado26",null,"Sin Identificar",Replacer.ReplaceValue,{"PASAJEROS SENTADOS"}),
    #"Valor reemplazado28" = Table.ReplaceValue(#"Valor reemplazado27",null,"Sin Identificar",Replacer.ReplaceValue,{"CAPACIDAD CARGA"}),
    #"Valor reemplazado29" = Table.ReplaceValue(#"Valor reemplazado28",null,"Sin Identificar",Replacer.ReplaceValue,{"PESO"}),
    #"Valor reemplazado30" = Table.ReplaceValue(#"Valor reemplazado29",null,"Sin Identificar",Replacer.ReplaceValue,{"DEPARTAMENTO"}),
    #"Valor reemplazado31" = Table.ReplaceValue(#"Valor reemplazado30",null,"Sin Identificar",Replacer.ReplaceValue,{"REGION"}),
    #"Valor reemplazado32" = Table.ReplaceValue(#"Valor reemplazado31",null,"Sin Identificar",Replacer.ReplaceValue,{"MINICIPIO/CIUDAD"}),
    #"Valor reemplazado33" = Table.ReplaceValue(#"Valor reemplazado32",null,"Sin Identificar",Replacer.ReplaceValue,{"COMBUSTIBLE"}),
    #"Valor reemplazado34" = Table.ReplaceValue(#"Valor reemplazado33",null,"Sin Identificar",Replacer.ReplaceValue,{"COMBUST NEV"}),
    #"Valor reemplazado35" = Table.ReplaceValue(#"Valor reemplazado34",null,"Sin Identificar",Replacer.ReplaceValue,{"TIPO MATRICULA"}),
    #"Valor reemplazado36" = Table.ReplaceValue(#"Valor reemplazado35",null,"Sin Identificar",Replacer.ReplaceValue,{"PRENDA(SI/NO)"}),
    #"Valor reemplazado37" = Table.ReplaceValue(#"Valor reemplazado36",null,"Sin Identificar",Replacer.ReplaceValue,{"TRANSMISION"}),
    #"Valor reemplazado38" = Table.ReplaceValue(#"Valor reemplazado37",null,"Sin Identificar",Replacer.ReplaceValue,{"NIVEL EMISIONES"}),
    #"Valor reemplazado39" = Table.ReplaceValue(#"Valor reemplazado38",null,"Sin Identificar",Replacer.ReplaceValue,{"TIPO ASPIRACION"}),
    #"Valor reemplazado40" = Table.ReplaceValue(#"Valor reemplazado39",null,"Sin Identificar",Replacer.ReplaceValue,{"APOYACABEZAS"}),
    #"Valor reemplazado41" = Table.ReplaceValue(#"Valor reemplazado40",null,"Sin Identificar",Replacer.ReplaceValue,{"TIPO FRENO"}),
    #"Valor reemplazado42" = Table.ReplaceValue(#"Valor reemplazado41",null,"Sin Identificar",Replacer.ReplaceValue,{"TIPO TRACCION"}),
    #"Valor reemplazado43" = Table.ReplaceValue(#"Valor reemplazado42",null,"Sin Identificar",Replacer.ReplaceValue,{"LEASING"}),
    #"Valor reemplazado44" = Table.ReplaceValue(#"Valor reemplazado43",null,"Sin Identificar",Replacer.ReplaceValue,{"Origen"}),
    #"Valor reemplazado45" = Table.ReplaceValue(#"Valor reemplazado44",null,"Sin Identificar",Replacer.ReplaceValue,{"Representante / Importador VC"}),
    #"Valor reemplazado46" = Table.ReplaceValue(#"Valor reemplazado45",null,"Sin Identificar",Replacer.ReplaceValue,{"Representante / Importador NEV"}),
    #"Valor reemplazado47" = Table.ReplaceValue(#"Valor reemplazado46",null,"Sin Identificar",Replacer.ReplaceValue,{"SEGMENTO TAMAÑO"}),
    #"Columna duplicada" = Table.DuplicateColumn(#"Valor reemplazado47", "sub_segmento_vhc", "sub_segmento_vhc_2"),
    #"Poner En Mayúsculas Cada Palabra1" = Table.TransformColumns(#"Columna duplicada",{{"sub_segmento_vhc", Text.Proper, type text}, {"segmento_vhc", Text.Proper, type text}, {"sub_sub_segmento_vhc", Text.Proper, type text}, {"filtro_carroceria", Text.Proper, type text}, {"sub_segmento_vhc_2", Text.Proper, type text}})
in
    #"Poner En Mayúsculas Cada Palabra1"
```

| # | Paso | Operación | Columnas afectadas |
|---:|---|---|---|
| 1 | Origen | Origen | — |
| 2 | AwsDataCatalog_Database | Navegación | — |
| 3 | runt_Schema | Navegación | — |
| 4 | runt_final_Table | Navegación | — |
| 5 | Filas filtradas | Filtro de filas | anio_mi |
| 6 | Valor reemplazado | Reemplazo de valores | — |
| 7 | Valor reemplazado1 | Reemplazo de valores | — |
| 8 | Valor reemplazado2 | Reemplazo de valores | — |
| 9 | Valor reemplazado3 | Reemplazo de valores | — |
| 10 | Valor reemplazado4 | Reemplazo de valores | — |
| 11 | Valor reemplazado5 | Reemplazo de valores | — |
| 12 | Valor reemplazado6 | Reemplazo de valores | — |
| 13 | Valor reemplazado7 | Reemplazo de valores | — |
| 14 | Valor reemplazado8 | Reemplazo de valores | — |
| 15 | Valor reemplazado9 | Reemplazo de valores | — |
| 16 | Valor reemplazado10 | Reemplazo de valores | — |
| 17 | Valor reemplazado11 | Reemplazo de valores | — |
| 18 | Valor reemplazado12 | Reemplazo de valores | — |
| 19 | Tipo cambiado | Cambio de tipo | 1 cambio(s) de tipo: cantidad |
| 20 | Columnas quitadas | Eliminación de columnas | Elimina: origen |
| 21 | Columnas con nombre cambiado | Renombrado | 57 renombre(s) |
| 22 | Poner En Mayúsculas Cada Palabra | Transformación de columnas | CLASE, CARROCERIA, MARCA, MARCA OTRAS, LINEA, LINEA CONSOLIDAD, SERVICIO, NACIONAL/IMPORTADO, COLOR, SEGMENTO, SUB-SEGMENTOS, DEPARTAMENTO, REGION, MINICIPIO/CIUDAD, COMBUSTIBLE, COMBUST NEV, TIPO MATRICULA, NOMBRE ENTIDAD PRENDA, CIUDAD RESIDENCIA PROPIETARIO, MODALIDAD TRANSPORTE, TRANSMISION, NIVEL EMISIONES, TIPO ASPIRACION, TIPO FRENO, NOMBRE ENTIDAD LEASING, NOMBRE ASEGURADORA |
| 23 | Columnas quitadas1 | Eliminación de columnas | Elimina: segmento_x, segmento_e, body_style |
| 24 | Valor reemplazado13 | Reemplazo de valores | — |
| 25 | Valor reemplazado14 | Reemplazo de valores | — |
| 26 | Valor reemplazado15 | Reemplazo de valores | — |
| 27 | Valor reemplazado16 | Reemplazo de valores | — |
| 28 | Valor reemplazado17 | Reemplazo de valores | — |
| 29 | Valor reemplazado18 | Reemplazo de valores | — |
| 30 | Valor reemplazado19 | Reemplazo de valores | — |
| 31 | Valor reemplazado20 | Reemplazo de valores | — |
| 32 | Valor reemplazado21 | Reemplazo de valores | — |
| 33 | Valor reemplazado22 | Reemplazo de valores | — |
| 34 | Valor reemplazado23 | Reemplazo de valores | — |
| 35 | Valor reemplazado24 | Reemplazo de valores | — |
| 36 | Valor reemplazado25 | Reemplazo de valores | — |
| 37 | Valor reemplazado26 | Reemplazo de valores | — |
| 38 | Valor reemplazado27 | Reemplazo de valores | — |
| 39 | Valor reemplazado28 | Reemplazo de valores | — |
| 40 | Valor reemplazado29 | Reemplazo de valores | — |
| 41 | Valor reemplazado30 | Reemplazo de valores | — |
| 42 | Valor reemplazado31 | Reemplazo de valores | — |
| 43 | Valor reemplazado32 | Reemplazo de valores | — |
| 44 | Valor reemplazado33 | Reemplazo de valores | — |
| 45 | Valor reemplazado34 | Reemplazo de valores | — |
| 46 | Valor reemplazado35 | Reemplazo de valores | — |
| 47 | Valor reemplazado36 | Reemplazo de valores | — |
| 48 | Valor reemplazado37 | Reemplazo de valores | — |
| 49 | Valor reemplazado38 | Reemplazo de valores | — |
| 50 | Valor reemplazado39 | Reemplazo de valores | — |
| 51 | Valor reemplazado40 | Reemplazo de valores | — |
| 52 | Valor reemplazado41 | Reemplazo de valores | — |
| 53 | Valor reemplazado42 | Reemplazo de valores | — |
| 54 | Valor reemplazado43 | Reemplazo de valores | — |
| 55 | Valor reemplazado44 | Reemplazo de valores | — |
| 56 | Valor reemplazado45 | Reemplazo de valores | — |
| 57 | Valor reemplazado46 | Reemplazo de valores | — |
| 58 | Valor reemplazado47 | Reemplazo de valores | — |
| 59 | Columna duplicada | Duplicar columna | — |
| 60 | Poner En Mayúsculas Cada Palabra1 | Transformación de columnas | sub_segmento_vhc, segmento_vhc, sub_sub_segmento_vhc, filtro_carroceria, sub_segmento_vhc_2 |

## 4.11 spiga_Compras_SEL_StockVO (partición `spiga_Compras_SEL_StockVO`, 13 pasos)

Evidencia: `GC - Usados.SemanticModel/definition/tables/spiga_Compras_SEL_StockVO.tmdl`.

```m
let
    Origen = PowerPlatform.Dataflows(null),
    Workspaces = Origen{[Id="Workspaces"]}[Data],
    #"b2ee365d-2f16-431d-a22b-a3d39f915104" = Workspaces{[workspaceId="b2ee365d-2f16-431d-a22b-a3d39f915104"]}[Data],
    #"b8a56a41-261b-47ff-8085-1fc406ba92de" = #"b2ee365d-2f16-431d-a22b-a3d39f915104"{[dataflowId="b8a56a41-261b-47ff-8085-1fc406ba92de"]}[Data],
    Stock_VO_ = #"b8a56a41-261b-47ff-8085-1fc406ba92de"{[entity="Stock_VO",version=""]}[Data],
    #"Tipo cambiado" = Table.TransformColumnTypes(Stock_VO_,{{"FechaDeCorte", type date}}),
    #"Año insertado" = Table.AddColumn(#"Tipo cambiado", "Año", each Date.Year([FechaDeCorte]), Int64.Type),
    #"Mes insertado" = Table.AddColumn(#"Año insertado", "Mes", each Date.Month([FechaDeCorte]), Int64.Type),
    #"Tipo cambiado1" = Table.TransformColumnTypes(#"Mes insertado",{{"FechaAlta", type date}, {"IdSecciones", Int64.Type}, {"FechaDeCorte", type date}, {"FechaRecepcion", type date}}),
    #"Columna duplicada" = Table.DuplicateColumn(#"Tipo cambiado1", "FechaDeCorte", "FechaDeCorte - Copia"),
    #"Columnas con nombre cambiado" = Table.RenameColumns(#"Columna duplicada",{{"FechaDeCorte - Copia", "Inicio de mes"}}),
    #"Inicio del mes calculado" = Table.TransformColumns(#"Columnas con nombre cambiado",{{"Inicio de mes", Date.StartOfMonth, type date}}),
    #"Filas filtradas" = Table.SelectRows(#"Inicio del mes calculado", each [Inicio de mes] >= #date(2025, 1, 1))
in
    #"Filas filtradas"
```

| # | Paso | Operación | Columnas afectadas |
|---:|---|---|---|
| 1 | Origen | Origen (PowerPlatform.Dataflows) | — |
| 2 | Workspaces | Navegación | — |
| 3 | b2ee365d-2f16-431d-a22b-a3d39f915104 | Navegación | — |
| 4 | b8a56a41-261b-47ff-8085-1fc406ba92de | Expresión | Data |
| 5 | Stock_VO_ | Expresión | Data |
| 6 | Tipo cambiado | Cambio de tipo | 1 cambio(s) de tipo: FechaDeCorte |
| 7 | Año insertado | Columna personalizada | Año, FechaDeCorte |
| 8 | Mes insertado | Columna personalizada | Mes, FechaDeCorte |
| 9 | Tipo cambiado1 | Cambio de tipo | 4 cambios de tipo |
| 10 | Columna duplicada | Duplicar columna | — |
| 11 | Columnas con nombre cambiado | Renombrado | 1 renombre(s) |
| 12 | Inicio del mes calculado | Transformación de columnas | Inicio de mes |
| 13 | Filas filtradas | Filtro de filas | Inicio de mes |

## 4.12 Stock_VO (partición `Stock_VO`, 23 pasos)

Evidencia: `GC - Usados.SemanticModel/definition/tables/Stock_VO.tmdl`.

```m
let
    Origen = PowerPlatform.Dataflows(null),
    Workspaces = Origen{[Id="Workspaces"]}[Data],
    #"b2ee365d-2f16-431d-a22b-a3d39f915104" = Workspaces{[workspaceId="b2ee365d-2f16-431d-a22b-a3d39f915104"]}[Data],
    #"b8a56a41-261b-47ff-8085-1fc406ba92de" = #"b2ee365d-2f16-431d-a22b-a3d39f915104"{[dataflowId="b8a56a41-261b-47ff-8085-1fc406ba92de"]}[Data],
    Stock_VO_ = #"b8a56a41-261b-47ff-8085-1fc406ba92de"{[entity="Stock_VO",version=""]}[Data],
    #"Columnas reordenadas" = Table.ReorderColumns(Stock_VO_,{"FechaDeCorte", "IdCentros", "IdEmpresas", "IdSecciones", "NombreCentro", "FechaAlta", "FechaRecepcion", "ImporteCompra", "vin", "Matricula", "NombreMarca", "NombreGama", "NombreModelo", "DescripcionEstadoCompra", "NombreEmpresa", "DiasStock", "DescripcionCompraTipos", "ImporteBI", "CaseUnidadNegocio"}),
    #"Columna duplicada" = Table.DuplicateColumn(#"Columnas reordenadas", "FechaDeCorte", "FechaDeCorte - Copia"),
    #"Columna duplicada1" = Table.DuplicateColumn(#"Columna duplicada", "FechaDeCorte - Copia", "FechaDeCorte - Copia - Copia"),
    #"Columnas con nombre cambiado" = Table.RenameColumns(#"Columna duplicada1",{{"FechaDeCorte - Copia", "Ano_Periodo"}, {"FechaDeCorte - Copia - Copia", "Mes_Periodo"}, {"vin", "VIN"}}),
    #"Columnas quitadas" = Table.RemoveColumns(#"Columnas con nombre cambiado",{"FechaAlta", "FechaRecepcion", "Matricula", "DiasStock", "DescripcionCompraTipos"}),
    #"Columnas reordenadas1" = Table.ReorderColumns(#"Columnas quitadas",{"Ano_Periodo", "Mes_Periodo", "FechaDeCorte", "IdCentros", "IdEmpresas", "IdSecciones", "NombreCentro", "ImporteCompra", "VIN", "NombreMarca", "NombreGama", "NombreModelo", "NombreEmpresa", "ImporteBI", "CaseUnidadNegocio"}),
    #"Año extraído" = Table.TransformColumns(#"Columnas reordenadas1",{{"Ano_Periodo", Date.Year, Int64.Type}}),
    #"Mes extraído" = Table.TransformColumns(#"Año extraído",{{"Mes_Periodo", Date.Month, Int64.Type}}),
    #"Columnas reordenadas2" = Table.ReorderColumns(#"Mes extraído",{"Ano_Periodo", "Mes_Periodo", "FechaDeCorte", "VIN", "NombreEmpresa", "IdEmpresas", "IdCentros", "IdSecciones", "NombreCentro", "NombreModelo", "ImporteCompra", "NombreMarca", "NombreGama", "ImporteBI", "CaseUnidadNegocio"}),
    #"Columnas con nombre cambiado1" = Table.RenameColumns(#"Columnas reordenadas2",{{"ImporteBI", "TotalVenta"}}),
    #"Columnas quitadas2" = Table.RemoveColumns(#"Columnas con nombre cambiado1",{"ImporteCompra"}),
    #"Columnas quitadas1" = Table.RemoveColumns(#"Columnas quitadas2",{"NombreMarca"}),
    #"Columnas con nombre cambiado2" = Table.RenameColumns(#"Columnas quitadas1",{{"CaseUnidadNegocio", "NombreMarca"}}),
    #"Columnas reordenadas3" = Table.ReorderColumns(#"Columnas con nombre cambiado2",{"Ano_Periodo", "Mes_Periodo", "FechaDeCorte", "VIN", "NombreEmpresa", "IdEmpresas", "IdCentros", "IdSecciones", "NombreCentro", "NombreModelo", "TotalVenta", "NombreMarca", "NombreGama"}),
    #"Personalizada agregada" = Table.AddColumn(#"Columnas reordenadas3", "Facturado", each "Stock_vo"),
    #"Valor reemplazado" = Table.ReplaceValue(#"Personalizada agregada","Stock_vo","Custodio",Replacer.ReplaceText,{"Facturado"}),
    #"Filas filtradas" = Table.SelectRows(#"Valor reemplazado", each [DescripcionEstadoCompra] <> "Reservado"),
    #"Filas filtradas1" = Table.SelectRows(#"Filas filtradas", each [Ano_Periodo] >= 2025)
in
    #"Filas filtradas1"
```

| # | Paso | Operación | Columnas afectadas |
|---:|---|---|---|
| 1 | Origen | Origen (PowerPlatform.Dataflows) | — |
| 2 | Workspaces | Navegación | — |
| 3 | b2ee365d-2f16-431d-a22b-a3d39f915104 | Navegación | — |
| 4 | b8a56a41-261b-47ff-8085-1fc406ba92de | Expresión | Data |
| 5 | Stock_VO_ | Expresión | Data |
| 6 | Columnas reordenadas | Reordenamiento | FechaDeCorte, IdCentros, IdEmpresas, IdSecciones, NombreCentro, FechaAlta, FechaRecepcion, ImporteCompra, vin, Matricula, NombreMarca, NombreGama, NombreModelo, DescripcionEstadoCompra, NombreEmpresa, DiasStock, DescripcionCompraTipos, ImporteBI, CaseUnidadNegocio |
| 7 | Columna duplicada | Duplicar columna | — |
| 8 | Columna duplicada1 | Duplicar columna | — |
| 9 | Columnas con nombre cambiado | Renombrado | 3 renombre(s) |
| 10 | Columnas quitadas | Eliminación de columnas | Elimina: FechaAlta, FechaRecepcion, Matricula, DiasStock, DescripcionCompraTipos |
| 11 | Columnas reordenadas1 | Reordenamiento | Ano_Periodo, Mes_Periodo, FechaDeCorte, IdCentros, IdEmpresas, IdSecciones, NombreCentro, ImporteCompra, VIN, NombreMarca, NombreGama, NombreModelo, NombreEmpresa, ImporteBI, CaseUnidadNegocio |
| 12 | Año extraído | Transformación de columnas | Ano_Periodo |
| 13 | Mes extraído | Transformación de columnas | Mes_Periodo |
| 14 | Columnas reordenadas2 | Reordenamiento | Ano_Periodo, Mes_Periodo, FechaDeCorte, VIN, NombreEmpresa, IdEmpresas, IdCentros, IdSecciones, NombreCentro, NombreModelo, ImporteCompra, NombreMarca, NombreGama, ImporteBI, CaseUnidadNegocio |
| 15 | Columnas con nombre cambiado1 | Renombrado | 1 renombre(s) |
| 16 | Columnas quitadas2 | Eliminación de columnas | Elimina: ImporteCompra |
| 17 | Columnas quitadas1 | Eliminación de columnas | Elimina: NombreMarca |
| 18 | Columnas con nombre cambiado2 | Renombrado | 1 renombre(s) |
| 19 | Columnas reordenadas3 | Reordenamiento | Ano_Periodo, Mes_Periodo, FechaDeCorte, VIN, NombreEmpresa, IdEmpresas, IdCentros, IdSecciones, NombreCentro, NombreModelo, TotalVenta, NombreMarca, NombreGama |
| 20 | Personalizada agregada | Columna personalizada | Facturado |
| 21 | Valor reemplazado | Reemplazo de valores | — |
| 22 | Filas filtradas | Filtro de filas | DescripcionEstadoCompra |
| 23 | Filas filtradas1 | Filtro de filas | Ano_Periodo |

## 4.13 Terceros (partición `Terceros`, 12 pasos)

Evidencia: `GC - Usados.SemanticModel/definition/tables/Terceros.tmdl`.

```m
let
    Origen = Sql.Database("USCVMCPSCB-10\PSCNOMINABD3", "PSCService_DB", [Query="[[SQL de 332 caracteres: ver «Consulta SQL» debajo]]"]),
    #"Columna combinada insertada" = Table.AddColumn(Origen, "Combinada", each Text.Combine({[Nombres], " ", [Apellido1]," ", Text.Trim([Apellido2])}), type text),
    #"Valor reemplazado" = Table.ReplaceValue(#"Columna combinada insertada","  "," ",Replacer.ReplaceText,{"Combinada"}),
    #"Valor reemplazado1" = Table.ReplaceValue(#"Valor reemplazado","  "," ",Replacer.ReplaceText,{"Combinada"}),
    #"Texto recortado" = Table.TransformColumns(#"Valor reemplazado1",{{"Combinada", Text.Trim, type text}}),
    #"Filas filtradas" = Table.SelectRows(#"Texto recortado", each [NifCif] <> null and [NifCif] <> ""),
    #"Texto en mayúsculas" = Table.TransformColumns(#"Filas filtradas",{{"Combinada", Text.Upper, type text}}),
    #"Tipo cambiado" = Table.TransformColumnTypes(#"Texto en mayúsculas",{{"FkTerceroClases", type text}}),
    #"Columnas quitadas" = Table.RemoveColumns(#"Tipo cambiado",{"Apellido1", "Apellido2"}),
    #"Tipo cambiado1" = Table.TransformColumnTypes(#"Columnas quitadas",{{"PkTerceros", type text}}),
    #"Duplicados quitados" = Table.Distinct(#"Tipo cambiado1", {"NifCif"}),
    #"Filas filtradas2" = Table.SelectRows(#"Duplicados quitados", each ([NifCif] <> "00000000"))
in
    #"Filas filtradas2"
```

Consulta SQL (texto completo de la consulta nativa):

```sql
SELECT DISTINCT
    st.FkTerceroClases,
    st.Apellido1,  
    st.Apellido2, 
    st.NifCif,
    st.PkTerceros,
    st.Nombre AS Nombres,
    st.Sexo AS Genero,
    stc.Email AS Email_Corporativo
FROM PSCService_DB.dbo.spiga_terceros st
LEFT JOIN PSCService_DB.dbo.spiga_tercerosCorreos stc
    ON st.PkTerceros = stc.PkFkTerceros;
```

| # | Paso | Operación | Columnas afectadas |
|---:|---|---|---|
| 1 | Origen | Origen | — |
| 2 | Columna combinada insertada | Columna personalizada | Combinada, Nombres, Apellido1, Apellido2 |
| 3 | Valor reemplazado | Reemplazo de valores | — |
| 4 | Valor reemplazado1 | Reemplazo de valores | — |
| 5 | Texto recortado | Transformación de columnas | Combinada |
| 6 | Filas filtradas | Filtro de filas | NifCif |
| 7 | Texto en mayúsculas | Transformación de columnas | Combinada |
| 8 | Tipo cambiado | Cambio de tipo | 1 cambio(s) de tipo: FkTerceroClases |
| 9 | Columnas quitadas | Eliminación de columnas | Elimina: Apellido1, Apellido2 |
| 10 | Tipo cambiado1 | Cambio de tipo | 1 cambio(s) de tipo: PkTerceros |
| 11 | Duplicados quitados | Quitar duplicados | — |
| 12 | Filas filtradas2 | Filtro de filas | NifCif |

## 4.14 Tipo (partición `Tipo`, 2 pasos)

Evidencia: `GC - Usados.SemanticModel/definition/tables/Tipo.tmdl`.

```m
let
    Origen = Table.FromRows(Json.Document(Binary.Decompress(Binary.FromText("i45W8itNLcsvVorViVYKLU5MATFjAQ==", BinaryEncoding.Base64), Compression.Deflate)), let _t = ((type nullable text) meta [Serialized.Text = true]) in type table [Origen = _t]),
    #"Tipo cambiado" = Table.TransformColumnTypes(Origen,{{"Origen", type text}})
in
    #"Tipo cambiado"
```

| # | Paso | Operación | Columnas afectadas |
|---:|---|---|---|
| 1 | Origen | Tabla embebida | — |
| 2 | Tipo cambiado | Cambio de tipo | 1 cambio(s) de tipo: Origen |

## 4.15 VO (partición `VO`, 9 pasos)

Evidencia: `GC - Usados.SemanticModel/definition/tables/VO.tmdl`.

```m
let
    Origen = Table.Combine({#"2025", #"2026"}),
    #"Tipo cambiado" = Table.TransformColumnTypes(Origen,{{"CONSECUTIVO", Int64.Type}, {"AÑO MI", Int64.Type}, {"MES MI", Int64.Type}, {"DIA MI", Int64.Type}, {"TRIMESTRE", type text}, {"CLASE", type text}, {"CARROCERIA", type text}, {"MARCA", type text}, {"MARCA SIMPLE", type text}, {"LINEA", type any}, {"MODELO", Int64.Type}, {"SERVICIO", type text}, {"ORIGEN", type any}, {"COLOR", type text}, {"SEGMENTO", type text}, {"CILINDRAJE", Int64.Type}, {"CANTIDAD EJES", Int64.Type}, {"PUERTAS", Int64.Type}, {"PASAJEROS SENTADOS", Int64.Type}, {"CAPACIDAD CARGA", Int64.Type}, {"DEPARTAMENTO", type text}, {"MUNICIPIO", type text}, {"REGIONAL", type text}, {"MES", type text}, {"FECHA", type date}, {"ENTIDAD", type text}, {"FINANCIACIÓN", type text}, {"FECHA FINAL", type date}, {"ENTIDAD  2", type text}, {"ESTADO VEHICULO", type text}, {"TIPO CREDITO", type text}, {"GMICA", type text}, {"CIUDAD RESIDENCIA DEL PROPIETARIO", type any}, {"COMBUSTIBLE ", type text}, {"RAZON SOCIAL", type text}, {"FINANCIACIÓN1", type text}, {"REGIONAL ANGELA DUQUE", type text}, {"MERCADO OBJETIVO ANGELA DUQUE ", type text}, {"MERCADO OBJ", type text}, {"Tipo", Int64.Type}}),
    #"Poner En Mayúsculas Cada Palabra" = Table.TransformColumns(#"Tipo cambiado",{{"COMBUSTIBLE ", Text.Proper, type text}}),
    #"Valor reemplazado" = Table.ReplaceValue(#"Poner En Mayúsculas Cada Palabra","0","N/A",Replacer.ReplaceText,{"COMBUSTIBLE "}),
    #"Filas filtradas" = Table.SelectRows(#"Valor reemplazado", each [MODELO] >= 2006),
    #"Filas filtradas1" = Table.SelectRows(
    #"Filas filtradas",
    each not List.Contains(
        {"BUS", "BUSETA", "CAMION", "MICROBUS", "TRACTOCAMION", "VOLQUETA"},
        [CLASE]
    )
),
    #"Poner En Mayúsculas Cada Palabra1" = Table.TransformColumns(#"Filas filtradas1",{{"MARCA", Text.Proper, type text}}),
    #"Valor reemplazado1" = Table.ReplaceValue(#"Poner En Mayúsculas Cada Palabra1","Byd","BYD",Replacer.ReplaceText,{"MARCA"}),
    #"Poner En Mayúsculas Cada Palabra2" = Table.TransformColumns(#"Valor reemplazado1",{{"LINEA", Text.Proper, type text}})
in
    #"Poner En Mayúsculas Cada Palabra2"
```

| # | Paso | Operación | Columnas afectadas |
|---:|---|---|---|
| 1 | Origen | Origen (Table.Combine) | — |
| 2 | Tipo cambiado | Cambio de tipo | 40 cambios de tipo |
| 3 | Poner En Mayúsculas Cada Palabra | Transformación de columnas | COMBUSTIBLE |
| 4 | Valor reemplazado | Reemplazo de valores | — |
| 5 | Filas filtradas | Filtro de filas | MODELO |
| 6 | Filas filtradas1 | Filtro de filas | CLASE |
| 7 | Poner En Mayúsculas Cada Palabra1 | Transformación de columnas | MARCA |
| 8 | Valor reemplazado1 | Reemplazo de valores | — |
| 9 | Poner En Mayúsculas Cada Palabra2 | Transformación de columnas | LINEA |

## 4.16 vw_UnidadDeNegocio (2) (partición `vw_UnidadDeNegocio (2)`, 5 pasos)

Evidencia: `GC - Usados.SemanticModel/definition/tables/vw_UnidadDeNegocio (2).tmdl`.

```m
let
    Origen = PowerPlatform.Dataflows(null),
    Workspaces = Origen{[Id="Workspaces"]}[Data],
    #"b2ee365d-2f16-431d-a22b-a3d39f915104" = Workspaces{[workspaceId="b2ee365d-2f16-431d-a22b-a3d39f915104"]}[Data],
    #"b6a86eb7-0a71-4ced-9fa8-c73e818d8701" = #"b2ee365d-2f16-431d-a22b-a3d39f915104"{[dataflowId="b6a86eb7-0a71-4ced-9fa8-c73e818d8701"]}[Data],
    vw_UnidadDeNegocio_ = #"b6a86eb7-0a71-4ced-9fa8-c73e818d8701"{[entity="vw_UnidadDeNegocio",version=""]}[Data]
in
    vw_UnidadDeNegocio_
```

| # | Paso | Operación | Columnas afectadas |
|---:|---|---|---|
| 1 | Origen | Origen (PowerPlatform.Dataflows) | — |
| 2 | Workspaces | Navegación | — |
| 3 | b2ee365d-2f16-431d-a22b-a3d39f915104 | Navegación | — |
| 4 | b6a86eb7-0a71-4ced-9fa8-c73e818d8701 | Expresión | Data |
| 5 | vw_UnidadDeNegocio_ | Expresión | Data |

## 4.17 Consignados (expresión compartida `Consignados`, 9 pasos)

Consulta compartida sin tabla propia. La cargan: `FacturadosNoEntregadosVN_VO`.

Evidencia: `GC - Usados.SemanticModel/definition/expressions.tmdl`.

```m
let
    Origen = Table.FromRows(Json.Document(Binary.Decompress(Binary.FromText("[[literal de 1312 caracteres omitido; ver GC - Usados.SemanticModel/definition/expressions.tmdl]]", BinaryEncoding.Base64), Compression.Deflate)), let _t = ((type nullable text) meta [Serialized.Text = true]) in type table [#"fecha " = _t, Centro = _t, #"Id Centro" = _t, Descripcion = _t, Cantidad = _t, empresa = _t, #"Id Empresa" = _t, Tipo = _t]),
    #"Tipo cambiado" = Table.TransformColumnTypes(Origen,{{"fecha ", type date}, {"Centro", type text}, {"Id Centro", type text}, {"Descripcion", type text}, {"Cantidad", Int64.Type}}),
    #"Columna duplicada" = Table.DuplicateColumn(#"Tipo cambiado", "Tipo", "Tipo - Copia"),
    #"Columnas con nombre cambiado" = Table.RenameColumns(#"Columna duplicada",{{"Tipo - Copia", "Marca"}}),
    #"Filas filtradas" = Table.SelectRows(#"Columnas con nombre cambiado", each ([Descripcion] = "Consignacion")),
    #"Columnas con nombre cambiado1" = Table.RenameColumns(#"Filas filtradas",{{"fecha ", "FechaDeCorte"}, {"Centro", "NombreCentro"}, {"Id Centro", "IdCentros"}, {"Descripcion", "DescripcionCompraTipos"}, {"Id Empresa", "IdEmpresas"}, {"empresa", "NombreEmpresa"}, {"Marca", "NombreMarca"}}),
    #"Columna duplicada1" = Table.DuplicateColumn(#"Columnas con nombre cambiado1", "NombreMarca", "NombreMarca - Copia"),
    #"Columnas con nombre cambiado2" = Table.RenameColumns(#"Columna duplicada1",{{"NombreMarca - Copia", "CaseUnidadNegocio"}, {"Tipo", "Tabla"}}),
    #"Valor reemplazado" = Table.ReplaceValue(#"Columnas con nombre cambiado2","Usados","VO",Replacer.ReplaceText,{"Tabla"})
in
    #"Valor reemplazado"
```

| # | Paso | Operación | Columnas afectadas |
|---:|---|---|---|
| 1 | Origen | Tabla embebida | — |
| 2 | Tipo cambiado | Cambio de tipo | 5 cambios de tipo |
| 3 | Columna duplicada | Duplicar columna | — |
| 4 | Columnas con nombre cambiado | Renombrado | 1 renombre(s) |
| 5 | Filas filtradas | Filtro de filas | Descripcion |
| 6 | Columnas con nombre cambiado1 | Renombrado | 7 renombre(s) |
| 7 | Columna duplicada1 | Duplicar columna | — |
| 8 | Columnas con nombre cambiado2 | Renombrado | 2 renombre(s) |
| 9 | Valor reemplazado | Reemplazo de valores | — |

## 4.18 Terceros Colombia (expresión compartida `Terceros Colombia`, 29 pasos)

Consulta compartida sin tabla propia. **Sin uso:** ninguna tabla la carga.

Evidencia: `GC - Usados.SemanticModel/definition/expressions.tmdl`.

```m
let
    Origen = Sql.Database("USCVMCPSCB-10\PSCNOMINABD3", "PSCService_DB", [Query="[[SQL de 344 caracteres: ver «Consulta SQL» debajo]]"]),
    #"Columna combinada insertada" = Table.AddColumn(Origen, "Combinada", each Text.Combine({[Nombres], " ", [Apellido1]," ", Text.Trim([Apellido2])}), type text),
    #"Valor reemplazado" = Table.ReplaceValue(#"Columna combinada insertada","  "," ",Replacer.ReplaceText,{"Combinada"}),
    #"Valor reemplazado1" = Table.ReplaceValue(#"Valor reemplazado","  "," ",Replacer.ReplaceText,{"Combinada"}),
    #"Texto recortado" = Table.TransformColumns(#"Valor reemplazado1",{{"Combinada", Text.Trim, type text}}),
    #"Filas filtradas" = Table.SelectRows(#"Texto recortado", each [Documento] <> null and [Documento] <> ""),
    #"Filas filtradas2" = Table.SelectRows(#"Filas filtradas", each [Combinada] <> null and [Combinada] <> ""),
    #"Filas filtradas1" = Table.SelectRows(#"Filas filtradas2", each [Email_Corporativo] <> null and [Email_Corporativo] <> ""),
    #"Filas filtradas3" = Table.SelectRows(#"Filas filtradas1", each [CodigoEmpleado] <> null and [CodigoEmpleado] <> ""),
    #"Filas filtradas4" = Table.SelectRows(#"Filas filtradas3", each [Email_Corporativo] <> null and [Email_Corporativo] <> ""),
    #"Texto recortado1" = Table.TransformColumns(#"Filas filtradas4",{{"Email_Corporativo", Text.Trim, type text}}),
    #"Tipo cambiado" = Table.TransformColumnTypes(#"Texto recortado1",{{"CodigoEmpleado", type text}}),
    Columnas = Table.SelectColumns(#"Tipo cambiado",{"CodigoEmpleado","Documento","Combinada","Email_Corporativo","Genero"}),
    #"Texto en mayúsculas" = Table.TransformColumns(Columnas,{{"Combinada", Text.Upper, type text}}),
#"Tildes reemplazadas" =
List.Accumulate(
    {
        {"Á","A"},
        {"É","E"},
        {"Í","I"},
        {"Ó","O"},
        {"Ú","U"}
    },
    #"Texto en mayúsculas",
    (state, current) =>
        Table.ReplaceValue(
            state,
            current{0},
            current{1},
            Replacer.ReplaceText,
            {"Combinada"}
        )
),
    #"Dividir columna por delimitador" = Table.SplitColumn(#"Tildes reemplazadas" , "Email_Corporativo", Splitter.SplitTextByDelimiter("@", QuoteStyle.Csv), {"Email_Corporativo.1", "Email_Corporativo.2"}),
    #"Tipo cambiado1" = Table.TransformColumnTypes(#"Dividir columna por delimitador",{{"Email_Corporativo.1", type text}, {"Email_Corporativo.2", type text}}),
    #"Valor reemplazado2" = Table.ReplaceValue(#"Tipo cambiado1",".","",Replacer.ReplaceText,{"Email_Corporativo.1"}),
    #"Personalizada agregada" = Table.AddColumn(#"Valor reemplazado2", "Email_Corporativo", each [Email_Corporativo.1]&"@"&[Email_Corporativo.2]),
    #"Columnas quitadas" = Table.RemoveColumns(#"Personalizada agregada",{"Email_Corporativo.1", "Email_Corporativo.2"}),
    Personalizado1 = Table.AddColumn(#"Columnas quitadas", "ll", each Text.Combine({[CodigoEmpleado]," ", [Documento]," ",
[Combinada], " ", Text.Trim([Email_Corporativo])}), type text),
    #"Duplicados quitados" = Table.Distinct(Personalizado1, {"ll"}),
    #"Filas filtradas5" = Table.SelectRows(#"Duplicados quitados", each [CodigoEmpleado] <> null and [CodigoEmpleado] <> ""),
    #"Filas filtradas6" = Table.SelectRows(#"Filas filtradas5", each [Documento] <> null and [Documento] <> ""),
    #"Filas filtradas7" = Table.SelectRows(#"Filas filtradas6", each [Combinada] <> null and [Combinada] <> ""),
    #"Filas filtradas8" = Table.SelectRows(#"Filas filtradas7", each [Email_Corporativo] <> null and [Email_Corporativo] <> ""),
    #"Columna duplicada" = Table.DuplicateColumn(#"Filas filtradas8", "Combinada", "Combinada - Copia"),
    #"Columnas con nombre cambiado" = Table.RenameColumns(#"Columna duplicada",{{"Combinada - Copia", "Nombre"}}),
    #"Personalizada agregada1" = Table.AddColumn(#"Columnas con nombre cambiado", "Pais", each "Colombia")
in
    #"Personalizada agregada1"
```

Consulta SQL (texto completo de la consulta nativa):

```sql
SELECT
    'CO' AS Pais,
    st.Apellido1,  
    st.Apellido2, 
    st.NifCif AS CodigoEmpleado,
    st.NifCif AS Documento,
    st.Nombre AS Nombres,
    st.Sexo AS Genero,
    stc.Email AS Email_Corporativo
FROM PSCService_DB.dbo.spiga_terceros st
LEFT JOIN PSCService_DB.dbo.spiga_tercerosCorreos stc
    ON st.PkTerceros = stc.PkFkTerceros;
```

| # | Paso | Operación | Columnas afectadas |
|---:|---|---|---|
| 1 | Origen | Origen | — |
| 2 | Columna combinada insertada | Columna personalizada | Combinada, Nombres, Apellido1, Apellido2 |
| 3 | Valor reemplazado | Reemplazo de valores | — |
| 4 | Valor reemplazado1 | Reemplazo de valores | — |
| 5 | Texto recortado | Transformación de columnas | Combinada |
| 6 | Filas filtradas | Filtro de filas | Documento |
| 7 | Filas filtradas2 | Filtro de filas | Combinada |
| 8 | Filas filtradas1 | Filtro de filas | Email_Corporativo |
| 9 | Filas filtradas3 | Filtro de filas | CodigoEmpleado |
| 10 | Filas filtradas4 | Filtro de filas | Email_Corporativo |
| 11 | Texto recortado1 | Transformación de columnas | Email_Corporativo |
| 12 | Tipo cambiado | Cambio de tipo | 1 cambio(s) de tipo: CodigoEmpleado |
| 13 | Columnas | Selección de columnas | CodigoEmpleado, Documento, Combinada, Email_Corporativo, Genero |
| 14 | Texto en mayúsculas | Transformación de columnas | Combinada |
| 15 | Tildes reemplazadas | List.Accumulate | — |
| 16 | Dividir columna por delimitador | Dividir columna | Email_Corporativo.1 |
| 17 | Tipo cambiado1 | Cambio de tipo | 2 cambio(s) de tipo: Email_Corporativo.1, Email_Corporativo.2 |
| 18 | Valor reemplazado2 | Reemplazo de valores | — |
| 19 | Personalizada agregada | Columna personalizada | Email_Corporativo, Email_Corporativo.1, Email_Corporativo.2 |
| 20 | Columnas quitadas | Eliminación de columnas | Elimina: Email_Corporativo.1, Email_Corporativo.2 |
| 21 | Personalizado1 | Columna personalizada | ll, CodigoEmpleado, Documento, Combinada, Email_Corporativo |
| 22 | Duplicados quitados | Quitar duplicados | — |
| 23 | Filas filtradas5 | Filtro de filas | CodigoEmpleado |
| 24 | Filas filtradas6 | Filtro de filas | Documento |
| 25 | Filas filtradas7 | Filtro de filas | Combinada |
| 26 | Filas filtradas8 | Filtro de filas | Email_Corporativo |
| 27 | Columna duplicada | Duplicar columna | — |
| 28 | Columnas con nombre cambiado | Renombrado | 1 renombre(s) |
| 29 | Personalizada agregada1 | Columna personalizada | Pais |

## 4.19 Terceros Perú (expresión compartida `Terceros Perú`, 29 pasos)

Consulta compartida sin tabla propia. **Sin uso:** ninguna tabla la carga.

Evidencia: `GC - Usados.SemanticModel/definition/expressions.tmdl`.

```m
let
    Origen = Sql.Database("USCVMCPSCB-10\PSCNOMINABD3", "PSCService_DB", [Query="[[SQL de 361 caracteres: ver «Consulta SQL» debajo]]"]),
    #"Columna combinada insertada" = Table.AddColumn(Origen, "Combinada", each Text.Combine({[Nombres], " ", [Apellido1]," ", Text.Trim([Apellido2])}), type text),
    #"Valor reemplazado" = Table.ReplaceValue(#"Columna combinada insertada","  "," ",Replacer.ReplaceText,{"Combinada"}),
    #"Valor reemplazado1" = Table.ReplaceValue(#"Valor reemplazado","  "," ",Replacer.ReplaceText,{"Combinada"}),
    #"Texto recortado" = Table.TransformColumns(#"Valor reemplazado1",{{"Combinada", Text.Trim, type text}}),
    #"Filas filtradas" = Table.SelectRows(#"Texto recortado", each [Documento] <> null and [Documento] <> ""),
    #"Filas filtradas2" = Table.SelectRows(#"Filas filtradas", each [Combinada] <> null and [Combinada] <> ""),
    #"Filas filtradas1" = Table.SelectRows(#"Filas filtradas2", each [Email_Corporativo] <> null and [Email_Corporativo] <> ""),
    #"Filas filtradas3" = Table.SelectRows(#"Filas filtradas1", each [CodigoEmpleado] <> null and [CodigoEmpleado] <> ""),
    #"Filas filtradas4" = Table.SelectRows(#"Filas filtradas3", each [Email_Corporativo] <> null and [Email_Corporativo] <> ""),
    #"Texto recortado1" = Table.TransformColumns(#"Filas filtradas4",{{"Email_Corporativo", Text.Trim, type text}}),
    #"Tipo cambiado" = Table.TransformColumnTypes(#"Texto recortado1",{{"CodigoEmpleado", type text}}),
    Columnas = Table.SelectColumns(#"Tipo cambiado",{"CodigoEmpleado","Documento","Combinada","Email_Corporativo"}),
    #"Texto en mayúsculas" = Table.TransformColumns(Columnas,{{"Combinada", Text.Upper, type text}}),
#"Tildes reemplazadas" =
List.Accumulate(
    {
        {"Á","A"},
        {"É","E"},
        {"Í","I"},
        {"Ó","O"},
        {"Ú","U"}
    },
    #"Texto en mayúsculas",
    (state, current) =>
        Table.ReplaceValue(
            state,
            current{0},
            current{1},
            Replacer.ReplaceText,
            {"Combinada"}
        )
),
    #"Dividir columna por delimitador" = Table.SplitColumn(#"Tildes reemplazadas" , "Email_Corporativo", Splitter.SplitTextByDelimiter("@", QuoteStyle.Csv), {"Email_Corporativo.1", "Email_Corporativo.2"}),
    #"Tipo cambiado1" = Table.TransformColumnTypes(#"Dividir columna por delimitador",{{"Email_Corporativo.1", type text}, {"Email_Corporativo.2", type text}}),
    #"Valor reemplazado2" = Table.ReplaceValue(#"Tipo cambiado1",".","",Replacer.ReplaceText,{"Email_Corporativo.1"}),
    #"Personalizada agregada" = Table.AddColumn(#"Valor reemplazado2", "Email_Corporativo", each [Email_Corporativo.1]&"@"&[Email_Corporativo.2]),
    #"Columnas quitadas" = Table.RemoveColumns(#"Personalizada agregada",{"Email_Corporativo.1", "Email_Corporativo.2"}),
    Personalizado1 = Table.AddColumn(#"Columnas quitadas", "ll", each Text.Combine({[CodigoEmpleado]," ", [Documento]," ",
[Combinada], " ", Text.Trim([Email_Corporativo])}), type text),
    #"Duplicados quitados" = Table.Distinct(Personalizado1, {"ll"}),
    #"Filas filtradas5" = Table.SelectRows(#"Duplicados quitados", each [CodigoEmpleado] <> null and [CodigoEmpleado] <> ""),
    #"Filas filtradas6" = Table.SelectRows(#"Filas filtradas5", each [Documento] <> null and [Documento] <> ""),
    #"Filas filtradas7" = Table.SelectRows(#"Filas filtradas6", each [Combinada] <> null and [Combinada] <> ""),
    #"Filas filtradas8" = Table.SelectRows(#"Filas filtradas7", each [Email_Corporativo] <> null and [Email_Corporativo] <> ""),
    #"Columna duplicada" = Table.DuplicateColumn(#"Filas filtradas8", "Combinada", "Combinada - Copia"),
    #"Columnas con nombre cambiado" = Table.RenameColumns(#"Columna duplicada",{{"Combinada - Copia", "Nombre"}}),
    #"Personalizada agregada1" = Table.AddColumn(#"Columnas con nombre cambiado", "Pais", each "Perú")
in
    #"Personalizada agregada1"
```

Consulta SQL (texto completo de la consulta nativa):

```sql
SELECT
    'PE' AS Pais,
    stp.Apellido1,  
    stp.Apellido2, 
CONCAT('P_', stp.NifCif) AS CodigoEmpleado,
CONCAT('P_', stp.NifCif) AS Documento,
    stp.Nombre AS Nombres,
    stcp.Email AS Email_Corporativo
FROM PSCService_DB.dbo.spiga_Terceros_Peru stp
LEFT JOIN PSCService_DB.dbo.spiga_tercerosCorreos_Peru stcp
    ON stp.PkTerceros = stcp.PkFkTerceros;
```

| # | Paso | Operación | Columnas afectadas |
|---:|---|---|---|
| 1 | Origen | Origen | — |
| 2 | Columna combinada insertada | Columna personalizada | Combinada, Nombres, Apellido1, Apellido2 |
| 3 | Valor reemplazado | Reemplazo de valores | — |
| 4 | Valor reemplazado1 | Reemplazo de valores | — |
| 5 | Texto recortado | Transformación de columnas | Combinada |
| 6 | Filas filtradas | Filtro de filas | Documento |
| 7 | Filas filtradas2 | Filtro de filas | Combinada |
| 8 | Filas filtradas1 | Filtro de filas | Email_Corporativo |
| 9 | Filas filtradas3 | Filtro de filas | CodigoEmpleado |
| 10 | Filas filtradas4 | Filtro de filas | Email_Corporativo |
| 11 | Texto recortado1 | Transformación de columnas | Email_Corporativo |
| 12 | Tipo cambiado | Cambio de tipo | 1 cambio(s) de tipo: CodigoEmpleado |
| 13 | Columnas | Selección de columnas | CodigoEmpleado, Documento, Combinada, Email_Corporativo |
| 14 | Texto en mayúsculas | Transformación de columnas | Combinada |
| 15 | Tildes reemplazadas | List.Accumulate | — |
| 16 | Dividir columna por delimitador | Dividir columna | Email_Corporativo.1 |
| 17 | Tipo cambiado1 | Cambio de tipo | 2 cambio(s) de tipo: Email_Corporativo.1, Email_Corporativo.2 |
| 18 | Valor reemplazado2 | Reemplazo de valores | — |
| 19 | Personalizada agregada | Columna personalizada | Email_Corporativo, Email_Corporativo.1, Email_Corporativo.2 |
| 20 | Columnas quitadas | Eliminación de columnas | Elimina: Email_Corporativo.1, Email_Corporativo.2 |
| 21 | Personalizado1 | Columna personalizada | ll, CodigoEmpleado, Documento, Combinada, Email_Corporativo |
| 22 | Duplicados quitados | Quitar duplicados | — |
| 23 | Filas filtradas5 | Filtro de filas | CodigoEmpleado |
| 24 | Filas filtradas6 | Filtro de filas | Documento |
| 25 | Filas filtradas7 | Filtro de filas | Combinada |
| 26 | Filas filtradas8 | Filtro de filas | Email_Corporativo |
| 27 | Columna duplicada | Duplicar columna | — |
| 28 | Columnas con nombre cambiado | Renombrado | 1 renombre(s) |
| 29 | Personalizada agregada1 | Columna personalizada | Pais |

## 4.20 spiga_InventarioVO (expresión compartida `spiga_InventarioVO`, 23 pasos)

Consulta compartida sin tabla propia. **Sin uso:** ninguna tabla la carga.

Evidencia: `GC - Usados.SemanticModel/definition/expressions.tmdl`.

```m
let
    Origen = PowerPlatform.Dataflows(null),
    Workspaces = Origen{[Id="Workspaces"]}[Data],
    #"b2ee365d-2f16-431d-a22b-a3d39f915104" = Workspaces{[workspaceId="b2ee365d-2f16-431d-a22b-a3d39f915104"]}[Data],
    #"b8a56a41-261b-47ff-8085-1fc406ba92de" = #"b2ee365d-2f16-431d-a22b-a3d39f915104"{[dataflowId="b8a56a41-261b-47ff-8085-1fc406ba92de"]}[Data],
    Inventario_VO_ = #"b8a56a41-261b-47ff-8085-1fc406ba92de"{[entity="Inventario_VO",version=""]}[Data],
    #"Columnas reordenadas" = Table.ReorderColumns(Inventario_VO_,{"Ano_Periodo", "Mes_Periodo", "FechaDeCorte", "IdEmpresas", "IdCentros", "IdSecciones", "NombreEmpresa", "NombreCentro", "NombreCentro_UDN", "CodCentro_UDN", "IdMarcas", "IdGamas", "NombreMarca", "NombreGama", "vin", "DescripcionCompraEstados", "Llave", "ECS", "CaseUnidadNegocio", "UsoDestino", "valorCompra", "NombreModelo", "UltimaUbicacionVN", "UbicacionVNFechaInventario", "FechaFactura", "Dias", "Edad", "pacto", "NuevaUbicacionReserva"}),
    #"Columnas con nombre cambiado" = Table.RenameColumns(#"Columnas reordenadas",{{"vin", "VIN"}}),
    #"Columnas reordenadas1" = Table.ReorderColumns(#"Columnas con nombre cambiado",{"Ano_Periodo", "Mes_Periodo", "FechaDeCorte", "VIN", "NombreEmpresa", "IdEmpresas", "IdCentros", "IdSecciones", "NombreCentro", "NombreCentro_UDN", "CodCentro_UDN", "IdMarcas", "IdGamas", "NombreMarca", "NombreGama", "DescripcionCompraEstados", "Llave", "ECS", "CaseUnidadNegocio", "UsoDestino", "valorCompra", "NombreModelo", "UltimaUbicacionVN", "UbicacionVNFechaInventario", "FechaFactura", "Dias", "Edad", "pacto", "NuevaUbicacionReserva"}),
    #"Columnas quitadas" = Table.RemoveColumns(#"Columnas reordenadas1",{"NombreCentro"}),
    #"Columnas con nombre cambiado1" = Table.RenameColumns(#"Columnas quitadas",{{"NombreCentro_UDN", "NombreCentro"}}),
    #"Columnas reordenadas2" = Table.ReorderColumns(#"Columnas con nombre cambiado1",{"Ano_Periodo", "Mes_Periodo", "FechaDeCorte", "VIN", "NombreEmpresa", "IdEmpresas", "IdCentros", "CodCentro_UDN", "IdSecciones", "NombreCentro", "NombreModelo", "IdMarcas", "IdGamas", "NombreMarca", "NombreGama", "DescripcionCompraEstados", "Llave", "ECS", "CaseUnidadNegocio", "UsoDestino", "valorCompra", "UltimaUbicacionVN", "UbicacionVNFechaInventario", "FechaFactura", "Dias", "Edad", "pacto", "NuevaUbicacionReserva"}),
    #"Columnas quitadas1" = Table.RemoveColumns(#"Columnas reordenadas2",{"IdCentros"}),
    #"Columnas con nombre cambiado2" = Table.RenameColumns(#"Columnas quitadas1",{{"CodCentro_UDN", "IdCentros"}}),
    #"Columnas reordenadas3" = Table.ReorderColumns(#"Columnas con nombre cambiado2",{"Ano_Periodo", "Mes_Periodo", "FechaDeCorte", "VIN", "NombreEmpresa", "IdEmpresas", "IdCentros", "IdSecciones", "NombreCentro", "NombreModelo", "valorCompra", "IdGamas", "NombreMarca", "IdMarcas", "NombreGama", "DescripcionCompraEstados", "Llave", "ECS", "CaseUnidadNegocio", "UsoDestino", "UltimaUbicacionVN", "UbicacionVNFechaInventario", "FechaFactura", "Dias", "Edad", "pacto", "NuevaUbicacionReserva"}),
    #"Columnas quitadas2" = Table.RemoveColumns(#"Columnas reordenadas3",{"Llave", "ECS", "UsoDestino", "UltimaUbicacionVN", "UbicacionVNFechaInventario", "NuevaUbicacionReserva"}),
    #"Columnas reordenadas4" = Table.ReorderColumns(#"Columnas quitadas2",{"Ano_Periodo", "Mes_Periodo", "FechaDeCorte", "VIN", "NombreEmpresa", "IdEmpresas", "IdCentros", "IdSecciones", "NombreCentro", "NombreModelo", "valorCompra", "IdGamas", "CaseUnidadNegocio", "NombreMarca", "IdMarcas", "NombreGama", "DescripcionCompraEstados", "FechaFactura", "Dias", "Edad", "pacto"}),
    #"Columnas quitadas3" = Table.RemoveColumns(#"Columnas reordenadas4",{"NombreMarca"}),
    #"Columnas con nombre cambiado3" = Table.RenameColumns(#"Columnas quitadas3",{{"CaseUnidadNegocio", "NombreMarca"}}),
    #"Personalizada agregada" = Table.AddColumn(#"Columnas con nombre cambiado3", "Facturado", each "Inventario VO"),
    #"Columnas con nombre cambiado4" = Table.RenameColumns(#"Personalizada agregada",{{"valorCompra", "TotalVenta"}}),
    #"Columnas quitadas4" = Table.RemoveColumns(#"Columnas con nombre cambiado4",{"DescripcionCompraEstados"}),
    #"Final del mes calculado" = Table.TransformColumns(#"Columnas quitadas4",{{"FechaDeCorte", Date.EndOfMonth, type datetime}}),
    #"Tipo cambiado" = Table.TransformColumnTypes(#"Final del mes calculado",{{"FechaDeCorte", type date}})

in
    #"Tipo cambiado"
```

| # | Paso | Operación | Columnas afectadas |
|---:|---|---|---|
| 1 | Origen | Origen (PowerPlatform.Dataflows) | — |
| 2 | Workspaces | Navegación | — |
| 3 | b2ee365d-2f16-431d-a22b-a3d39f915104 | Navegación | — |
| 4 | b8a56a41-261b-47ff-8085-1fc406ba92de | Expresión | Data |
| 5 | Inventario_VO_ | Expresión | Data |
| 6 | Columnas reordenadas | Reordenamiento | Ano_Periodo, Mes_Periodo, FechaDeCorte, IdEmpresas, IdCentros, IdSecciones, NombreEmpresa, NombreCentro, NombreCentro_UDN, CodCentro_UDN, IdMarcas, IdGamas, NombreMarca, NombreGama, vin, DescripcionCompraEstados, Llave, ECS, CaseUnidadNegocio, UsoDestino, valorCompra, NombreModelo, UltimaUbicacionVN, UbicacionVNFechaInventario, FechaFactura, Dias, Edad, pacto, NuevaUbicacionReserva |
| 7 | Columnas con nombre cambiado | Renombrado | 1 renombre(s) |
| 8 | Columnas reordenadas1 | Reordenamiento | Ano_Periodo, Mes_Periodo, FechaDeCorte, VIN, NombreEmpresa, IdEmpresas, IdCentros, IdSecciones, NombreCentro, NombreCentro_UDN, CodCentro_UDN, IdMarcas, IdGamas, NombreMarca, NombreGama, DescripcionCompraEstados, Llave, ECS, CaseUnidadNegocio, UsoDestino, valorCompra, NombreModelo, UltimaUbicacionVN, UbicacionVNFechaInventario, FechaFactura, Dias, Edad, pacto, NuevaUbicacionReserva |
| 9 | Columnas quitadas | Eliminación de columnas | Elimina: NombreCentro |
| 10 | Columnas con nombre cambiado1 | Renombrado | 1 renombre(s) |
| 11 | Columnas reordenadas2 | Reordenamiento | Ano_Periodo, Mes_Periodo, FechaDeCorte, VIN, NombreEmpresa, IdEmpresas, IdCentros, CodCentro_UDN, IdSecciones, NombreCentro, NombreModelo, IdMarcas, IdGamas, NombreMarca, NombreGama, DescripcionCompraEstados, Llave, ECS, CaseUnidadNegocio, UsoDestino, valorCompra, UltimaUbicacionVN, UbicacionVNFechaInventario, FechaFactura, Dias, Edad, pacto, NuevaUbicacionReserva |
| 12 | Columnas quitadas1 | Eliminación de columnas | Elimina: IdCentros |
| 13 | Columnas con nombre cambiado2 | Renombrado | 1 renombre(s) |
| 14 | Columnas reordenadas3 | Reordenamiento | Ano_Periodo, Mes_Periodo, FechaDeCorte, VIN, NombreEmpresa, IdEmpresas, IdCentros, IdSecciones, NombreCentro, NombreModelo, valorCompra, IdGamas, NombreMarca, IdMarcas, NombreGama, DescripcionCompraEstados, Llave, ECS, CaseUnidadNegocio, UsoDestino, UltimaUbicacionVN, UbicacionVNFechaInventario, FechaFactura, Dias, Edad, pacto, NuevaUbicacionReserva |
| 15 | Columnas quitadas2 | Eliminación de columnas | Elimina: Llave, ECS, UsoDestino, UltimaUbicacionVN, UbicacionVNFechaInventario, NuevaUbicacionReserva |
| 16 | Columnas reordenadas4 | Reordenamiento | Ano_Periodo, Mes_Periodo, FechaDeCorte, VIN, NombreEmpresa, IdEmpresas, IdCentros, IdSecciones, NombreCentro, NombreModelo, valorCompra, IdGamas, CaseUnidadNegocio, NombreMarca, IdMarcas, NombreGama, DescripcionCompraEstados, FechaFactura, Dias, Edad, pacto |
| 17 | Columnas quitadas3 | Eliminación de columnas | Elimina: NombreMarca |
| 18 | Columnas con nombre cambiado3 | Renombrado | 1 renombre(s) |
| 19 | Personalizada agregada | Columna personalizada | Facturado |
| 20 | Columnas con nombre cambiado4 | Renombrado | 1 renombre(s) |
| 21 | Columnas quitadas4 | Eliminación de columnas | Elimina: DescripcionCompraEstados |
| 22 | Final del mes calculado | Transformación de columnas | FechaDeCorte |
| 23 | Tipo cambiado | Cambio de tipo | 1 cambio(s) de tipo: FechaDeCorte |

## 4.21 spiga_FacturadosNoEntregadosVO (expresión compartida `spiga_FacturadosNoEntregadosVO`, 15 pasos)

Consulta compartida sin tabla propia. **Sin uso:** ninguna tabla la carga.

Evidencia: `GC - Usados.SemanticModel/definition/expressions.tmdl`.

```m
let
    Origen = Sql.Databases("USCVMCPSCB-10\PSCNOMINABD3"),
    PSCService_DB = Origen{[Name="PSCService_DB"]}[Data],
    dbo_spiga_FacturadosNoEntregadosVO = PSCService_DB{[Schema="dbo",Item="spiga_FacturadosNoEntregadosVO"]}[Data],
    #"Otras columnas quitadas" = Table.SelectColumns(dbo_spiga_FacturadosNoEntregadosVO,{"Ano_Periodo", "Mes_Periodo", "FechaDeCorte", "IdEmpresas", "IdCentros", "FacturaCompra", "VIN", "NombreMarca", "IdGamas", "NombreGama", "NombreModelo", "DescripcionCompraTipos", "NombreCentro", "IdSecciones", "DiasAntiguedadStock", "TotalVenta", "FechaFacturaCompra"}),
    #"Columnas reordenadas" = Table.ReorderColumns(#"Otras columnas quitadas",{"Ano_Periodo", "Mes_Periodo", "FechaDeCorte", "IdEmpresas", "VIN", "NombreMarca", "NombreGama", "NombreCentro", "DiasAntiguedadStock", "FacturaCompra", "FechaFacturaCompra"}),
    #"Personalizada agregada" = Table.AddColumn(#"Columnas reordenadas", "Personalizado", each Sql.Database("USCVMCPSCB-10\PSCNOMINABD3", "PSCService_DB", [Query="[[SQL de 736 caracteres: ver «Consulta SQL» debajo]]"])),
    Personalizado = #"Personalizada agregada"{0}[Personalizado],
    #"Literal insertado" = Table.AddColumn(Personalizado, "Facturado", each "No Facturado VO", type text),
    #"Valor reemplazado" = Table.ReplaceValue(#"Literal insertado","No Facturado VO","Facturados No Entregados VO",Replacer.ReplaceText,{"Facturado"}),
    #"Valor reemplazado1" = Table.ReplaceValue(#"Valor reemplazado","Clientes Externos","Consigna",Replacer.ReplaceText,{"Descripcioncompratipos"}),
    #"Filas filtradas" = Table.SelectRows(#"Valor reemplazado1", each not Text.StartsWith([Descripcioncompratipos], "Consi")),
    #"Filas filtradas1" = Table.SelectRows(#"Filas filtradas", each not Text.Contains([Descripcioncompratipos], "Fuera")),
    #"Filas filtradas2" = Table.SelectRows(#"Filas filtradas1", each Text.StartsWith([NombreCentro], "VO")),
    #"Tipo cambiado" = Table.TransformColumnTypes(#"Filas filtradas2",{{"FechaDeCorte", type date}}),
    #"Final del mes calculado" = Table.TransformColumns(#"Tipo cambiado",{{"FechaDeCorte", Date.EndOfMonth, type date}})
in
    #"Final del mes calculado"
```

Consulta SQL (texto completo de la consulta nativa):

```sql
SELECT Ano_Periodo, Mes_Periodo, VIN, IdGamas, NombreCentro, Descripcioncompratipos, TotalVenta,NombreMarca, NombreGama, IdEmpresas,IdSecciones, IdCentros, Datefromparts(year(FechaDeCorte),month(FechaDeCorte),day(FechaDeCorte)) FechaDeCorte,
FechaFacturaCompra,
DATEDIFF(d,FechaFacturaCompra,GETDATE()) AS Dias,
Edad = CASE
	WHEN DATEDIFF(d,FechaFacturaCompra,GETDATE()) > 90 THEN '>90'

		WHEN DATEDIFF(d,FechaFacturaCompra,GETDATE()) > 60 THEN '61-90'

			WHEN DATEDIFF(d,FechaFacturaCompra,GETDATE()) > 60 THEN '61-90'

				WHEN DATEDIFF(d,FechaFacturaCompra,GETDATE()) > 30 THEN '31-60'
				WHEN DATEDIFF(d,FechaFacturaCompra,GETDATE()) >= 0 THEN '0-30'
				ELSE '<0'
END 
FROM [PSCService_DB].[dbo].[spiga_FacturadosNoEntregadosVO]
```

| # | Paso | Operación | Columnas afectadas |
|---:|---|---|---|
| 1 | Origen | Origen | — |
| 2 | PSCService_DB | Navegación | — |
| 3 | dbo_spiga_FacturadosNoEntregadosVO | Navegación | — |
| 4 | Otras columnas quitadas | Selección de columnas | Ano_Periodo, Mes_Periodo, FechaDeCorte, IdEmpresas, IdCentros, FacturaCompra, VIN, NombreMarca, IdGamas, NombreGama, NombreModelo, DescripcionCompraTipos, NombreCentro, IdSecciones, DiasAntiguedadStock, TotalVenta, FechaFacturaCompra |
| 5 | Columnas reordenadas | Reordenamiento | Ano_Periodo, Mes_Periodo, FechaDeCorte, IdEmpresas, VIN, NombreMarca, NombreGama, NombreCentro, DiasAntiguedadStock, FacturaCompra, FechaFacturaCompra |
| 6 | Personalizada agregada | Columna personalizada | Personalizado |
| 7 | Personalizado | Expresión | Personalizado |
| 8 | Literal insertado | Columna personalizada | Facturado |
| 9 | Valor reemplazado | Reemplazo de valores | — |
| 10 | Valor reemplazado1 | Reemplazo de valores | — |
| 11 | Filas filtradas | Filtro de filas | Descripcioncompratipos |
| 12 | Filas filtradas1 | Filtro de filas | Descripcioncompratipos |
| 13 | Filas filtradas2 | Filtro de filas | NombreCentro |
| 14 | Tipo cambiado | Cambio de tipo | 1 cambio(s) de tipo: FechaDeCorte |
| 15 | Final del mes calculado | Transformación de columnas | FechaDeCorte |

## 4.22 2025 (expresión compartida `2025`, 7 pasos)

Consulta compartida sin tabla propia. La cargan: `VO`.

Evidencia: `GC - Usados.SemanticModel/definition/expressions.tmdl`.

```m
let
    Origen = SharePoint.Files("https://casatoro2.sharepoint.com/sites/BellpiData/", [ApiVersion = 15]),
    #"Filas filtradas" = Table.SelectRows(Origen, each Text.Contains([Name], "Finandina")),
    #"Finandina xlsx_https://casatoro2 sharepoint com/sites/BellpiData/Documentos compartidos/Fuentes de datos/" = #"Filas filtradas"{[Name="Finandina.xlsx",#"Folder Path"="https://casatoro2.sharepoint.com/sites/BellpiData/Documentos compartidos/Fuentes de datos/"]}[Content],
    #"Libro de Excel importado" = Excel.Workbook(#"Finandina xlsx_https://casatoro2 sharepoint com/sites/BellpiData/Documentos compartidos/Fuentes de datos/"),
    BD2_Sheet = #"Libro de Excel importado"{[Item="BD2",Kind="Sheet"]}[Data],
    #"Encabezados promovidos" = Table.PromoteHeaders(BD2_Sheet, [PromoteAllScalars=true]),
    #"Tipo cambiado" = Table.TransformColumnTypes(#"Encabezados promovidos",{{"CONSECUTIVO", Int64.Type}, {"AÑO MI", Int64.Type}, {"MES MI", Int64.Type}, {"DIA MI", Int64.Type}, {"TRIMESTRE", type text}, {"CLASE", type text}, {"CARROCERIA", type text}, {"MARCA", type text}, {"MARCA SIMPLE", type text}, {"LINEA", type any}, {"MODELO", Int64.Type}, {"SERVICIO", type text}, {"ORIGEN", type text}, {"COLOR", type text}, {"SEGMENTO", type text}, {"CILINDRAJE", Int64.Type}, {"CANTIDAD EJES", Int64.Type}, {"PUERTAS", Int64.Type}, {"PASAJEROS SENTADOS", Int64.Type}, {"CAPACIDAD CARGA", Int64.Type}, {"DEPARTAMENTO", type text}, {"MUNICIPIO", type text}, {"REGIONAL", type text}, {"MES", type text}, {"FECHA", type date}, {"ENTIDAD", type text}, {"FINANCIACIÓN", type text}, {"FECHA FINAL", type date}, {"ENTIDAD  2", type text}, {"ESTADO VEHICULO", type text}, {"TIPO CREDITO", type text}, {"GMICA", type text}, {"CIUDAD RESIDENCIA DEL PROPIETARIO", type text}, {"COMBUSTIBLE ", type text}, {"RAZON SOCIAL", type text}, {"FINANCIACIÓN1", type text}, {"REGIONAL ANGELA DUQUE", type text}, {"MERCADO OBJETIVO ANGELA DUQUE ", type text}, {"MERCADO OBJ", type text}, {"Tipo", Int64.Type}})
in
    #"Tipo cambiado"
```

| # | Paso | Operación | Columnas afectadas |
|---:|---|---|---|
| 1 | Origen | Origen | — |
| 2 | Filas filtradas | Filtro de filas | Name |
| 3 | #"Finandina xlsx_https: | Expresión | Content |
| 4 | Libro de Excel importado | Origen | — |
| 5 | BD2_Sheet | Expresión | Data |
| 6 | Encabezados promovidos | Promover encabezados | — |
| 7 | Tipo cambiado | Cambio de tipo | 40 cambios de tipo |

## 4.23 2026 (expresión compartida `2026`, 7 pasos)

Consulta compartida sin tabla propia. La cargan: `VO`.

Evidencia: `GC - Usados.SemanticModel/definition/expressions.tmdl`.

```m
let
    Origen = SharePoint.Files("https://casatoro2.sharepoint.com/sites/BellpiData/", [ApiVersion = 15]),
    #"Filas filtradas" = Table.SelectRows(Origen, each Text.Contains([Name], "Finandina")),
    #"Finandina xlsx_https://casatoro2 sharepoint com/sites/BellpiData/Documentos compartidos/Fuentes de datos/" = #"Filas filtradas"{[Name="Finandina.xlsx",#"Folder Path"="https://casatoro2.sharepoint.com/sites/BellpiData/Documentos compartidos/Fuentes de datos/"]}[Content],
    #"Libro de Excel importado" = Excel.Workbook(#"Finandina xlsx_https://casatoro2 sharepoint com/sites/BellpiData/Documentos compartidos/Fuentes de datos/"),
    BD3_Sheet = #"Libro de Excel importado"{[Item="BD3",Kind="Sheet"]}[Data],
    #"Encabezados promovidos" = Table.PromoteHeaders(BD3_Sheet, [PromoteAllScalars=true]),
    #"Tipo cambiado" = Table.TransformColumnTypes(#"Encabezados promovidos",{{"CONSECUTIVO", Int64.Type}, {"AÑO MI", Int64.Type}, {"MES MI", Int64.Type}, {"DIA MI", Int64.Type}, {"TRIMESTRE", type text}, {"CLASE", type text}, {"CARROCERIA", type text}, {"MARCA", type text}, {"MARCA SIMPLE", type text}, {"LINEA", type any}, {"MODELO", Int64.Type}, {"SERVICIO", type text}, {"ORIGEN", type any}, {"COLOR", type text}, {"SEGMENTO", type text}, {"CILINDRAJE", Int64.Type}, {"CANTIDAD EJES", Int64.Type}, {"PUERTAS", Int64.Type}, {"PASAJEROS SENTADOS", Int64.Type}, {"CAPACIDAD CARGA", Int64.Type}, {"DEPARTAMENTO", type text}, {"MUNICIPIO", type text}, {"REGIONAL", type text}, {"MES", type text}, {"FECHA", type date}, {"ENTIDAD", type text}, {"FINANCIACIÓN", type text}, {"FECHA FINAL", type date}, {"ENTIDAD  2", type text}, {"ESTADO VEHICULO", type text}, {"TIPO CREDITO", type text}, {"GMICA", type text}, {"CIUDAD RESIDENCIA DEL PROPIETARIO", type any}, {"COMBUSTIBLE ", type text}, {"RAZON SOCIAL", type text}, {"FINANCIACIÓN1", type text}, {"REGIONAL ANGELA DUQUE", type text}, {"MERCADO OBJETIVO ANGELA DUQUE ", type text}, {"MERCADO OBJ", type text}, {"Tipo", Int64.Type}})
in
    #"Tipo cambiado"
```

| # | Paso | Operación | Columnas afectadas |
|---:|---|---|---|
| 1 | Origen | Origen | — |
| 2 | Filas filtradas | Filtro de filas | Name |
| 3 | #"Finandina xlsx_https: | Expresión | Content |
| 4 | Libro de Excel importado | Origen | — |
| 5 | BD3_Sheet | Expresión | Data |
| 6 | Encabezados promovidos | Promover encabezados | — |
| 7 | Tipo cambiado | Cambio de tipo | 40 cambios de tipo |

## 4.24 2024 (expresión compartida `2024`, 7 pasos)

Consulta compartida sin tabla propia. **Sin uso:** ninguna tabla la carga.

Evidencia: `GC - Usados.SemanticModel/definition/expressions.tmdl`.

```m
let
    Origen = SharePoint.Files("https://casatoro2.sharepoint.com/sites/BellpiData/", [ApiVersion = 15]),
    #"Filas filtradas" = Table.SelectRows(Origen, each Text.Contains([Name], "Finandina")),
    #"Finandina xlsx_https://casatoro2 sharepoint com/sites/BellpiData/Documentos compartidos/Fuentes de datos/" = #"Filas filtradas"{[Name="Finandina.xlsx",#"Folder Path"="https://casatoro2.sharepoint.com/sites/BellpiData/Documentos compartidos/Fuentes de datos/"]}[Content],
    #"Libro de Excel importado" = Excel.Workbook(#"Finandina xlsx_https://casatoro2 sharepoint com/sites/BellpiData/Documentos compartidos/Fuentes de datos/"),
    BD1_Sheet = #"Libro de Excel importado"{[Item="BD1",Kind="Sheet"]}[Data],
    #"Encabezados promovidos" = Table.PromoteHeaders(BD1_Sheet, [PromoteAllScalars=true]),
    #"Tipo cambiado" = Table.TransformColumnTypes(#"Encabezados promovidos",{{"CONSECUTIVO", Int64.Type}, {"AÑO MI", Int64.Type}, {"MES MI", Int64.Type}, {"DIA MI", Int64.Type}, {"TRIMESTRE", type text}, {"CLASE", type text}, {"CARROCERIA", type text}, {"MARCA", type text}, {"MARCA SIMPLE", type text}, {"LINEA", type any}, {"MODELO", Int64.Type}, {"SERVICIO", type text}, {"ORIGEN", type any}, {"COLOR", type text}, {"SEGMENTO", type text}, {"CILINDRAJE", Int64.Type}, {"CANTIDAD EJES", Int64.Type}, {"PUERTAS", Int64.Type}, {"PASAJEROS SENTADOS", Int64.Type}, {"CAPACIDAD CARGA", Int64.Type}, {"DEPARTAMENTO", type text}, {"MUNICIPIO", type text}, {"REGIONAL", type text}, {"MES", type text}, {"FECHA", type date}, {"ENTIDAD", type text}, {"FINANCIACIÓN", type text}, {"FECHA FINAL", type date}, {"ENTIDAD  2", type text}, {"ESTADO VEHICULO", type text}, {"TIPO CREDITO", type text}, {"GMICA", type text}, {"CIUDAD RESIDENCIA DEL PROPIETARIO", type any}, {"COMBUSTIBLE ", type text}, {"RAZON SOCIAL", type text}, {"FINANCIACIÓN1", type text}, {"REGIONAL ANGELA DUQUE", type text}, {"MERCADO OBJETIVO ANGELA DUQUE ", type text}, {"MERCADO OBJ", type text}, {"Tipo", Int64.Type}})
in
    #"Tipo cambiado"
```

| # | Paso | Operación | Columnas afectadas |
|---:|---|---|---|
| 1 | Origen | Origen | — |
| 2 | Filas filtradas | Filtro de filas | Name |
| 3 | #"Finandina xlsx_https: | Expresión | Content |
| 4 | Libro de Excel importado | Origen | — |
| 5 | BD1_Sheet | Expresión | Data |
| 6 | Encabezados promovidos | Promover encabezados | — |
| 7 | Tipo cambiado | Cambio de tipo | 40 cambios de tipo |

# 5. Modelo de datos

## 5.1 Tablas

Evidencia: `GC - Usados.SemanticModel/definition/tables/<Tabla>.tmdl`.

| table_id | Tabla | Origen | Visibilidad | Columnas | Medidas | Particiones (modo) |
|---|---|---|---|---:|---:|---|
| 11ce05f8-f5a0-4ce7-8f26-7c5083e6e64e | _Medidas | Importada (M) | Visible | 1 | 57 | _Medidas (import) |
| 9856d19b-d203-4517-a49e-ef3f9151f13e | buybags_view | Importada (M) | Visible | 2 | 0 | buybags_view (import) |
| 239f980c-b23e-4821-8d07-ebb562b345b9 | Calendario | Calculada DAX | Visible | 9 | 0 | Calendario (import) |
| 5f75fc7c-db84-4d85-95b2-d59a87db6d7f | CustodioCompras | Importada (M) | Visible | 22 | 0 | CustodioCompras (import) |
| 46e38687-f475-4fd7-960a-59d05b48908d | entregas_totales | Importada (M) | Visible | 60 | 0 | entregas_totales (import) |
| acb332b4-6eaa-4fc1-b55a-909a50eb2538 | FacturadosNoEntregadosVN_VO | Importada (M) | Visible | 35 | 0 | FacturadosNoEntregadosVN_VO (import) |
| e5e36d45-7183-4cce-befb-354d979fc458 | FECHA ACTUALIZACIÓN | Importada (M) | Visible | 1 | 0 | FECHA ACTUALIZACIÓN (import) |
| 4ac3bff5-86c7-432f-93ff-ccb8ffdab64a | Inventario VO | Importada (M) | Visible | 29 | 0 | Inventario VO (import) |
| 0148cf56-291d-4f83-8279-d16cae36c1db | Inventarios_VN | Importada (M) | Visible | 25 | 0 | Inventarios_VN (import) |
| 98202935-7907-4214-b891-e200ab4bc02f | license_plates_view | Importada (M) | Visible | 2 | 0 | license_plates_view (import) |
| c29297bd-09ae-4fff-8d8b-ed27bdbaa0ac | LinkTable | Calculada DAX | Visible | 26 | 0 | LinkTable (import) |
| 16bc42c6-e56b-4e92-b2e1-9c584f28987c | runt_final | Importada (M) | Visible | 67 | 0 | runt_final (import) |
| 4e9360df-dfa4-4a0b-9d2c-1d2fa7735316 | spiga_Compras_SEL_StockVO | Importada (M) | Visible | 23 | 0 | spiga_Compras_SEL_StockVO (import) |
| 841b88f9-05f4-4bbe-b897-344d4c4a4573 | Stock_VO | Importada (M) | Visible | 15 | 0 | Stock_VO (import) |
| cafb4511-f5e3-43b8-90e2-98026116e14f | Tercero | Calculada DAX | Visible | 16 | 0 | Tercero (import) |
| 3f171ca8-6c47-4245-9275-329bd2363fa1 | Terceros | Importada (M) | Visible | 8 | 0 | Terceros (import) |
| 4db95f66-3cac-4116-bb6e-d10645307b69 | Tipo | Importada (M) | Oculta | 1 | 0 | Tipo (import) |
| 67cb4859-7721-4825-bb60-8ae2ea382dc2 | VO | Importada (M) | Visible | 41 | 0 | VO (import) |
| 7d78b547-e4b6-4f79-8dd7-240ca22e9bd9 | vw_UnidadDeNegocio (2) | Importada (M) | Visible | 24 | 0 | vw_UnidadDeNegocio (2) (import) |

Además, 33 tablas de fecha automáticas (inventario en 6.2).

Rol y granularidad (Inferido: se deducen de columnas, llaves y relaciones; no se vieron datos):

- **Hechos:** `entregas_totales` (una fila por entrega a cliente); `FacturadosNoEntregadosVN_VO` (una fila por vehículo facturado no entregado, más las filas anexadas de «Consignados», que el filtro del paso 21 puede dejar fuera: H-A28); `Inventario VO` e `Inventarios_VN` (una fila por vehículo en inventario a la fecha de corte); `CustodioCompras` y `spiga_Compras_SEL_StockVO` (una fila por vehículo en custodia o compra); `VO` (una fila por traspaso de los archivos de Finandina); `runt_final` (matrículas del RUNT, una fila por registro con su cantidad).
- **Puente y dimensiones:** `LinkTable` conecta por `Llave` las tablas de hechos (no tiene datos propios); `Calendario` es la fecha de `LinkTable`; `Tercero` es un registro por cliente de `entregas_totales`; `Stock_VO` conecta `FacturadosNoEntregadosVN_VO` y `spiga_Compras_SEL_StockVO` por VIN y no la usa ningún visual ni medida (H-A32); `spiga_Compras_SEL_StockVO` y `Stock_VO` leen la misma entidad (H-A29).
- **Auxiliares:** `_Medidas` (solo agrupa las medidas), `FECHA ACTUALIZACIÓN` (una fila con la fecha de actualización), `Tipo` (tabla escrita a mano con Nuevos y Usados, oculta y sin relaciones), `Terceros`, `vw_UnidadDeNegocio (2)`, `buybags_view` y `license_plates_view` (consultadas por búsqueda desde columnas calculadas; sin relaciones) y las 33 tablas de fecha automáticas.

## 5.2 Relaciones

Evidencia: `GC - Usados.SemanticModel/definition/relationships.tmdl`.

| relationship_id | Desde | Hacia | Cardinalidad | Filtro | Activa | joinOnDateBehavior |
|---|---|---|---|---|---|---|
| 6186d2e2-8a84-4357-bd63-2a3b9e8c331f | FECHA ACTUALIZACIÓN[Fecha] | LocalDateTable_2b5ce7f8-dd8a-423a-b1c8-f4090442f8b0[Date] | many:one | oneDirection | Sí | datePartOnly |
| 52bd7eb2-cd6b-4ce3-81f4-e4b1c2c982f9 | entregas_totales[fechadecorte] | LocalDateTable_297d685a-3029-4779-ac84-f935fc11a3bd[Date] | many:one | oneDirection | Sí | datePartOnly |
| b038b070-1431-483a-ac4b-fe692331e882 | entregas_totales[fechaentregacliente] | LocalDateTable_88e658dd-ea51-409b-b97f-1fa708dec5f3[Date] | many:one | oneDirection | Sí | datePartOnly |
| b2a5d3bb-32ae-4f23-8d2f-cfc92835f898 | entregas_totales[fechafactura] | LocalDateTable_5506d67c-3620-498b-b6d1-ac540de0ce21[Date] | many:one | oneDirection | Sí | datePartOnly |
| 465444cb-7f0a-4e78-8837-7dc2bfd408ff | entregas_totales[fechamod] | LocalDateTable_99149921-54f2-4f62-9041-9e79dca338c5[Date] | many:one | oneDirection | Sí | datePartOnly |
| 3a05a150-ec74-4ed4-af6f-bfe5a9384f75 | entregas_totales[fechamatriculacion] | LocalDateTable_1997422b-301e-407c-b06e-a5969b431445[Date] | many:one | oneDirection | Sí | datePartOnly |
| 35d4e88e-49d3-405f-8f92-de0d0f4d491e | entregas_totales[Inicio del mes] | LocalDateTable_a7e944ca-bee1-43c3-a140-d475369f027d[Date] | many:one | oneDirection | Sí | datePartOnly |
| a919ad89-ffab-4465-ad79-9be3697add6f | Calendario[Fecha] | LocalDateTable_1d34ebb3-e5df-46cf-a065-7ad89747cb22[Date] | many:one | oneDirection | Sí | datePartOnly |
| 4ab1dd97-3443-5213-84c7-dc00383b5830 | LinkTable[Fecha] | Calendario[Fecha] | many:one | oneDirection | Sí | — |
| aa375254-037f-4503-a7aa-8d8066739384 | FacturadosNoEntregadosVN_VO[FechaDeCorte] | LocalDateTable_7713ebb4-2adf-4e60-a978-a98a05e700ad[Date] | many:one | oneDirection | Sí | datePartOnly |
| 05ab4cff-9fd3-4271-bed1-e46270754e02 | FacturadosNoEntregadosVN_VO[FechaFacturaPrincipal] | LocalDateTable_1a6f0714-28d6-48cf-a1f7-08e767e2d422[Date] | many:one | oneDirection | Sí | datePartOnly |
| 24c1c6aa-cf6b-4811-8217-b96cef939785 | FacturadosNoEntregadosVN_VO[FechaVenta] | LocalDateTable_67b2e102-bfb4-49a1-85ff-61fba9d9d389[Date] | many:one | oneDirection | Sí | datePartOnly |
| 0fa4ac41-34c2-4648-b77f-1052ec5b7e2a | FacturadosNoEntregadosVN_VO[FechaEntregaCliente] | LocalDateTable_4da35f37-b556-4017-adb3-82fd633cb2d4[Date] | many:one | oneDirection | Sí | datePartOnly |
| 1669474f-8fc0-4a72-8245-04b6db4818c8 | FacturadosNoEntregadosVN_VO[Fecha nueva] | LocalDateTable_f1c833da-827f-486c-b595-4623a7dd3eac[Date] | many:one | oneDirection | Sí | datePartOnly |
| 236bb271-fc40-4618-ab24-f4dc416adc67 | FacturadosNoEntregadosVN_VO[Inicio De Mes] | LocalDateTable_ea517c7a-50b7-48bc-9421-fc41f51f92bd[Date] | many:one | oneDirection | Sí | datePartOnly |
| 2607fa37-2663-4447-a3e3-08a01ac635a1 | runt_final[#Fecha] | LocalDateTable_bac0e2b5-91dd-4334-9173-92ef06c1a6fc[Date] | many:one | oneDirection | Sí | datePartOnly |
| 6d3bedb5-078f-4a1f-b7f3-8199a6cfd18d | Inventarios_VN[FechaDeCorte] | LocalDateTable_951461f7-24e2-4270-88ab-5e76994dd265[Date] | many:one | oneDirection | Sí | datePartOnly |
| 3278f41f-80f4-4c5b-a66a-f59cbdcbf0e5 | Inventarios_VN[FechaFactura] | LocalDateTable_c719db26-a888-463b-ac8f-b42854648c6b[Date] | many:one | oneDirection | Sí | datePartOnly |
| 222b87c6-6b12-42d6-be1f-d6f9385a5c98 | Inventarios_VN[Fecha] | LocalDateTable_a877fcdc-95cd-4948-b112-1b892e631a9d[Date] | many:one | oneDirection | Sí | datePartOnly |
| 0595c8ac-5b28-44ea-995d-8d218d407eb8 | Inventario VO[FechaDeCorte] | LocalDateTable_59b1ab63-a0e5-44fa-9eb7-70a253611d62[Date] | many:one | oneDirection | Sí | datePartOnly |
| 336db866-e8e6-45f1-b579-74d3724b778d | Inventario VO[FechaFactura] | LocalDateTable_0bd017bb-958b-437d-a4e4-f1d8181af785[Date] | many:one | oneDirection | Sí | datePartOnly |
| 89544382-5a3a-44f8-ba7e-b7dccb1f2968 | CustodioCompras[FechaAsiento] | LocalDateTable_f16a6e6f-bb75-4c23-8207-9ffe5540fd9d[Date] | many:one | oneDirection | Sí | datePartOnly |
| 8f6ba89c-98dd-45dc-b83a-b6a002fbd903 | CustodioCompras[fechadecorte] | LocalDateTable_8866e266-07ef-4ea1-a59a-9b59a89873b4[Date] | many:one | oneDirection | Sí | datePartOnly |
| 4dddee4d-d9df-4510-be66-e61fa865ef9c | CustodioCompras[FechaAlta] | LocalDateTable_504fdba9-182a-48ff-83b2-01fe8d3d91aa[Date] | many:one | oneDirection | Sí | datePartOnly |
| 853391b7-6232-46b1-9d2f-15cb10cbc8cf | CustodioCompras[Inicio de Mes] | LocalDateTable_aaa88875-d2ac-4fc2-a385-a65ebcc25743[Date] | many:one | oneDirection | Sí | datePartOnly |
| 84c7d097-b147-4b12-bcae-534cc780b21b | spiga_Compras_SEL_StockVO[FechaDeCorte] | LocalDateTable_a879bf02-d46e-42c0-ad14-ca4fffe9b177[Date] | many:one | oneDirection | Sí | datePartOnly |
| 7d065162-0836-40ce-912a-84fd4fb48315 | spiga_Compras_SEL_StockVO[FechaAlta] | LocalDateTable_f91e47a0-6ec9-4757-8b8c-194a67c9ebb7[Date] | many:one | oneDirection | Sí | datePartOnly |
| 216700a9-6d2d-410a-99d3-82ad16eceb92 | spiga_Compras_SEL_StockVO[FechaRecepcion] | LocalDateTable_941c151a-9d7f-484f-b6bd-680e798f1d35[Date] | many:one | oneDirection | Sí | datePartOnly |
| ffbd0890-2eb2-45a3-8059-9aaa855a93b1 | spiga_Compras_SEL_StockVO[Inicio de mes] | LocalDateTable_3b334399-f423-4340-963f-b627defa1ebf[Date] | many:one | oneDirection | Sí | datePartOnly |
| 5e7e6c4e-bad9-432f-b6a0-2786a560c7a5 | VO[FECHA] | LocalDateTable_71f2c9a5-7e05-4f6c-a48f-c1f2c23a8cfd[Date] | many:one | oneDirection | Sí | datePartOnly |
| cd2f2243-d22b-4cd9-a772-bbe414ccbd5a | VO[FECHA FINAL] | LocalDateTable_e27c67c8-303b-4b92-a7df-0540b05cd583[Date] | many:one | oneDirection | Sí | datePartOnly |
| d9452b74-8622-11b2-4bc0-9a4e5b330d7f | entregas_totales[Llave] | LinkTable[Llave] | many:one | oneDirection | Sí | — |
| 813a155e-c86c-9aaa-7f71-734f84d9143a | FacturadosNoEntregadosVN_VO[Llave] | LinkTable[Llave] | many:one | oneDirection | Sí | — |
| 05b5cee9-ca4d-45a4-100f-2ef47ec68204 | Inventarios_VN[Llave] | LinkTable[Llave] | many:one | oneDirection | Sí | — |
| 90e03cd8-d472-7459-ac4b-bd0b6ea9a2b7 | Inventario VO[Llave] | LinkTable[Llave] | many:one | oneDirection | Sí | — |
| 066c9036-087b-8a7c-b63a-109ddf1d933d | CustodioCompras[Llave] | LinkTable[Llave] | many:one | oneDirection | Sí | — |
| cc10b96d-3d35-ee53-9eb7-9010f73bc2af | spiga_Compras_SEL_StockVO[Llave] | LinkTable[Llave] | many:one | oneDirection | Sí | — |
| 1f2d95a4-9056-57cd-0cf2-7e20d044170c | runt_final[Llave] | LinkTable[Llave] | many:one | oneDirection | Sí | — |
| e3fd18e5-c449-a4e6-ffb0-bded52ac70e4 | VO[Llave] | LinkTable[Llave] | many:one | oneDirection | Sí | — |
| 20cdfefb-01ad-48b7-bbd5-8c3817ab5276 | Stock_VO[FechaDeCorte] | LocalDateTable_8ca04138-3e89-48ea-a942-22f3410aeb84[Date] | many:one | oneDirection | Sí | datePartOnly |
| AutoDetected_99f68a6c-26fb-4779-a67a-245696357c2f | FacturadosNoEntregadosVN_VO[VIN] | Stock_VO[VIN] | many:one | oneDirection | Sí | — |
| AutoDetected_a49ab0e4-2a86-4c18-a432-b88dd85b04ea | spiga_Compras_SEL_StockVO[vin] | Stock_VO[VIN] | many:one | bothDirections | Sí | — |
| 53d84217-8eb4-4464-b5cb-9f2b28b69fd7 | Inventario VO[Fecha] | LocalDateTable_6782c623-dedf-4a0d-a43e-56e8ba3d48df[Date] | many:one | oneDirection | Sí | datePartOnly |
| 6bbeca39-9f38-29b4-36a9-b3b432b48547 | entregas_totales[Llave Tercero] | Tercero[Llave] | many:one | bothDirections | Sí | — |
| 08871157-4578-e1f8-57c6-4c40f006a2cb | FacturadosNoEntregadosVN_VO[Llave Tercero] | Tercero[Llave] | many:one | oneDirection | No | — |

## 5.3 Jerarquías y ordenamiento

_Sin registros._

Ordenamiento (`sortByColumn`): Calendario[Mes nombre] por Mes; Calendario[Día Semana] por '# Día Semana'; Calendario[# Día - Día Semana] por Día; entregas_totales[Rango Valor #] por 'Orden Rango Valor'; Tercero[Recurrencia] por 'Orden Recurrencia' Las 33 tablas automáticas tienen su jerarquía de fechas propia.

## 5.4 Propiedades del modelo

| Propiedad | Valor |
|---|---|
| culture | es-CO |
| defaultPowerBIDataSourceVersion | powerBI_V3 |
| sourceQueryCulture | es-CO |
| dataAccessOptions.legacyRedirects | Sí |
| dataAccessOptions.returnErrorValuesAsNull | Sí |
| compatibilityLevel | 1606 |

## 5.5 Seguridad

| Rol | Permiso | Tabla | Expresión RLS |
|---|---|---|---|
| Todo | read | — | Sin reglas RLS |

# 6. Columnas

Clases de dependencia (CAT-03): V visuales · F filtros y segmentaciones · D DAX · M relaciones, jerarquías y ordenamiento · PQ pasos de Power Query · BK bookmarks · SQL consulta nativa · SEC seguridad.
Valor de cada celda (CAT-04): número = referencias encontradas · `0` = no encontrada en el alcance revisado · `NA` = no aplica · `NV` = no verificable · `P` = pendiente. El detalle de cada referencia está en su sección de origen (V → 9, F → 11, D → 6.1 expresiones y 7, M → 5, BK → 12).

## 6.1 Matriz A — columnas por tabla

### _Medidas (1 columnas)

Evidencia: `GC - Usados.SemanticModel/definition/tables/_Medidas.tmdl`.

| column_id | Columna | Nombre en origen | Tipo | Clase | Visibilidad | V | F | D | M | PQ | BK | SQL | SEC | Estado de uso | Nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 21dd5d4d-6183-4fd0-ac6b-d6922513216c | Columna1 | Columna1 | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |

### buybags_view (2 columnas)

Evidencia: `GC - Usados.SemanticModel/definition/tables/buybags_view.tmdl`.

| column_id | Columna | Nombre en origen | Tipo | Clase | Visibilidad | V | F | D | M | PQ | BK | SQL | SEC | Estado de uso | Nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 00ec3e14-e0a4-4f69-adb3-6e22021dd5cf | plate | plate | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | Uso desconocido | Solo la referencian objetos DAX sin consumo: Standar |
| 7353cc48-6073-4eb8-8a18-677ece715409 | standard | standard | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | Uso desconocido | Solo la referencian objetos DAX sin consumo: Standar |

### Calendario (9 columnas)

Evidencia: `GC - Usados.SemanticModel/definition/tables/Calendario.tmdl`.

| column_id | Columna | Nombre en origen | Tipo | Clase | Visibilidad | V | F | D | M | PQ | BK | SQL | SEC | Estado de uso | Nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 922026f1-c663-4124-849c-7d75f3b33795 | Fecha | — | — | Origen | Visible | 0 | 0 | 9 | 2 | NA | 0 | NA | 0 | En uso | Uso indirecto vía # Día Semana, Año, Día, Día Semana, Fecha Max Actual, Fecha Max Anterior, Mes |
| 65d40740-4f8a-4c99-944d-954f33c92d06 | Día | — | — | Calculada DAX | Visible | 0 | 0 | 1 | 1 | NA | 0 | NA | 0 | En uso | Uso indirecto vía # Día - Día Semana |
| b42b3fd8-983a-4585-8534-8cf6bc650c4c | Día habil | — | — | Calculada DAX | Visible | 0 | 0 | 0 | 0 | NA | 0 | NA | 0 | Sin uso interno identificado | — |
| 6f587159-44ec-4755-bd99-977aa1bdbe75 | Mes | — | — | Calculada DAX | Visible | 0 | 0 | 1 | 1 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Mes nombre |
| f61b725a-0d1d-4251-982a-2bb16d524781 | Mes nombre | — | — | Calculada DAX | Visible | 12 | 9 | 0 | 0 | NA | 10 | NA | 0 | En uso | — |
| a2327e2e-0fb3-4491-af64-a228b96afd65 | Año | — | — | Calculada DAX | Visible | 12 | 28 | 0 | 0 | NA | 10 | NA | 0 | En uso | — |
| f8add281-e53c-4eb3-908a-e44d61b05776 | Día Semana | — | — | Calculada DAX | Visible | 7 | 0 | 1 | 0 | NA | 10 | NA | 0 | En uso | — |
| 40e161a0-59ae-40ed-9f94-cd0319798fb4 | # Día Semana | — | — | Calculada DAX | Visible | 0 | 0 | 0 | 1 | NA | 0 | NA | 0 | Uso técnico | — |
| 1dc1751a-fa69-4b8b-b700-b37a6d0208a1 | # Día - Día Semana | — | — | Calculada DAX | Visible | 0 | 9 | 0 | 0 | NA | 10 | NA | 0 | En uso | — |

Expresión de la tabla calculada Calendario (partición `Calendario`):

```dax
CALENDAR(MIN(LinkTable[Fecha]),MAX(LinkTable[Fecha]))
```

Expresiones de columnas calculadas de Calendario:

```dax
-- Día
DAY(Calendario[Fecha])

-- Día habil
WEEKDAY(Calendario[Fecha],2)

-- Mes
MONTH(Calendario[Fecha])

-- Mes nombre
SWITCH(TRUE(),
Calendario[Mes]=1,"Enero",
Calendario[Mes]=2,"Febrero",
Calendario[Mes]=3,"Marzo",
Calendario[Mes]=4,"Abril",
Calendario[Mes]=5,"Mayo",
Calendario[Mes]=6,"Junio",
Calendario[Mes]=7,"Julio",
Calendario[Mes]=8,"Agosto",
Calendario[Mes]=9,"Septiembre",
Calendario[Mes]=10,"Octubre",
Calendario[Mes]=11,"Noviembre",
Calendario[Mes]=12,"Diciembre")

-- Año
YEAR(Calendario[Fecha])

-- Día Semana
UPPER(LEFT(FORMAT([Fecha], "dddd"), 1)) & LOWER(MID(FORMAT([Fecha], "dddd"), 2, LEN(FORMAT([Fecha], "dddd"))))

-- # Día Semana
WEEKDAY([Fecha],2)

-- # Día - Día Semana
[Día]&" - "&[Día Semana]
```

### CustodioCompras (22 columnas)

Evidencia: `GC - Usados.SemanticModel/definition/tables/CustodioCompras.tmdl`.

| column_id | Columna | Nombre en origen | Tipo | Clase | Visibilidad | V | F | D | M | PQ | BK | SQL | SEC | Estado de uso | Nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 94e19fd5-5953-4ce9-8c95-c936ea92edfb | FechaAsiento | FechaAsiento | dateTime | Origen | Visible | 0 | 0 | 1 | 1 | 0 | 0 | NA | 0 | Uso técnico | — |
| d1c05705-3af6-4094-96c3-4ad50bcb0f74 | fechadecorte | fechadecorte | dateTime | Origen | Visible | 0 | 0 | 1 | 1 | 0 | 0 | NA | 0 | Uso técnico | — |
| 1acc7e39-4504-4cfc-a057-4d01d756baf5 | FechaAlta | FechaAlta | dateTime | Origen | Visible | 0 | 0 | 1 | 1 | 0 | 0 | NA | 0 | Uso técnico | — |
| a868af2a-d1cc-40db-bcd2-ecf853c56e8e | IdEmpresas | IdEmpresas | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 2c7f70af-ab4f-48ff-8e09-ca16b06d6448 | IdSecciones | IdSecciones | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 4706e413-0bfa-4669-9696-723251bd001b | nombreempresa | nombreempresa | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| ce07a232-68f5-4945-b8ea-32ee666b2672 | IdCentros | IdCentros | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 1d3640ed-b2e7-4238-9578-3835aa370233 | NombreCentro | NombreCentro | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| a2b6aecf-bdfe-4dc5-a6b0-97b06c797898 | IdMarcas | IdMarcas | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 795a9a21-7dde-4583-b796-f504c6314fb0 | NombreMarca | NombreMarca | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| 336b9814-1d81-4d06-aa2e-ee98993d57a7 | IdGamas | IdGamas | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| c84da02e-8270-4be8-ae0e-11a959a10535 | NombreGama | NombreGama | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| 04097a52-47ac-43a9-98a9-56f86a2e1d8b | NombreModelo | NombreModelo | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| b2ec93ec-a08c-4256-8110-bc0734d76448 | CodModelo | CodModelo | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| c252c370-92f4-40b9-bdef-0f3cf1e77b7c | vin | vin | string | Origen | Visible | 0 | 0 | 2 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía #_InventarioCustodioCompras, #_InventarioReserva |
| e031df29-5bf8-4a84-9bbb-14ad05d472b6 | PrecioCompra | PrecioCompra | double | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 3db6dd72-bc1a-4891-b098-375f7cc49590 | PrecioVenta | PrecioVenta | double | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| a6260050-6da2-4e44-9e2d-593870f6dc27 | DescripcionEstadoCompra | DescripcionEstadoCompra | string | Origen | Visible | 0 | 0 | 2 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía #_InventarioCustodioCompras, #_InventarioReserva |
| a25622ff-2246-49ab-a3d9-46defe973ac7 | ConteoCustodio | ConteoCustodio | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| de39268c-125f-4b39-8e76-5766b6ebaa74 | CaseUnidadNegocio | CaseUnidadNegocio | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| b78a4c65-71da-4c5c-9391-868580bce4fd | Inicio de Mes | fechadecorte - Copia | dateTime | Origen | Visible | 0 | 0 | 2 | 1 | 1 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| 5ea2cb87-3228-4532-bfb4-650d7ebf07c9 | Llave | — | — | Calculada DAX | Visible | 0 | 0 | 0 | 1 | NA | 0 | NA | 0 | Uso técnico | — |

Expresiones de columnas calculadas de CustodioCompras:

```dax
-- Llave
DATE(YEAR([Inicio de Mes]),MONTH([Inicio de Mes]),DAY([Inicio de Mes]))&"|Nuevos|"&[NombreMarca]&"|"&[NombreGama]&"|"&[NombreCentro]&"|N/A|N/A|N/A"
```

### entregas_totales (60 columnas)

Evidencia: `GC - Usados.SemanticModel/definition/tables/entregas_totales.tmdl`.

| column_id | Columna | Nombre en origen | Tipo | Clase | Visibilidad | V | F | D | M | PQ | BK | SQL | SEC | Estado de uso | Nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e190551c-de4d-4a2d-aa26-7267841863e5 | fechadecorte | fechadecorte | dateTime | Origen | Visible | 0 | 0 | 1 | 1 | 0 | 0 | NA | 0 | Uso técnico | — |
| 9155acce-cff9-4ab0-90b1-dbeb2a40635a | idempresas | idempresas | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 1 | 0 | NA | 0 | Uso técnico | — |
| d29c72d1-3e0f-4610-8607-bd2c5d558e11 | año | año | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 37d2fecf-3f65-4869-884f-c242c3183909 | codigoempresa | codigoempresa | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| e4d76129-8663-4158-89c9-6577fa0076bb | empresa | empresa | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| ac249ecf-0b2c-497e-82cb-5e869b335b62 | codigocentro | codigocentro | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 5d36c97f-d65b-4c35-8dc9-ca29f1c18117 | centro | centro | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| a53fca1a-4721-4e84-b9be-e166b1e23583 | codigoseccion | codigoseccion | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| c454a84b-5f38-4ec3-a085-4d79a7ab38c6 | seccion | seccion | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 603ebea8-d71b-4ee0-b0c8-ab94e2620a38 | codigomarca | codigomarca | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| f27dbc41-a361-4e9c-a617-933b3dc500e4 | marca | marca | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| 221cf880-3e51-4948-9442-078ae448132b | codigogama | codigogama | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 15dab3d2-8572-4cda-8e0a-617b70840586 | gama | gama | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| bfbe1afa-b0b2-4f6e-9a33-2fb32554d72c | codigomodelo | codigomodelo | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| f93bc4e9-5025-4172-9d74-84d86b803c7f | añomodelo | añomodelo | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 3a838491-cb95-44fc-8e0e-7fe5a1dd2bdc | modelo | modelo | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 38d07781-f72e-466d-ae3a-0aaf3af00c93 | cedulavendedor | cedulavendedor | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 7799a641-85f2-4623-8aaf-45385d381029 | nombrevendedor | nombrevendedor | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| fba0fe8f-da66-4fc7-bf40-da52c2b3b2a4 | nit | nit | string | Origen | Visible | 0 | 0 | 2 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave Tercero |
| b86761a5-cdda-4952-8abd-d55787bbba44 | nombretercero | nombretercero | string | Origen | Visible | 0 | 0 | 2 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave Tercero |
| 1dc3562f-d92f-4dc6-996b-86ca7811d6de | cantidad | cantidad | int64 | Origen | Visible | 0 | 0 | 2 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía #_Entregas, Entregas |
| 6329f0e8-580c-4661-96cc-0f8ebf280276 | valor | valor | double | Origen | Visible | 0 | 0 | 2 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Rango Valor |
| ba779d68-ac46-4828-8b7e-8994a87098ed | tipo | tipo | string | Origen | Visible | 0 | 0 | 2 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| a96d352a-28ed-456b-8208-2c5dd236c7e4 | fechaentregacliente | fechaentregacliente | dateTime | Origen | Visible | 0 | 0 | 5 | 1 | 1 | 0 | NA | 0 | En uso | Uso indirecto vía Días Entre Visitas, Llave, Visitas, Última Visita a Hoy |
| 10b2fdf6-ec15-4e12-b80d-7dc82b747aaf | fechafactura | fechafactura | dateTime | Origen | Visible | 0 | 0 | 1 | 1 | 0 | 0 | NA | 0 | Uso técnico | — |
| fdb59088-b21b-4489-b04b-c2201b663415 | fechamod | fechamod | dateTime | Origen | Visible | 0 | 0 | 1 | 1 | 0 | 0 | NA | 0 | Uso técnico | — |
| 31e04e29-e580-4920-942f-a2b2373c6508 | VIN | vin | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 1041b6d4-34c2-47fd-8e52-915768ef59a4 | entrega | entrega | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| e7843a96-4de6-48a4-8521-ae3b0b89bb67 | placa | placa | string | Origen | Visible | 0 | 0 | 2 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Tipo_de_Compra |
| 726ba12b-e6ac-487f-bc6f-bfd6fa8eb6c1 | fechamatriculacion | fechamatriculacion | dateTime | Origen | Visible | 0 | 0 | 1 | 1 | 0 | 0 | NA | 0 | Uso técnico | — |
| 89fae8dd-daa8-4281-981d-76f51e13cf03 | combustible | combustible | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| e6ecd79b-21a7-4d60-8028-cc4fff7d2f36 | procedencia | procedencia | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 540ffdcc-471c-43a5-a967-39229be5e119 | procedenciadetalle | procedenciadetalle | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| bb837eca-430b-40ca-bfb4-f5b3bff1493f | tipooportunidad | tipooportunidad | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 9ef73bef-f3ba-4d1c-abc2-1fce89a3e9c3 | correo | correo | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 8b38c7ea-81d0-472b-9a95-4f04298078dd | telefono | telefono | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 58aeb12a-b9e6-4dd6-bc0e-b8f11ee20522 | codunidadnegocio | codunidadnegocio | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 471a2b8d-9613-4d71-b69e-0e673e75c804 | nombreunidadnegocio | nombreunidadnegocio | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | Uso desconocido | Solo la referencian objetos DAX sin consumo: Tipo F |
| 4d8fbd39-4cfb-432a-9df4-987c84241731 | tipocliente | tipocliente | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| b21428bb-a57d-4c05-b75b-8c306b911a73 | nombrevendedorhomologado | nombrevendedorhomologado | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 1939faa8-a632-4370-9baa-c35e30cb7399 | clase | clase | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 4e70a09a-fbb9-46eb-a07a-737ee5bd5eda | color | color | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 0e23e4a7-cf75-4df0-ab12-74229ace429a | esultimamodificacion | esultimamodificacion | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 1 | 0 | NA | 0 | Uso técnico | — |
| a363a81f-cd09-4f01-bb9a-f659620bc7ab | emailvendedor | emailvendedor | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| d92f6457-3b65-4ade-99ef-2afb57e4fef8 | tipoventa_vista | tipoventa_vista | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| f8a0a5ba-29ef-4318-a6f4-8f641a8cb3ca | rowhash | rowhash | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| bd1c5f87-0668-4a92-9f8c-a2b49d61ba62 | extractionid | extractionid | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| fe921f37-313b-448d-bc96-a77ea57a7bc6 | ECS | ECS | string | Origen | Visible | 0 | 0 | 0 | 0 | 1 | 0 | NA | 0 | Uso técnico | — |
| 9f98a02c-aba2-418c-8f98-c0f1f1c67069 | Inicio del mes | fechaentregacliente - Copia | dateTime | Origen | Visible | 0 | 0 | 1 | 1 | 0 | 0 | NA | 0 | Uso técnico | — |
| 1ea2c9a1-5145-435d-9c8e-ccbd4d3e9509 | Llave | — | — | Calculada DAX | Visible | 0 | 0 | 0 | 1 | NA | 0 | NA | 0 | Uso técnico | — |
| 3d814262-1ce9-40d2-b95f-542d5346c3cb | vw_UnidadDeNegocio (2).NombreUnidadNegocio | vw_UnidadDeNegocio (2).NombreUnidadNegocio | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| c295b08c-d845-47f7-babd-37caa175cfe3 | CaseUnidadNegocio | vw_UnidadDeNegocio (2).Permisos_Marcas | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 608e6b2d-7774-44a6-ae60-a669e2dda534 | Genero | — | — | Calculada DAX | Visible | 0 | 0 | 0 | 0 | NA | 0 | NA | 0 | Sin uso interno identificado | — |
| 8b739293-19cc-4e1f-88fd-66193bd32059 | Llave Tercero | — | — | Calculada DAX | Visible | 0 | 0 | 1 | 1 | NA | 0 | NA | 0 | En uso | Uso indirecto vía #_Clientes |
| 7b347a84-feb1-4ec7-8cb9-a0b9e7349636 | Rango Valor | — | — | Calculada DAX | Visible | 0 | 0 | 2 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Orden Rango Valor, Rango Valor # |
| f7468b64-3733-4b0d-9676-617f2ea01924 | Rango Valor # | — | — | Calculada DAX | Visible | 2 | 4 | 0 | 0 | NA | 4 | NA | 0 | En uso | — |
| 491c4120-71e8-4bde-8214-a1995f57a4e4 | Orden Rango Valor | — | — | Calculada DAX | Visible | 0 | 0 | 0 | 1 | NA | 0 | NA | 0 | Uso técnico | — |
| 9a604c15-6e6d-4f47-85f9-0efc8fd20f6e | Tipo F | — | — | Calculada DAX | Visible | 0 | 0 | 0 | 0 | NA | 0 | NA | 0 | Sin uso interno identificado | — |
| d9b47745-4e76-4b12-9972-7bd7629b15e2 | Tipo_de_Compra | — | — | Calculada DAX | Visible | 2 | 0 | 0 | 0 | NA | 2 | NA | 0 | En uso | — |
| 326ca2ce-f9cf-4227-8f94-18338c79584a | Standar | — | — | Calculada DAX | Visible | 0 | 0 | 0 | 0 | NA | 0 | NA | 0 | Sin uso interno identificado | — |

Expresiones de columnas calculadas de entregas_totales:

```dax
-- Llave
DATE(YEAR([fechaentregacliente]),MONTH([fechaentregacliente]),DAY([fechaentregacliente]))&"|"&[tipo]&"|"&[marca]&"|"&[gama]&"|"&[centro]&"|"&[combustible]&"|N/A|N/A"

-- Genero
var Genero =COALESCE(
    LOOKUPVALUE(Terceros[Genero],Terceros[NifCif],'entregas_totales'[nit]),
If([nombretercero]<>BLANK(),CALCULATE(MAX(Terceros[Genero]),FILTER(Terceros,UPPER(Terceros[Combinada])=UPPER('entregas_totales'[nombretercero])))),
CALCULATE(MAX(Terceros[Genero]),FILTER(Terceros,Terceros[PkTerceros]='entregas_totales'[nit])),
"N/A")
RETURN IF(Genero = "H"||Genero = "M"||Genero = "F",Genero,"N/A")

-- Llave Tercero
[Nit]&"|"&[nombretercero]

-- Rango Valor
ROUND(DIVIDE(ABS([valor]),20000000),0)

-- Rango Valor #
IF(
    ISBLANK([Rango Valor]), "N/A",
    IF(
        [Rango Valor] = 0, "Menos de 20'000.000",
        IF(
            [Rango Valor] >= 10, "Más de 200'000.000",
            IF(
                [Rango Valor] > 0 && [Rango Valor] < 10,
                "Entre " & FORMAT([Rango Valor] * 20000, "#'000.000", "es-CO") &
                " y " & FORMAT(([Rango Valor] + 1) * 20000, "#'000.000", "es-CO")
            )
        )
    )
)

-- Orden Rango Valor
IF(
    ISBLANK([Rango Valor]), BLANK(),
    IF(
            [Rango Valor] >= 10, 10,
    IF(
        [Rango Valor] >= 0 && [Rango Valor] < 10,[Rango Valor]

        )
    )
)

-- Tipo F
IF([tipo]="Nuevos",[tipo],IF([tipo]="Usados"&&[nombreunidadnegocio]="USADOS",[tipo],IF([tipo]="Usados"&&[nombreunidadnegocio]<>"USADOS","Demo")))

-- Tipo_de_Compra
COALESCE(IF([placa]<>BLANK(),LOOKUPVALUE(license_plates_view[tipo_de_compra],'license_plates_view'[placa],entregas_totales[placa])),"N/A")

-- Standar
IF([placa]<>BLANK(),LOOKUPVALUE(buybags_view[standard],'buybags_view'[plate],entregas_totales[placa]))
```

### FacturadosNoEntregadosVN_VO (35 columnas)

Evidencia: `GC - Usados.SemanticModel/definition/tables/FacturadosNoEntregadosVN_VO.tmdl`.

| column_id | Columna | Nombre en origen | Tipo | Clase | Visibilidad | V | F | D | M | PQ | BK | SQL | SEC | Estado de uso | Nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e3a1bb91-ed32-47dc-b91f-de8f36346d21 | IdEmpresas | IdEmpresas | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | Sin uso interno identificado | — |
| d9244c9b-9b21-4f37-ba62-fd5d4da81249 | NombreEmpresa | NombreEmpresa | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | Sin uso interno identificado | — |
| fff76a3a-2694-47f6-9a4c-7d1acd814bf4 | IdCentros | IdCentros | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | En uso | Uso indirecto vía ID centro nuevo |
| a74b3972-ed59-475d-9049-3d34145e2c4b | NombreCentro | NombreCentro | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | En uso | Uso indirecto vía Llave |
| d52f075a-d4fb-4ecd-beea-780de54b3f3e | NombreMarca | NombreMarca | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | En uso | Uso indirecto vía Llave |
| 409341d3-5748-431b-b9c4-a5ba38f5bc74 | IdGamas | IdGamas | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | Sin uso interno identificado | — |
| 45386c4a-5903-436b-9727-d37f52fa4409 | NombreGama | NombreGama | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | En uso | Uso indirecto vía Llave |
| afc4b941-5cf8-44ba-9583-f27564830a70 | FechaDeCorte | FechaDeCorte | dateTime | Origen | Visible | 0 | 0 | 1 | 1 | 2 | 0 | 1 | 0 | Uso técnico | — |
| 9e877cb4-34d2-467c-af51-5223344c034d | FechaFacturaPrincipal | FechaFacturaPrincipal | dateTime | Origen | Visible | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | Uso técnico | — |
| 1237f41c-4891-4071-b26b-66c4bcfb4f9c | FechaVenta | FechaVenta | dateTime | Origen | Visible | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | Uso técnico | — |
| 4d2fbb59-2246-4d25-903e-1755ae96e4f3 | DescripcionCompraEstados | DescripcionCompraEstados | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | Sin uso interno identificado | — |
| a09b821e-179c-405a-ac7f-f10dd0e6e349 | DescripcionCompraTipos | DescripcionCompraTipos | string | Origen | Visible | 0 | 0 | 3 | 0 | 0 | 0 | 1 | 0 | En uso | Uso indirecto vía ID centro nuevo, Si y No Consignación, vin Consignación |
| 15b930b3-ace4-4c6d-a4cb-25b637d65841 | NifCifPrincipal | NifCifPrincipal | string | Origen | Visible | 0 | 0 | 2 | 0 | 0 | 0 | 1 | 0 | En uso | Uso indirecto vía Genero, Llave Tercero |
| 28b5b948-b885-44e0-a0b6-c6172b979583 | NombreTerceroPrincipal | NombreTerceroPrincipal | string | Origen | Visible | 0 | 0 | 2 | 0 | 0 | 0 | 1 | 0 | En uso | Uso indirecto vía Genero, Llave Tercero |
| a52a9715-9ec2-4379-a27e-425b7ef4fc6a | NifCifVendedor | NifCifVendedor | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | Sin uso interno identificado | — |
| 34b6bd7c-3921-46a9-a287-7247d81c1e55 | NombreVendedor | NombreVendedor | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | Sin uso interno identificado | — |
| 8c9972a6-b0bd-4626-8267-158186196a2d | VIN | VIN | string | Origen | Visible | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | En uso | Uso indirecto vía vin Consignación |
| 0bbb7675-0652-4a79-9882-2b5113b31c5e | tabla | tabla | string | Origen | Visible | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | En uso | Uso indirecto vía Tipo |
| d80475ba-b1a7-48e2-9ba9-bed60ebc2a94 | FechaEntregaCliente | FechaEntregaCliente | dateTime | Origen | Visible | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | Uso técnico | — |
| 8c99341f-2885-43c1-859a-af95fac299bf | CaseUnidadNegocio | CaseUnidadNegocio | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | Sin uso interno identificado | — |
| c69c8d5a-a6a7-419e-ae96-349026327751 | TotalVenta | TotalVenta | double | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | Sin uso interno identificado | — |
| 1a34f55f-2679-4e87-8a68-fb5206d1476b | NombreModelo | NombreModelo | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | Sin uso interno identificado | — |
| c0ee659a-e551-471b-a0a4-1cc73c4255df | estadoentrega | estadoentrega | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | Sin uso interno identificado | — |
| 4883536d-6553-492a-b952-66c478db34ed | Omitir | Omitir | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Sin uso interno identificado | — |
| e9ad9a4c-217a-44c1-8f8a-0702d126a00b | Cantidad | Cantidad | int64 | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | En uso | Uso indirecto vía #_FacturadosNoEntregados |
| 3d11d317-1481-4edd-9848-4424a118ca9e | Tabla 2 | Tabla | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | Sin uso interno identificado | — |
| e85a4e38-f521-41fa-a4d4-62d4c662ceba | Fecha nueva | Personalizado | dateTime | Origen | Visible | 0 | 0 | 2 | 1 | 2 | 0 | 0 | 0 | En uso | Uso indirecto vía Llave |
| dd1f7a6a-ebdc-4781-8c1c-5e472a7bd8a4 | Inicio De Mes | Fecha nueva - Copia | dateTime | Origen | Visible | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | Uso técnico | — |
| 97f73119-3892-43d3-8ced-db62bddbd62b | Llave | — | — | Calculada DAX | Visible | 0 | 0 | 0 | 1 | NA | 0 | NA | 0 | Uso técnico | — |
| dc2bdf2b-959f-418d-9383-3da7bd37a0dd | Tipo | — | — | Calculada DAX | Visible | 0 | 0 | 1 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| f2bbdc90-76a0-4f58-822b-82bf4731101d | vin Consignación | — | — | Calculada DAX | Visible | 0 | 0 | 1 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía #_FacturadosNoEntregados |
| 5b6e4361-7324-4af6-af2b-be9e230f7ff2 | Si y No Consignación | — | — | Calculada DAX | Visible | 0 | 0 | 1 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía vin Consignación |
| f78533b5-1f5e-4944-997d-16bbce9be3d2 | ID centro nuevo | — | — | Calculada DAX | Visible | 0 | 0 | 1 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Si y No Consignación |
| 50537990-214d-4243-947b-f211e2e04b69 | Genero | — | — | Calculada DAX | Visible | 0 | 0 | 1 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Llave Tercero |
| 23488a88-f03d-44ae-b90d-98fa1b93142c | Llave Tercero | — | — | Calculada DAX | Visible | 0 | 0 | 0 | 1 | NA | 0 | NA | 0 | Uso técnico | — |

Expresiones de columnas calculadas de FacturadosNoEntregadosVN_VO:

```dax
-- Llave
DATE(YEAR([Fecha nueva]),MONTH([Fecha nueva]),DAY([Fecha nueva]))&"|"&[tipo]&"|"&[NombreMarca]&"|"&[NombreGama]&"|"&[NombreCentro]&"|N/A|N/A|N/A"

-- Tipo
if(FacturadosNoEntregadosVN_VO[tabla]="VN","Nuevos","Usados")

-- vin Consignación
var _1 = IF(LEFT(FacturadosNoEntregadosVN_VO[DescripcionCompraTipos],8)="Consigna",FacturadosNoEntregadosVN_VO[vin],BLANK())
RETURN IF(LEFT(FacturadosNoEntregadosVN_VO[Si y No Consignación],5)="Consi",FacturadosNoEntregadosVN_VO[vin],_1)

-- Si y No Consignación
var _1 = IF(LEFT(FacturadosNoEntregadosVN_VO[DescripcionCompraTipos],10)="Consignaci","Consignación","Inventario Propio")
var _2 = IF(LEFT(FacturadosNoEntregadosVN_VO[DescripcionCompraTipos],5)="Fuera","Consignación",_1)
RETURN IF(FacturadosNoEntregadosVN_VO[ID centro nuevo]="1234","Consignación",_2)

-- ID centro nuevo
VAR _1 = IF(LEFT(FacturadosNoEntregadosVN_VO[DescripcionCompraTipos],5)="Fuera","1234",FacturadosNoEntregadosVN_VO[IdCentros])
var _2=  IF(LEFT(FacturadosNoEntregadosVN_VO[DescripcionCompraTipos],18)="Consignación Fuera","1234",_1)
return IF(FacturadosNoEntregadosVN_VO[IdCentros]="63","1234",_2)

-- Genero
COALESCE(
    LOOKUPVALUE(Terceros[Genero],Terceros[NifCif],'FacturadosNoEntregadosVN_VO'[NifCifPrincipal]),
If([NombreTerceroPrincipal]<>BLANK(),CALCULATE(MAX(Terceros[Genero]),FILTER(Terceros,Terceros[Combinada]='FacturadosNoEntregadosVN_VO'[NombreTerceroPrincipal]))),
"N/A")

-- Llave Tercero
[NifCifPrincipal]&"|"&[NombreTerceroPrincipal]&"|"&[Genero]
```

### FECHA ACTUALIZACIÓN (1 columnas)

Evidencia: `GC - Usados.SemanticModel/definition/tables/FECHA ACTUALIZACIÓN.tmdl`.

| column_id | Columna | Nombre en origen | Tipo | Clase | Visibilidad | V | F | D | M | PQ | BK | SQL | SEC | Estado de uso | Nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 63db4261-4422-4d4c-906b-2b9a7f7c44ee | Fecha | Column1 | dateTime | Origen | Visible | 9 | 0 | 1 | 1 | 0 | 10 | NA | 0 | En uso | — |

### Inventario VO (29 columnas)

Evidencia: `GC - Usados.SemanticModel/definition/tables/Inventario VO.tmdl`.

| column_id | Columna | Nombre en origen | Tipo | Clase | Visibilidad | V | F | D | M | PQ | BK | SQL | SEC | Estado de uso | Nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a41906d2-66a8-4ef6-89a0-1446e7a3c28c | Ano_Periodo | Ano_Periodo | string | Origen | Visible | 0 | 0 | 0 | 0 | 1 | 0 | NA | 0 | Uso técnico | — |
| 4e0cc493-7357-4058-8fb7-31867f11d625 | Mes_Periodo | Mes_Periodo | string | Origen | Visible | 0 | 0 | 0 | 0 | 1 | 0 | NA | 0 | Uso técnico | — |
| 1fc086f8-4b84-4c27-87d6-a148aa447928 | IdEmpresas | IdEmpresas | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 1 | 0 | NA | 0 | Uso técnico | — |
| 4f80a6e4-fc1d-4db5-8069-8f84b72a2a80 | NombreEmpresa | NombreEmpresa | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 8911bf65-1f25-4ca4-8da0-7702d3acf75a | IdMarcas | IdMarcas | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| b32c5778-c66d-45e3-9f70-79a68605eca8 | IdGamas | IdGamas | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 3b52a43a-d98e-4805-bf32-9bae6caec1e1 | NombreGama | NombreGama | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| 90f71794-1476-4638-a547-340f2ce42827 | Matricula | Matricula | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| e2794078-fd0b-4765-affb-652eb3c89d27 | NombreModelo | NombreModelo | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 42b216d8-b79a-4a45-979f-c180f5b9c5f2 | FechaDeCorte | FechaDeCorte | dateTime | Origen | Visible | 0 | 0 | 2 | 1 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Dias2 |
| 7cbcfd48-b8ea-4e55-89c0-be11d5f6c407 | FechaFactura | FechaFactura | dateTime | Origen | Visible | 0 | 0 | 3 | 1 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Dias2 |
| ab8af154-449c-4835-8ba6-604b88374aa9 | Dias | Dias | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 360f620a-5b3c-420f-b7f8-910a0e0e6ffe | Edad | Edad | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 73b3efd2-8789-4308-a970-6436a0d27c9b | pacto | pacto | int64 | Origen | Visible | 0 | 0 | 3 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía #_InventarioDisponible, #_InventarioPacto, #_InventarioReserva |
| 705d3a9f-aada-48b6-91ef-3ef38fbde34d | Llave | — | — | Calculada DAX | Visible | 0 | 0 | 0 | 1 | NA | 0 | NA | 0 | Uso técnico | — |
| a42e9276-082b-4ad1-9c8d-8a594fe8457f | Dias2 | — | — | Calculada DAX | Visible | 0 | 0 | 2 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía #_InventarioDías |
| 970f7378-9bcc-4784-888e-972baa250d18 | rangos nuevos | — | — | Calculada DAX | Visible | 0 | 0 | 0 | 0 | NA | 0 | NA | 0 | Sin uso interno identificado | — |
| 0dc40e37-3c62-4a13-b4ab-9572aab8b3ca | IdCentros | IdCentros | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| cc049b19-c71d-4e30-b448-4121cf5afd1b | NombreCentro | NombreCentro | string | Origen | Visible | 0 | 0 | 0 | 0 | 1 | 0 | NA | 0 | Uso técnico | — |
| 071cd718-62be-466f-a58d-624abb5f2082 | NombreMarca | NombreMarca | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| 8abb7d66-da40-4948-a3fd-33981a70f22c | NombreCentro_UDN | NombreCentro_UDN | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 77dc3f59-9946-4c1f-a321-7b1a3e112dfd | CodCentro_UDN | CodCentro_UDN | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 9cdf8baf-4115-49a5-9c7e-e40b698dac21 | vin | vin | string | Origen | Visible | 0 | 0 | 2 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía #_InventarioDisponible, #_InventarioReserva |
| 498be1fa-627e-428c-b98f-b29c81eda1d5 | DescripcionCompraEstados | DescripcionCompraEstados | string | Origen | Visible | 0 | 0 | 2 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía #_InventarioDisponible, #_InventarioReserva |
| 3d8ae133-bfab-4088-892d-86d678e6d3d8 | CaseUnidadNegocio | CaseUnidadNegocio | string | Origen | Visible | 0 | 0 | 0 | 0 | 1 | 0 | NA | 0 | Uso técnico | — |
| dbe0717f-2243-4b78-a75c-f1552d5f2458 | UsoDestino | UsoDestino | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía #_InventarioDisponible |
| d96fb1f8-a355-4cf1-9ee9-cd191850d7bb | valorCompra | valorCompra | double | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 55fa5e5a-5072-4e7c-a637-93de9062ccb3 | NuevaUbicacionReserva | NuevaUbicacionReserva | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| b4f5a553-6c70-478a-8349-611996eb2904 | Fecha | Fecha | dateTime | Origen | Visible | 0 | 0 | 2 | 1 | 2 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |

Expresiones de columnas calculadas de Inventario VO:

```dax
-- Llave
DATE(YEAR([Fecha]),MONTH([Fecha]),DAY([Fecha]))&"|Usados|"&[NombreMarca]&"|"&[NombreGama]&"|"&[NuevaUbicacionReserva]&"|N/A|N/A|N/A"

-- Dias2
var _1 = DATEDIFF('Inventario VO'[FechaFactura],'Inventario VO'[FechaDeCorte],DAY)
         var _2 = IF(_1<=30 && 'Inventario VO'[FechaFactura]<>BLANK(),"Tipo A(<30 Días)",
IF(_1>30 && _1<=60,"Tipo B(<60 Días)",
IF(_1>60 && _1<=90,"Tipo C(<90 Días)",
IF(_1>90 && _1<=120,"Tipo D(>90 Días <120 Días)",
IF(_1>120 && _1<=150,"Tipo D(>120 Días <150 Días)",
IF(_1>150,"Tipo B(150 Días)"))))))
RETURN _1

-- rangos nuevos
var _1='Inventario VO'[Dias2]
var _2 = IF(_1>30 && _1<=60,"Tipo B (<60 Días)",
IF(_1<=30 && 'Inventario VO'[FechaFactura]<>BLANK(),"Tipo A (<30 Días)",
IF(_1>60 && _1<=90,"Tipo C (<90 Días)",
IF(_1>90 && _1<=120,"Tipo D (>90 Días <120 Días)",
IF(_1>120 && _1<=150,"Tipo D (>120 Días <150 Días)",
IF(_1>150,"Tipo D (150 Días)"))))))
RETURN _2
```

### Inventarios_VN (25 columnas)

Evidencia: `GC - Usados.SemanticModel/definition/tables/Inventarios_VN.tmdl`.

| column_id | Columna | Nombre en origen | Tipo | Clase | Visibilidad | V | F | D | M | PQ | BK | SQL | SEC | Estado de uso | Nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 43e6c71f-4857-467e-8da7-dc42a8c1c9ce | Ano_Periodo | Ano_Periodo | string | Origen | Visible | 0 | 0 | 0 | 0 | 1 | 0 | NA | 0 | Uso técnico | — |
| c9cf41cc-2b3e-4f3c-bdf4-cb923534527e | Mes_Periodo | Mes_Periodo | string | Origen | Visible | 0 | 0 | 0 | 0 | 1 | 0 | NA | 0 | Uso técnico | — |
| 66555fba-40b1-4def-9649-fcc8cfcd68f5 | IdEmpresas | IdEmpresas | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Centro |
| 425f7ec8-8ec8-4c85-9d12-a6beb15385a3 | IdCentros | IdCentros | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Centro |
| c6a66edc-c502-45f1-a72a-d1ac3e346a45 | NombreEmpresa | NombreEmpresa | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 8029e6bc-62bd-4cdb-b7b1-20573f6d7900 | NombreCentro | NombreCentro | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Centro |
| b28853fe-9aaf-4d36-8ed3-0134dbe09083 | IdMarcas | IdMarcas | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Centro |
| 1175a5e1-edcf-4786-9ecd-e839718182ff | IdGamas | IdGamas | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| eee85903-eb0e-413c-8ea7-6730beb66e9d | NombreMarca | NombreMarca | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| 5f3a8e4c-e341-470e-91d7-668548eca31a | NombreGama | NombreGama | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| 6e1228b5-d48b-4c80-954a-7cfe6848bbe8 | NombreModelo | NombreModelo | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 05058705-c1ad-4e06-98bb-8830434bf581 | vin | vin | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía #_InventarioReserva |
| 12860068-8ee1-4456-b026-180029be19ae | DescripcionCompraEstados | DescripcionCompraEstados | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía #_InventarioReserva |
| ed19e6ec-6bb2-456e-8536-3c92c1906dfe | UsoDestino | UsoDestino | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| d30d6e93-3897-441c-8a1a-96a58865a910 | valorcompra | valorcompra | double | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 2dbb70dc-3561-40f5-8db4-ec70f03c6f7a | CaseUnidadNegocio | CaseUnidadNegocio | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| ccc2622c-6e8e-4ca2-9364-2d2a9e353dde | FechaDeCorte | FechaDeCorte | dateTime | Origen | Visible | 0 | 0 | 2 | 1 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Dias2 |
| 2c75e00a-bcb6-4e92-ac90-2ed2c9cda14b | FechaFactura | FechaFactura | dateTime | Origen | Visible | 0 | 0 | 2 | 1 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Dias2 |
| 07fb1d23-b2aa-49fb-bece-900eb1101e15 | Dias | Dias | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 6ef0ba2a-b7ae-42ae-b876-b4059f14ee11 | Edad | Edad | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 0e2ff09a-11c1-4570-a4f9-94833ba53f15 | pacto | pacto | int64 | Origen | Visible | 0 | 0 | 2 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía #_InventarioPacto, #_InventarioReserva |
| 917a552c-84b2-4c62-ae22-e4238fe585e8 | Fecha | Fecha | dateTime | Origen | Visible | 0 | 0 | 2 | 1 | 2 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| ad9b4d24-de7b-443e-9e3e-2bcd51ba57ab | Llave | — | — | Calculada DAX | Visible | 0 | 0 | 0 | 1 | NA | 0 | NA | 0 | Uso técnico | — |
| 8c2b4cf2-2c98-44b7-a8cc-e13f01582994 | Dias2 | — | — | Calculada DAX | Visible | 0 | 0 | 1 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía #_InventarioDías |
| 69bb5bfa-7f99-42d9-ac08-1207707fae54 | Centro | — | — | Calculada DAX | Visible | 0 | 0 | 1 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Llave |

Expresiones de columnas calculadas de Inventarios_VN:

```dax
-- Llave
DATE(YEAR([Fecha]),MONTH([fecha]),DAY([Fecha]))&"|Nuevos|"&[NombreMarca]&"|"&[NombreGama]&"|"&[Centro]&"|N/A|N/A|N/A"

-- Dias2
var _1 = DATEDIFF(Inventarios_VN[FechaFactura],Inventarios_VN[FechaDeCorte],DAY)
         var _2 = IF(_1<=30 && Inventarios_VN[FechaFactura]<>BLANK(),"Tipo A(<30 Días)",
IF(_1>30 && _1<=60,"Tipo B(<60 Días)",
IF(_1>60 && _1<=90,"Tipo C(<90 Días)",
IF(_1>90 && _1<=120,"Tipo D(>90 Días <120 Días)",
IF(_1>120 && _1<=150,"Tipo D(>120 Días <150 Días)",
IF(_1>150,"Tipo B(150 Días)"))))))
RETURN _1

-- Centro
COALESCE(
LOOKUPVALUE('vw_UnidadDeNegocio (2)'[NombreCentro],
'vw_UnidadDeNegocio (2)'[CodEmpresa],Inventarios_VN[IdEmpresas],
'vw_UnidadDeNegocio (2)'[CodCentro],Inventarios_VN[IdCentros],
'vw_UnidadDeNegocio (2)'[CodMarca],Inventarios_VN[IdMarcas],
'vw_UnidadDeNegocio (2)'[EC-M],"SI"),
IF([NombreCentro]="Minorista",CALCULATE(MAX('vw_UnidadDeNegocio (2)'[NombreCentro]),FILTER('vw_UnidadDeNegocio (2)',
'vw_UnidadDeNegocio (2)'[CodEmpresa]=Inventarios_VN[IdEmpresas]&&
'vw_UnidadDeNegocio (2)'[CodCentro]=Inventarios_VN[IdCentros]&&
'vw_UnidadDeNegocio (2)'[EC-M]="SI")),
[NombreCentro]))
```

### license_plates_view (2 columnas)

Evidencia: `GC - Usados.SemanticModel/definition/tables/license_plates_view.tmdl`.

| column_id | Columna | Nombre en origen | Tipo | Clase | Visibilidad | V | F | D | M | PQ | BK | SQL | SEC | Estado de uso | Nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1df27b65-3263-4e64-b715-8ebf50f898a9 | placa | placa | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Tipo_de_Compra |
| 4ed5a8f5-e0e2-44ca-a8d6-8e2484a4fcf7 | tipo_de_compra | tipo_de_compra | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Tipo_de_Compra |

### LinkTable (26 columnas)

Evidencia: `GC - Usados.SemanticModel/definition/tables/LinkTable.tmdl`.

| column_id | Columna | Nombre en origen | Tipo | Clase | Visibilidad | V | F | D | M | PQ | BK | SQL | SEC | Estado de uso | Nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| da60ffc4-d11c-44e4-9634-d9776d756c86 | Llave | — | — | Origen | Visible | 0 | 0 | 17 | 8 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Centro, Combustible, Departamento, Fecha, Gama, Marca, P1, P2, P3, P4, P5, P6, P7, Segmento, T, Tipo |
| 514c86a8-0c41-4350-9ed0-f35699fcb1d5 | Fecha | — | dateTime | Calculada DAX | Visible | 0 | 0 | 10 | 1 | NA | 0 | NA | 0 | En uso | Uso indirecto vía #_EntregasMesActual, #_EntregasMesAnterior, #_TraspasosAñoActual, #_TraspasosAñoAnterior, #_TraspasosMesActual, #_TraspasosMesActualAñoAnterior, #_TraspasosMesAnterior, tabla calculada Calendario |
| e84acfcb-7fd9-4991-b6fc-4ee25213d8cb | P1 | — | — | Calculada DAX | Visible | 0 | 0 | 14 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Centro, Combustible, Departamento, Fecha, Gama, Marca, P2, P3, P4, P5, P6, P7, Segmento, Tipo |
| 70f2bded-3480-4ba0-b7a0-007203d45247 | T | — | — | Calculada DAX | Visible | 0 | 0 | 7 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Departamento, P2, P3, P4, P5, P6, P7 |
| 4a945d37-ca94-4b7e-872d-df76c9e6c2f6 | P2 | — | — | Calculada DAX | Visible | 0 | 0 | 12 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Centro, Combustible, Departamento, Gama, Marca, P3, P4, P5, P6, P7, Segmento, Tipo |
| 125ad1c4-2261-4188-a1fa-104c314f8c05 | Tipo | — | — | Calculada DAX | Visible | 4 | 28 | 0 | 0 | NA | 10 | NA | 0 | En uso | — |
| 3654ef94-faa5-47b6-95b9-eef422614869 | Marca | — | — | Calculada DAX | Visible | 12 | 18 | 2 | 0 | NA | 10 | NA | 0 | En uso | — |
| 10688c08-c315-4428-ade2-d0ff92162a08 | Marca VO | — | — | Calculada DAX | Visible | 0 | 0 | 0 | 0 | NA | 0 | NA | 0 | Sin uso interno identificado | — |
| c94f5725-2421-4cde-bbf3-334db7effe42 | P3 | — | — | Calculada DAX | Visible | 0 | 0 | 10 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Centro, Combustible, Departamento, Gama, Marca, P4, P5, P6, P7, Segmento |
| c8b2c53d-4234-4a22-86e3-8d986692f1bb | Gama | — | — | Calculada DAX | Visible | 14 | 18 | 1 | 0 | NA | 10 | NA | 0 | En uso | — |
| f95a968c-fdbc-4a45-bdc8-7f3fbbbfeda5 | P4 | — | — | Calculada DAX | Visible | 0 | 0 | 8 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Centro, Combustible, Departamento, Gama, P5, P6, P7, Segmento |
| b7083549-1cd4-4c0b-b7a7-b76bbb14c530 | Centro | — | — | Calculada DAX | Visible | 9 | 8 | 1 | 0 | NA | 8 | NA | 0 | En uso | — |
| d528dd24-1d2a-4698-9eb3-4195a714a78f | Departamentos | — | — | Calculada DAX | Visible | 0 | 0 | 1 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Departamento Final |
| 654e2c26-8166-491e-a26a-222ddab9189e | Región | — | — | Calculada DAX | Visible | 0 | 1 | 0 | 0 | NA | 10 | NA | 0 | En uso | — |
| a0ff7253-da23-45c5-a30b-a3cb44216993 | P5 | — | — | Calculada DAX | Visible | 0 | 0 | 6 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Centro, Combustible, Departamento, P6, P7, Segmento |
| 6aa45ee8-c577-4ee3-a8ee-55b543989661 | Combustible | — | — | Calculada DAX | Visible | 0 | 18 | 2 | 0 | NA | 10 | NA | 0 | En uso | — |
| 1802e3e1-a7fe-461c-9315-3865724065eb | P6 | — | — | Calculada DAX | Visible | 0 | 0 | 4 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Combustible, Departamento, P7, Segmento |
| a072ec43-8314-485a-9646-27c9b835988c | P7 | — | — | Calculada DAX | Visible | 0 | 0 | 2 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Departamento, Segmento |
| 38f14c8a-7db5-4785-a6be-10e6a018e81b | Segmento | — | — | Calculada DAX | Visible | 6 | 6 | 2 | 0 | NA | 2 | NA | 0 | En uso | — |
| 492686d2-09ee-4154-aaf8-e8e887800ad7 | Departamento | — | — | Calculada DAX | Visible | 0 | 0 | 1 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Departamento Final |
| 9432797b-39ab-4717-9d07-cfc65e0bf1be | Marca Final | — | — | Calculada DAX | Visible | 4 | 0 | 7 | 0 | NA | 6 | NA | 0 | En uso | — |
| f910d54d-b763-428d-9b2e-7fb83b58016e | Departamento Final | — | — | Calculada DAX | Visible | 4 | 9 | 4 | 0 | NA | 10 | NA | 0 | En uso | — |
| 797a900b-7929-4e6a-aa8e-c88b2b55c7ff | Combustible Final | — | — | Calculada DAX | Visible | 6 | 0 | 2 | 0 | NA | 8 | NA | 0 | En uso | — |
| b836214e-d981-4cdc-a2a7-47b4cdd19296 | Tecnología | — | — | Calculada DAX | Visible | 6 | 9 | 0 | 0 | NA | 10 | NA | 0 | En uso | — |
| 08265bbc-18a6-480c-b254-62b94c220c6f | País | — | — | Calculada DAX | Visible | 4 | 0 | 0 | 0 | NA | 6 | NA | 0 | En uso | — |
| 28bd12ec-45de-49e1-8a1e-f804276c7bc2 | Gama Final | — | — | Calculada DAX | Visible | 2 | 0 | 5 | 0 | NA | 4 | NA | 0 | En uso | — |

Expresión de la tabla calculada LinkTable (partición `LinkTable`):

```dax
DISTINCT(UNION(
    SELECTCOLUMNS('entregas_totales',"Llave",[Llave]),
    SELECTCOLUMNS('FacturadosNoEntregadosVN_VO',"Llave",[Llave]),
    ---SELECTCOLUMNS('CustodioCompras',"Llave",[Llave]),
    SELECTCOLUMNS('Inventario VO',"Llave",[Llave]),
    SELECTCOLUMNS('Inventarios_VN',"Llave",[Llave]),
    ---SELECTCOLUMNS('spiga_Compras_SEL_StockVO',"Llave",[Llave]),
    SELECTCOLUMNS('VO',"Llave",[Llave]),
    SELECTCOLUMNS('runt_final',"Llave",[Llave])
    ))
```

Expresiones de columnas calculadas de LinkTable:

```dax
-- Fecha
MID([Llave],1,[P1]-1)

-- P1
FIND("|",LinkTable[Llave])

-- T
LEN(LinkTable[Llave])

-- P2
FIND("|",MID(LinkTable[Llave],[P1]+1,[T]-([P1]+1)))

-- Tipo
MID([Llave],[P1]+1,[P2]-1)

-- Marca
VAR Marca = MID([Llave],[P1]+[P2]+1,[P3]-1)
RETURN IF(Marca="BYD Autos", "BYD",Marca)

-- Marca VO
COALESCE(
CALCULATE(MAX('VO'[MARCA]),FILTER('VO',CONTAINSSTRING(UPPER('VO'[MARCA]),UPPER('LinkTable'[Marca]))||CONTAINSSTRING(UPPER('LinkTable'[Marca]),UPPER('VO'[MARCA])))),
"OTRAS")

-- P3
FIND("|",MID(LinkTable[Llave],[P1]+[P2]+1,[T]-([P1]+[P2]+1)))

-- Gama
MID([Llave],[P1]+[P2]+[P3]+1,[P4]-1)

-- P4
FIND("|",MID(LinkTable[Llave],[P1]+[P2]+[P3]+1,[T]-([P1]+[P2]+[P3]+1)))

-- Centro
MID([Llave],[P1]+[P2]+[P3]+[P4]+1,[P5]-1)

-- Departamentos
VAR CentroTexto = UPPER([Centro])
RETURN
SWITCH(
    TRUE(),

    CONTAINSSTRING(CentroTexto, "ARMENIA"), "Quindío",

    CONTAINSSTRING(CentroTexto, "B/QUILLA")
        || CONTAINSSTRING(CentroTexto, "BARRANQUILLA"), "Atlántico",

    CONTAINSSTRING(CentroTexto, "BOGOT")
        || CONTAINSSTRING(CentroTexto, "BTA")
        || CONTAINSSTRING(CentroTexto, "BTÁ")
        || CONTAINSSTRING(CentroTexto, "BÁ")
        || CONTAINSSTRING(CentroTexto, "GRUPO ORTIZ")
        || CONTAINSSTRING(CentroTexto, "CALLE 123"), "Bogotá D.C.",

    CONTAINSSTRING(CentroTexto, "B/MANGA")
        || CONTAINSSTRING(CentroTexto, "BUCARAMANGA"), "Santander",

    CONTAINSSTRING(CentroTexto, "CALI"), "Valle del Cauca",

    CONTAINSSTRING(CentroTexto, "CHÍA")
        || CONTAINSSTRING(CentroTexto, "CHIA")
        || CONTAINSSTRING(CentroTexto, "RUTA 40")
        || CONTAINSSTRING(CentroTexto, "COTA")
        || CONTAINSSTRING(CentroTexto, "FUNZA"), "Cundinamarca",

    CONTAINSSTRING(CentroTexto, "CUCUTA")
        || CONTAINSSTRING(CentroTexto, "CÚCUTA"), "Norte de Santander",

    CONTAINSSTRING(CentroTexto, "DUITAMA")
        || CONTAINSSTRING(CentroTexto, "SOGAMOSO"), "Boyacá",

    CONTAINSSTRING(CentroTexto, "ENVIGADO")
        || CONTAINSSTRING(CentroTexto, "ITAG")
        || CONTAINSSTRING(CentroTexto, "SABANETA")
        || CONTAINSSTRING(CentroTexto, "MEDELLIN")
        || CONTAINSSTRING(CentroTexto, "MEDELLÍN"), "Antioquia",

    CONTAINSSTRING(CentroTexto, "IBAGU"), "Tolima",

    CONTAINSSTRING(CentroTexto, "MANIZALES"), "Caldas",

    CONTAINSSTRING(CentroTexto, "MONTERIA")
        || CONTAINSSTRING(CentroTexto, "MONTERÍA"), "Córdoba",

    CONTAINSSTRING(CentroTexto, "NEIVA"), "Huila",

    CONTAINSSTRING(CentroTexto, "-PER-")
        || CONTAINSSTRING(CentroTexto, "PEREIRA"), "Risaralda",

    CONTAINSSTRING(CentroTexto, "P.GAITAN")
        || CONTAINSSTRING(CentroTexto, "PUERTO GAITAN"), "Meta",

    CONTAINSSTRING(CentroTexto, "VALLEDUPAR"), "Cesar",

    CONTAINSSTRING(CentroTexto, "VILLAVO")
        || CONTAINSSTRING(CentroTexto, "VILLAVICENCIO"), "Meta",

    CONTAINSSTRING(CentroTexto, "YOPAL"), "Casanare",

    CONTAINSSTRING(CentroTexto, "LIMA")
        || CONTAINSSTRING(CentroTexto, "PERU")
        || CONTAINSSTRING(CentroTexto, "PERÚ"), "Perú",

    "N/A"
)

-- Región
SWITCH(
    TRUE(),

    'LinkTable'[Departamento Final] IN {
        "Amazonas",
        "Caquetá",
        "Guainía",
        "Guaviare",
        "Putumayo",
        "Vaupés"
    }, "Amazonía",

    'LinkTable'[Departamento Final] IN {
        "Antioquia",
        "Bogotá D.C.",
        "Boyacá",
        "Caldas",
        "Cundinamarca",
        "Huila",
        "Norte de Santander",
        "Quindío",
        "Risaralda",
        "Santander",
        "Tolima"
    }, "Andina",

    'LinkTable'[Departamento Final] IN {
        "Atlántico",
        "Bolivar",
        "Cesar",
        "Córdoba",
        "La Guajira",
        "Magdalena",
        "Sucre",
        "Archipielago de San Andres, Providencia"
    }, "Caribe",

    'LinkTable'[Departamento Final] IN {
        "Arauca",
        "Casanare",
        "Meta",
        "Vichada"
    }, "Orinoquía",

    'LinkTable'[Departamento Final] IN {
        "Cauca",
        "Choco",
        "Narino",
        "Valle del Cauca"
    }, "Pacífica",

    'LinkTable'[Departamento Final] = "Perú", "Perú",

    "N/A"
)

-- P5
FIND("|",MID(LinkTable[Llave],[P1]+[P2]+[P3]+[P4]+1,[T]-([P1]+[P2]+[P3]+[P4]+1)))

-- Combustible
MID([Llave],[P1]+[P2]+[P3]+[P4]+[P5]+1,[P6]-1)

-- P6
FIND("|",MID(LinkTable[Llave],[P1]+[P2]+[P3]+[P4]+[P5]+1,[T]-([P1]+[P2]+[P3]+[P4]+[P5]+1)))

-- P7
FIND("|",MID(LinkTable[Llave],[P1]+[P2]+[P3]+[P4]+[P5]+[P6]+1,[T]-([P1]+[P2]+[P3]+[P4]+[P5]+[P6]+1)))

-- Segmento
MID([Llave],[P1]+[P2]+[P3]+[P4]+[P5]+[P6]+1,[P7]-1)

-- Departamento
MID([Llave],[P1]+[P2]+[P3]+[P4]+[P5]+[P6]+[P7]+1,[T]-1)

-- Marca Final
IF([Marca]="Citroën","Citroen",
IF([Marca]="Dongfeng","Dong Feng",
IF([Marca]="Dfac-Dong Feng","Dong Feng",
IF([Marca]="Great Wall Motors","Great Wall",
IF([Marca]="Mercedes-Benz","Mercedes Benz",
[Marca])))))

-- Departamento Final
IF([Departamento]="Bogota D.C.","Bogotá D.C.",
IF([Departamento]="Atlantico","Atlántico",
IF([Departamento]="Caqueta","Caquetá",
IF([Departamento]="Boyaca","Boyacá",
IF([Departamento]="Quindio","Quindío",
IF([Departamento]="Cordoba","Córdoba",
IF([Departamento]="Guainia","Guainía",
IF([Departamento]<>"N/A",[Departamento],[Departamentos]))))))))

-- Combustible Final
VAR TipoCombustible =
    UPPER(TRIM([Combustible]))
RETURN
    SWITCH(
        TRUE(),

        TipoCombustible = "BIODIESEL",
            "Biodiésel",

        TipoCombustible IN {
            "DIES ELEC",
            "DIESEL ELEC."
        },
            "Diésel híbrido/eléctrico",

        TipoCombustible = "DIESEL",
            "Diésel",

        TipoCombustible IN {
            "ELECTRICO",
            "ELÉCTRICO"
        },
            "Eléctrico",

        TipoCombustible = "GAS GASOL",
            "Gasolina/Gas",

        TipoCombustible IN {
            "GAS. ELEC.",
            "GASO ELEC"
        },
            "Gasolina/Gas híbrido-eléctrico",

        TipoCombustible IN {
            "GASOLINA ELECTRICO",
            "GASOLINA/HIBRIDO"
        },
            "Híbrido gasolina",

        TipoCombustible = "GASOLINA",
            "Gasolina",

        TipoCombustible = "GNV",
            "Gas natural vehicular (GNV)",

        TipoCombustible = "HÍBRIDOS PLUG IN"
            || TipoCombustible = "HIBRIDOS PLUG IN",
            "Híbrido enchufable (PHEV)",

        TipoCombustible = "N/A"
            || ISBLANK([Combustible]),
            "Sin información",

        "Sin información"
    )

-- Tecnología
VAR CombustibleTexto =
    UPPER(TRIM([Combustible]))
RETURN
    SWITCH(
        TRUE(),

        ISBLANK([Combustible])
            || CombustibleTexto = "N/A",
            "Sin información",

        CombustibleTexto IN {
            "ELECTRICO",
            "ELÉCTRICO"
        },
            "Eléctrico",

        CombustibleTexto IN {
            "DIES ELEC",
            "DIESEL ELEC.",
            "GAS. ELEC.",
            "GASO ELEC",
            "GASOLINA ELECTRICO",
            "GASOLINA/HIBRIDO",
            "HÍBRIDOS PLUG IN",
            "HIBRIDOS PLUG IN"
        },
            "Híbrido",

        CombustibleTexto IN {
            "GNV",
            "GAS GASOL"
        },
            "Gas",

        CombustibleTexto IN {
            "BIODIESEL",
            "DIESEL",
            "GASOLINA"
        },
            "Combustión interna",

        "Por clasificar"
    )

-- País
[Departamento Final]&", Colombia"

-- Gama Final
[Gama]
```

### runt_final (67 columnas)

Evidencia: `GC - Usados.SemanticModel/definition/tables/runt_final.tmdl`.

| column_id | Columna | Nombre en origen | Tipo | Clase | Visibilidad | V | F | D | M | PQ | BK | SQL | SEC | Estado de uso | Nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 94464ec0-1871-4c60-a410-4fc53a1963b2 | CONSECUTIVO | consecutivo | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 38b9609c-13ec-44f5-8faf-01dbe654c991 | AÑO MI | anio_mi | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 1 | 0 | NA | 0 | Uso técnico | — |
| 5264f3fb-afc7-4bde-9f98-2b6757d6ba98 | MES MI | mes_mi | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| dbf1a8f1-a477-4673-8d7e-ec34531a1b5f | CLASE | clase | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| b7c6ea79-2f3a-4019-8968-a05974f66cf5 | CARROCERIA | carroceria | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 0c955f75-881d-4e77-b85b-aa8e569e0044 | MARCA | marca | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| bfbd413f-b408-44b1-8591-7aff1a48a0b9 | MARCA OTRAS | marca_otras | string | Origen | Visible | 0 | 0 | 3 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| a3b1c319-aff8-4e53-ab69-756c2458bd07 | LINEA | linea | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 5a0cc6b1-d40a-4e05-ab33-f66e71768e85 | LINEA CONSOLIDAD | linea_consolidada | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | Uso desconocido | Solo la referencian objetos DAX sin consumo: LlaveUsados |
| 1dda95ac-ef5f-4147-8835-1c2dec899b61 | MODELO | modelo | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| f57846ad-ab83-4f09-ad0a-ef5b1038111b | SERVICIO | servicio | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 05013dfd-1e6f-41f4-98e7-7369f49824d5 | NACIONAL/IMPORTADO | nacional_importado | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 185e5174-1b9a-4a86-ac2f-ae4a86f48f5e | COLOR | color | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| cc4525fa-16ba-47b2-bb91-0016f5c72ba8 | SEGMENTO | segmento | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| c95a417a-38d7-4144-891f-067bea7550d4 | SUB-SEGMENTOS | sub_segmentos | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 42b6d160-ddbe-4c6d-b064-5a3341b36ffb | CILINDRAJE | cilindraje | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| c11d78cf-8457-484a-87d4-b81a4a0d304c | CANTIDAD EJES | cantidad_ejes | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 91c1eb7d-d41c-4d66-830a-59cea4318481 | PUERTAS | puertas | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 949a1382-45eb-432a-82c3-b0137da97945 | PASAJEROS SENTADOS | pasajeros_sentados | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 89aba06d-eb84-4f84-9f55-5ac0c1f33693 | CAPACIDAD CARGA | capacidad_carga | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| c87bf2ed-5ad4-4d6b-8d4d-ba0af70f3b88 | PESO | peso | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| d443506a-7208-4a5d-9b2f-d61f8f937f8f | DEPARTAMENTO | departamento | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| 4b0a6446-ee7e-487e-975d-fc5c91510dbd | REGION | region | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| d0d540e4-1273-4154-9f68-6a474269063d | MINICIPIO/CIUDAD | municipio_ciudad | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| f5724905-0a52-40c5-91bd-db3cbe0a6aaf | COMBUSTIBLE | combustible | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| 391ab985-39ac-447b-b168-22ba51909eeb | COMBUST NEV | combust_nev | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 77e8a81d-9478-409a-bc05-ed69a631bf3a | TIPO MATRICULA | tipo_matricula | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 65524af9-39a6-4ac8-85cb-62a9db9b512f | PRENDA(SI/NO) | prenda_si_no | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 2c67b17c-40e6-4a3f-8491-8ccf6e35018b | NOMBRE ENTIDAD PRENDA | nombre_entidad_prenda | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| e8af6e62-e8ac-41ad-9841-a0856b755369 | CIUDAD RESIDENCIA PROPIETARIO | ciudad_residencia_propietario | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 52128a2b-73f2-4c90-a879-7ae3a5b4e382 | MODALIDAD TRANSPORTE | modalidad_transporte | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| cb8d502b-ab55-4275-a0c0-133257c1cfd4 | A/C | a_c | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 54d60b62-c24d-433c-b31e-f03b302955ed | AIRBAGS | airbags | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 642de9ca-aeb1-4438-8e17-0e3de508bd98 | TRANSMISION | transmision | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 5e254406-2d7c-4695-a14f-da1aa84910cc | NIVEL EMISIONES | nivel_emisiones | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| eea13c3a-ff2b-41fe-8381-2f895085e3b1 | TIPO ASPIRACION | tipo_aspiracion | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| de327f8c-e422-4efe-8e86-82260c6e9a24 | APOYACABEZAS | apoyacabezas | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 84244707-9f44-453d-baf8-87c1c73de03e | TIPO FRENO | tipo_freno | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 3d963094-5517-441c-9233-b5bfe6d1f816 | TIPO TRACCION | tipo_traccion | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 64d7dc2e-d24e-4d3d-a795-54ea7b104c5c | LEASING | leasing | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| c89acf44-46f0-421f-a5f8-05ffb3621436 | NOMBRE ENTIDAD LEASING | nombre_entidad_leasing | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| e723620b-347a-435e-bfb4-97d5d7b2d9df | NIT LEASING | nit_leasing | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| bdebe3dc-a91d-4723-aa10-185edd922bbf | ACREEDOR | acreedor | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 3bef00d7-538d-4250-bf3a-faea56649cf2 | NOMBRE ASEGURADORA | nombre_aseguradora | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 6ff3ca41-f494-4c25-85e2-ad9d25ce1533 | CLARABOYA SUNROOF | claraboya_sunroof | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 8132d302-8d25-4ab7-89c6-78f9a3c7d64a | IDENTIFICADOR COMBUSTIBLE | identificador_combustible | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| d30f1ca1-759b-49dd-9dfa-6b413dd27730 | #Fecha | fecha | dateTime | Origen | Visible | 0 | 0 | 4 | 1 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| 4e066011-fef2-4f53-a0aa-78cdf4145044 | Origen | iso_ue | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| c2d34110-1820-4bb8-92cf-24abab2334b6 | BYD_Rel | byd_rel | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 899c74fe-2311-4236-9804-56b66d493ee2 | Cantidad | cantidad | int64 | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía #_Matrículas |
| 634fdad6-63cf-42c9-9af8-2373a7e67f76 | CONCATENADO | concatenado | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 27b1d106-1dc9-4469-bcb0-c72022b104c9 | CONCATENADO2 | concatenado2 | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 399de0f0-342d-4215-8e77-fe0e80da6d12 | Representante / Importador VC | representante_importador_vc | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 91264ce3-d6cf-4b51-a6fb-b4fcc161ae42 | Representante / Importador NEV | representante_importador_nev | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| e1ed569a-cf70-45c2-9fed-0379eb03cf8a | SEGMENTO TAMAÑO | seg_tamanio | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 9e916191-bc25-470a-b37b-3f3e8e0ba74b | CruceTamaño | crucetamanio | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 6d41679d-9ae7-44f0-a2a1-726a993c5b9f | LLAVEPAIS | llavepais | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| df096110-f657-4a8f-8b25-1f3832674a72 | llave_mt | llave_mt | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 70188889-e989-4df0-bf8c-a0e3db7685b7 | minitrucks | minitrucks | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 507317ce-f9bd-47c4-ae7b-fc3dbd155175 | sub_segmento_vhc | sub_segmento_vhc | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 6c7690d6-a1dc-4388-9cf2-e3113be12760 | segmento_vhc | segmento_vhc | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| cf53c543-34d9-44ea-8a3d-2f82e50a9ad7 | sub_sub_segmento_vhc | sub_sub_segmento_vhc | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| f4c5c287-1875-4c49-b1f6-0404918013ed | filtro_carroceria | filtro_carroceria | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| b51f4c0e-ea94-420e-b3ea-f2464eac7289 | sub_segmento_vhc_2 | sub_segmento_vhc_2 | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 3bd9ac55-4884-4af5-b2ef-af5a92f397d6 | Llave | — | — | Calculada DAX | Visible | 0 | 0 | 0 | 1 | NA | 0 | NA | 0 | Uso técnico | — |
| 762a4568-2638-4134-82ed-1939d180e0c7 | LlaveUsados | — | — | Calculada DAX | Visible | 0 | 0 | 0 | 0 | NA | 0 | NA | 0 | Sin uso interno identificado | — |
| 47c3f39a-d2ed-4ced-9524-6db38ab00bc9 | Llave Runt | — | — | Calculada DAX | Visible | 0 | 0 | 0 | 0 | NA | 0 | NA | 0 | Sin uso interno identificado | — |

Expresiones de columnas calculadas de runt_final:

```dax
-- Llave
DATE(YEAR([#Fecha]),MONTH([#Fecha]),DAY([#Fecha]))&"|Nuevos|"&[MARCA OTRAS]&"|N/A|N/A"&"|"&[COMBUSTIBLE]&"|"&[SEGMENTO]&"|"&[DEPARTAMENTO]

-- LlaveUsados
DATE(YEAR([#Fecha]),MONTH([#Fecha]),DAY([#Fecha]))&"|Usados|"&[MARCA OTRAS]&"|"&[LINEA CONSOLIDAD]&"|N/A"

-- Llave Runt
DATE(YEAR([#Fecha]),MONTH([#Fecha]),DAY([#Fecha]))&"|Nuevos|"&UPPER([MARCA OTRAS])
```

### spiga_Compras_SEL_StockVO (23 columnas)

Evidencia: `GC - Usados.SemanticModel/definition/tables/spiga_Compras_SEL_StockVO.tmdl`.

| column_id | Columna | Nombre en origen | Tipo | Clase | Visibilidad | V | F | D | M | PQ | BK | SQL | SEC | Estado de uso | Nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 957c7e40-6185-481f-9833-fecc66563aa6 | FechaDeCorte | FechaDeCorte | dateTime | Origen | Visible | 0 | 0 | 2 | 1 | 2 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| 6c95deb0-1446-452a-9b57-b5d26808a17d | IdEmpresas | IdEmpresas | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 2298f712-86ad-4c78-9a32-7fb006e51584 | IdCentros | IdCentros | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| e82be8fe-11a1-40d3-9978-5674fb050533 | IdSecciones | IdSecciones | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 18b783cb-ba56-4273-9079-eb8dafea9ee7 | NombreCentro | NombreCentro | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| 59bd6441-d1b5-4e1f-8551-5eff3c3634ec | FechaAlta | FechaAlta | dateTime | Origen | Visible | 0 | 0 | 1 | 1 | 0 | 0 | NA | 0 | Uso técnico | — |
| c73b30c5-4818-4682-9724-d5e4ebd42618 | FechaRecepcion | FechaRecepcion | dateTime | Origen | Visible | 0 | 0 | 1 | 1 | 0 | 0 | NA | 0 | Uso técnico | — |
| 96a9a1f7-a00a-4921-bcf9-de7c6e923638 | ImporteCompra | ImporteCompra | double | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 4c21701b-efc8-4ae7-a34e-a088f70f362d | vin | vin | string | Origen | Visible | 0 | 0 | 1 | 1 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía #_InventarioCustodioCompras |
| 383f5405-4ffe-4521-bf8f-7c8125b03395 | Matricula | Matricula | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 44d12dd1-f7f7-4207-8318-57a71a969fcf | NombreMarca | NombreMarca | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| 1de00647-99a0-432f-b885-fe420f8e5653 | NombreGama | NombreGama | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| 2bbbee22-2edb-4cd1-a65a-1afac77ee8f2 | NombreModelo | NombreModelo | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 8fc67b92-2442-47b0-8cfe-7cd84ee1fde3 | DescripcionEstadoCompra | DescripcionEstadoCompra | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía #_InventarioCustodioCompras |
| 61e9e681-6d6e-4729-9bc0-78804dd98d54 | NombreEmpresa | NombreEmpresa | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| eeeff25f-4b64-4e6c-9f89-4188686c58b1 | DiasStock | DiasStock | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| b4c31972-009f-47e9-9537-cdf83b72fddc | DescripcionCompraTipos | DescripcionCompraTipos | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| d188ffce-c21f-495c-a8ba-dd710a4b52dc | ImporteBI | ImporteBI | double | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 511b5a48-7858-457d-b34e-2abe98953dec | CaseUnidadNegocio | CaseUnidadNegocio | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| cee64c60-138d-48fb-a9b3-fb5a3fb2dec9 | Año | Año | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 1 | 0 | NA | 0 | Uso técnico | — |
| a1e690c1-feb1-4bce-87d6-03e4fc3d9c06 | Mes | Mes | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 1 | 0 | NA | 0 | Uso técnico | — |
| 78ba5234-520b-462c-9c9f-d7ec92a091ca | Inicio de mes | FechaDeCorte - Copia | dateTime | Origen | Visible | 0 | 0 | 1 | 1 | 1 | 0 | NA | 0 | Uso técnico | — |
| 1e025e16-56b3-45b3-b31e-2ccc79ea19f4 | Llave | — | — | Calculada DAX | Visible | 0 | 0 | 0 | 1 | NA | 0 | NA | 0 | Uso técnico | — |

Expresiones de columnas calculadas de spiga_Compras_SEL_StockVO:

```dax
-- Llave
DATE(YEAR([FechaDeCorte]),MONTH([FechaDeCorte]),DAY([FechaDeCorte]))&"|Usados|"&[NombreMarca]&"|"&[NombreGama]&"|"&[NombreCentro]&"|N/A|N/A|N/A"
```

### Stock_VO (15 columnas)

Evidencia: `GC - Usados.SemanticModel/definition/tables/Stock_VO.tmdl`.

| column_id | Columna | Nombre en origen | Tipo | Clase | Visibilidad | V | F | D | M | PQ | BK | SQL | SEC | Estado de uso | Nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a282de7c-7e21-4309-be5f-fbac9d5c928a | Ano_Periodo | FechaDeCorte - Copia | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 1 | 0 | NA | 0 | Uso técnico | — |
| c07b4ed8-8250-4a40-a628-0cd6c15cee3e | Mes_Periodo | FechaDeCorte - Copia - Copia | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| f6082ef7-4852-4afd-93e1-2a377213d846 | FechaDeCorte | FechaDeCorte | dateTime | Origen | Visible | 0 | 0 | 1 | 1 | 0 | 0 | NA | 0 | Uso técnico | — |
| feb5c339-88f5-4bb2-8785-840780cd5dbd | VIN | vin | string | Origen | Visible | 0 | 0 | 0 | 2 | 0 | 0 | NA | 0 | Uso técnico | — |
| 68988d33-e22a-46d4-b8ca-eb6db94f003d | NombreEmpresa | NombreEmpresa | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| ae846002-03c3-4a2c-9a9d-a8166f999e17 | IdEmpresas | IdEmpresas | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| d42abfe0-3ebd-4aef-a8ae-fa1473af2ac7 | IdCentros | IdCentros | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 5846979b-34d5-4cd8-8c47-1dd7d8eb7c9f | IdSecciones | IdSecciones | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 8cbc3a30-90ea-43d9-8ce8-2d3a428053c0 | NombreCentro | NombreCentro | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 9cb1ba80-87fa-4ea8-ae12-380d2ada1b84 | NombreModelo | NombreModelo | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 778a5522-4c8e-4d6a-b24a-4fe0a9c20493 | DescripcionEstadoCompra | DescripcionEstadoCompra | string | Origen | Visible | 0 | 0 | 0 | 0 | 1 | 0 | NA | 0 | Uso técnico | — |
| 7f96b969-ed0a-49cb-8527-96c2161b1289 | TotalVenta | ImporteBI | double | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| b8ae98ca-6307-4995-8049-7358d79b5e88 | NombreMarca | CaseUnidadNegocio | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| aef466e3-8b00-4c93-894b-ece659fcb8f5 | NombreGama | NombreGama | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 89da95e1-1c6e-4f99-8149-8e52158dbec9 | Facturado | Facturado | string | Origen | Visible | 0 | 0 | 0 | 0 | 1 | 0 | NA | 0 | Uso técnico | — |

### Tercero (16 columnas)

Evidencia: `GC - Usados.SemanticModel/definition/tables/Tercero.tmdl`.

| column_id | Columna | Nombre en origen | Tipo | Clase | Visibilidad | V | F | D | M | PQ | BK | SQL | SEC | Estado de uso | Nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| d8347241-7960-46ba-9e87-c0aa4980df20 | Llave | — | — | Origen | Visible | 0 | 0 | 8 | 2 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Días Entre Visitas, Entregas, Nit, P1, T, Tercero, Visitas, Última Visita a Hoy |
| f5365693-8d77-44da-9bd3-3b7b150536f7 | P1 | — | — | Calculada DAX | Visible | 0 | 0 | 2 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Nit, Tercero |
| 91a3f89f-4f1d-48cc-ad59-1e3d6b29521a | T | — | — | Calculada DAX | Visible | 0 | 0 | 1 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Tercero |
| bd96aac2-76a3-411d-bf15-cdcf08ecd3a9 | Sexo | — | — | Calculada DAX | Visible | 0 | 0 | 1 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Genero |
| c3d0cdb4-25e0-4225-a455-1717666c4202 | Genero | — | — | Calculada DAX | Visible | 4 | 4 | 0 | 0 | NA | 2 | NA | 0 | En uso | — |
| 4996f246-6f35-49a0-b2ba-cd8ac7cfef4a | Entregas | — | — | Calculada DAX | Visible | 0 | 0 | 2 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Orden Recurrencia, Recurrencia |
| 0b87414d-1f11-4d93-b966-711a46a72d76 | Recurrencia | — | — | Calculada DAX | Visible | 2 | 4 | 1 | 0 | NA | 2 | NA | 0 | En uso | — |
| 12a15833-b055-4a37-bc13-8d90151573df | Orden Recurrencia | — | — | Calculada DAX | Visible | 0 | 0 | 0 | 1 | NA | 0 | NA | 0 | Uso técnico | — |
| f067327b-e2c7-4b57-9576-91eb0fb980ac | Días Entre Visitas | — | — | Calculada DAX | Visible | 0 | 0 | 1 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Promedio Días |
| 7c188026-4436-4fc8-ab21-ea11c0a05b36 | Promedio Días | — | — | Calculada DAX | Visible | 0 | 0 | 1 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía #_RecurrenciaDías |
| 46b02ab4-f144-4865-8b7c-ae4dc30e0d70 | Nit | — | — | Calculada DAX | Visible | 0 | 0 | 2 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Clases, Sexo |
| b0901ef8-d185-440a-848a-60fbeef01287 | Tercero | — | — | Calculada DAX | Visible | 5 | 0 | 2 | 0 | NA | 6 | NA | 0 | En uso | — |
| d6dfbb98-65d4-4d26-a4b1-9d6955030b05 | Última Visita a Hoy | — | — | Calculada DAX | Visible | 0 | 0 | 1 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía #_MesVisitaHoy |
| 130d22b1-4f16-4680-9bc8-21bcf83e383d | Visitas | — | — | Calculada DAX | Visible | 3 | 0 | 1 | 0 | NA | 6 | NA | 0 | En uso | — |
| c55af552-7049-4c85-9d7a-2d3f6a3ade3f | Clases | — | — | Calculada DAX | Visible | 0 | 0 | 1 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Tipo Tercero |
| e43d1be6-d9b7-4899-90ea-b02785f66716 | Tipo Tercero | — | — | Calculada DAX | Visible | 0 | 6 | 0 | 0 | NA | 2 | NA | 0 | En uso | — |

Expresión de la tabla calculada Tercero (partición `Tercero`):

```dax
DISTINCT(SELECTCOLUMNS(entregas_totales,"Llave",[Llave Tercero]))
----,SELECTCOLUMNS(FacturadosNoEntregadosVN_VO,"Llave",[Llave Tercero])))
```

Expresiones de columnas calculadas de Tercero:

```dax
-- P1
FIND("|",[Llave])

-- T
LEN([Llave])

-- Sexo
var Genero =COALESCE(
    LOOKUPVALUE(Terceros[Genero],Terceros[NifCif],Tercero[Nit]),
If([Tercero]<>BLANK(),CALCULATE(MAX(Terceros[Genero]),FILTER(Terceros,UPPER(Terceros[Combinada])=UPPER([tercero])))),
CALCULATE(MAX(Terceros[Genero]),FILTER(Terceros,Terceros[PkTerceros]=Tercero[nit])),
"N/A")
RETURN IF(Genero = "H"||Genero = "M"||Genero = "F",Genero,"N/A")

-- Genero
IF([Sexo]="H","Hombre",IF([Sexo]="M"||[Sexo]="F","Mujer","N/A"))

-- Entregas
CALCULATE(SUM(entregas_totales[cantidad]),FILTER(entregas_totales,[Llave Tercero]='Tercero'[Llave]))
----CALCULATE(SUM(FacturadosNoEntregadosVN_VO[cantidad]),FILTER(FacturadosNoEntregadosVN_VO,[Llave Tercero]='Tercero'[Llave]))

-- Recurrencia
SWITCH(
    TRUE(),
    ISBLANK([Entregas]) , "N/A",
    [Entregas] =1 , "Sin recurrencia (1 Entrega)",
    [Entregas] <= 3, "Poco recurrente (2-3 Entregas)",
 --- [Entregas] <= 20, "Ocasional (11-20 Entregas)",
    [Entregas] <= 5, "Recurrente (4-5 Entregas)",
    [Entregas] > 5, "Muy recurrente (Más de 5 Entregas)"
)

-- Orden Recurrencia
SWITCH(
    TRUE(),
    ISBLANK([Entregas]) , "a",
    [Entregas] =1 , "b",
    [Entregas] <= 3, "c",
 --- [Entregas] <= 20, "Ocasional (11-20 Entregas)",
    [Entregas] <= 5, "d",
    [Entregas] > 5, "e"
)

-- Días Entre Visitas
VAR MinEntregas = CALCULATE(min(entregas_totales[fechaentregacliente]),FILTER(entregas_totales,[Llave Tercero]='Tercero'[Llave]))
VAR MaxEntregas = CALCULATE(max(entregas_totales[fechaentregacliente]),FILTER(entregas_totales,[Llave Tercero]='Tercero'[Llave]))
---VAR MinFact = CALCULATE(min(FacturadosNoEntregadosVN_VO[Fecha nueva]),FILTER(FacturadosNoEntregadosVN_VO,[Llave Tercero]='Tercero'[Llave]))
---VAR MaxFact = CALCULATE(max(FacturadosNoEntregadosVN_VO[Fecha nueva]),FILTER(FacturadosNoEntregadosVN_VO,[Llave Tercero]='Tercero'[Llave]))
VAR minm = MinEntregas --- COALESCE(MIN(MinEntregas,MinFact),MinEntregas,MinFact)
VAR maxm = MaxEntregas---COALESCE(MAX(MaxEntregas,MaxFact),MaxEntregas,MaxFact)
RETURN IF([Recurrencia]="Sin recurrencia (1 Entrega)",BLANK(),DATEDIFF(MinM,maxm,DAY))

-- Promedio Días
[Días Entre Visitas]/[Visitas]

-- Nit
MID([Llave],1,[P1]-1)

-- Tercero
MID([Llave],[P1]+1,[T]-1)

-- Última Visita a Hoy
VAR MaxEntregas = CALCULATE(max(entregas_totales[fechaentregacliente]),FILTER(entregas_totales,[Llave Tercero]='Tercero'[Llave]))
---VAR MaxFact = CALCULATE(max(FacturadosNoEntregadosVN_VO[Fecha nueva]),FILTER(FacturadosNoEntregadosVN_VO,[Llave Tercero]='Tercero'[Llave]))
VAR maxm = MaxEntregas ----COALESCE(MAX(MaxEntregas,MaxFact),MaxEntregas,MaxFact)
RETURN DATEDIFF(maxm,TODAY(),MONTH)

-- Visitas
CALCULATE(DISTINCTCOUNTNOBLANK(entregas_totales[fechaentregacliente]),FILTER(entregas_totales,[Llave Tercero]='Tercero'[Llave]))

-- Clases
var Genero =COALESCE(
    LOOKUPVALUE(Terceros[FkTerceroClases],Terceros[NifCif],Tercero[Nit]),
If([Tercero]<>BLANK(),CALCULATE(MAX(Terceros[FkTerceroClases]),FILTER(Terceros,UPPER(Terceros[Combinada])=UPPER([tercero])))),
CALCULATE(MAX(Terceros[FkTerceroClases]),FILTER(Terceros,Terceros[PkTerceros]=Tercero[nit])),
"N/A")
RETURN COALESCE(Genero ,"N/A")

-- Tipo Tercero
IF([Clases]="2","Empresa",IF([Clases]="1","Persona",[Clases]))
```

### Terceros (8 columnas)

Evidencia: `GC - Usados.SemanticModel/definition/tables/Terceros.tmdl`.

| column_id | Columna | Nombre en origen | Tipo | Clase | Visibilidad | V | F | D | M | PQ | BK | SQL | SEC | Estado de uso | Nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8e14ffab-676b-4474-9592-90b9e0eee4db | FkTerceroClases | FkTerceroClases | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | En uso | Uso indirecto vía Clases |
| 2a44ac2c-bc67-4cb9-8923-22808a619426 | NifCif | NifCif | string | Origen | Visible | 0 | 0 | 4 | 0 | 2 | 0 | 1 | 0 | En uso | Uso indirecto vía Clases, Genero, Sexo |
| d55d0c6b-3b76-4a57-b2e7-d70e6b5acf8a | PkTerceros | PkTerceros | string | Origen | Visible | 0 | 0 | 3 | 0 | 0 | 0 | 1 | 0 | En uso | Uso indirecto vía Clases, Sexo |
| f4fe5214-1733-4239-8d29-7bb182177714 | Nombres | Nombres | string | Origen | Visible | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | Uso técnico | — |
| 6559a9fb-fc2d-4b9d-8757-7af2cfd34376 | Genero | Genero | string | Origen | Visible | 0 | 0 | 4 | 0 | 0 | 0 | 1 | 0 | En uso | Uso indirecto vía Genero, Sexo |
| 6d69c3a4-4202-4ff3-af42-cd88795ab83b | Email_Corporativo | Email_Corporativo | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | Sin uso interno identificado | — |
| 3541ff3a-0417-4ad4-8a10-0f8eaa4cdcf8 | Combinada | Combinada | string | Origen | Visible | 0 | 0 | 4 | 0 | 1 | 0 | 0 | 0 | En uso | Uso indirecto vía Clases, Genero, Sexo |
| 489cd34e-1f68-4660-bfb5-77925a5ff50e | Sexo | — | — | Calculada DAX | Visible | 0 | 0 | 0 | 0 | NA | 0 | NA | 0 | Sin uso interno identificado | — |

Expresiones de columnas calculadas de Terceros:

```dax
-- Sexo
IF([Genero]="H","Hombre",IF([Genero]="M","Mujer","N/A"))
```

### Tipo (1 columnas)

Evidencia: `GC - Usados.SemanticModel/definition/tables/Tipo.tmdl`.

| column_id | Columna | Nombre en origen | Tipo | Clase | Visibilidad | V | F | D | M | PQ | BK | SQL | SEC | Estado de uso | Nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3e20ea0a-e2c8-4f48-8c7b-d8d93815edbf | Origen | Origen | string | Origen | Oculta | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |

### VO (41 columnas)

Evidencia: `GC - Usados.SemanticModel/definition/tables/VO.tmdl`.

| column_id | Columna | Nombre en origen | Tipo | Clase | Visibilidad | V | F | D | M | PQ | BK | SQL | SEC | Estado de uso | Nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2b19c43d-b77e-4e8a-94f8-4c2ca98d4fde | CONSECUTIVO | CONSECUTIVO | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| ef2e6367-2754-4d38-89fd-bb223247ecd2 | AÑO MI | AÑO MI | int64 | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| eceee53b-e50e-453f-ad23-2b6da2bbedf1 | MES MI | MES MI | int64 | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| 59c1b2c1-b6fe-4887-886d-ae662f87c378 | DIA MI | DIA MI | int64 | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| 5fb5c57b-ce25-4c27-a529-9c81c81e8d75 | TRIMESTRE | TRIMESTRE | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| a4c4452b-ebfe-417f-a22a-4f53daa3dfbf | CLASE | CLASE | string | Origen | Visible | 0 | 0 | 0 | 0 | 1 | 0 | NA | 0 | Uso técnico | — |
| dc45a621-620f-4d34-ab07-70080375be78 | CARROCERIA | CARROCERIA | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| b571aa74-3453-4493-b3da-de2a003be52f | MARCA | MARCA | string | Origen | Visible | 0 | 0 | 2 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| a5e8a3e9-49be-41e4-aa83-41210aa17f3d | MARCA SIMPLE | MARCA SIMPLE | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| eb2ec582-24b6-471e-b049-2bd53f3e5b8b | LINEA | LINEA | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| 191cbece-b86b-4743-92c5-f18cfbbad98c | MODELO | MODELO | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 1 | 0 | NA | 0 | Uso técnico | — |
| ce8d7b4b-2bff-466c-8c4e-73b0c0877dd2 | SERVICIO | SERVICIO | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 441fd6cd-5038-4486-a31f-14865e4e3340 | ORIGEN | ORIGEN | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| a9053764-af38-446e-8c57-0f9e938f5b8b | COLOR | COLOR | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| af25d7ef-8e67-40b7-b21b-4c3a3c93eca5 | SEGMENTO | SEGMENTO | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| c8a3f0db-5b31-4567-a0e6-4d2762e0dd6f | CILINDRAJE | CILINDRAJE | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 66d53ba5-b169-48d0-b27e-dd15e5469600 | CANTIDAD EJES | CANTIDAD EJES | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| e93c3de8-1780-4b48-b3bf-4aff40fa5624 | PUERTAS | PUERTAS | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| f7d7c958-2122-4125-96d8-a6acc13df75d | PASAJEROS SENTADOS | PASAJEROS SENTADOS | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| edc841e2-ac5b-4682-a326-501938536f95 | CAPACIDAD CARGA | CAPACIDAD CARGA | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| e3cadc13-0439-49a0-bc8c-6d101150df30 | DEPARTAMENTO | DEPARTAMENTO | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Llave |
| 5e4d71ee-4800-4645-870c-ed87551e6739 | MUNICIPIO | MUNICIPIO | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 4cb9d739-4b03-4187-92ef-ddc129b8731d | REGIONAL | REGIONAL | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 8b4fba5f-91db-4a7b-877d-ee6debc609a2 | MES | MES | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 9383f5d9-7e4c-4518-baea-a23b8327e8ae | FECHA | FECHA | dateTime | Origen | Visible | 0 | 0 | 1 | 1 | 0 | 0 | NA | 0 | Uso técnico | — |
| 10ebd931-02f7-4551-b886-e1a0860e9a25 | ENTIDAD | ENTIDAD | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 0ba0b199-4fa5-4da4-9dd5-60a723ffabb7 | FINANCIACIÓN | FINANCIACIÓN | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 3003a047-c268-456e-9af9-13de83fd2e86 | FECHA FINAL | FECHA FINAL | dateTime | Origen | Visible | 0 | 0 | 1 | 1 | 0 | 0 | NA | 0 | Uso técnico | — |
| 197d5fb0-62e3-40bd-bc9a-a2c88017c482 | ENTIDAD  2 | ENTIDAD  2 | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| ddd28199-d3b2-4b66-b20c-9a28e137753d | ESTADO VEHICULO | ESTADO VEHICULO | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| e44aa623-71f9-4add-ba5a-7fe5b5c1232b | TIPO CREDITO | TIPO CREDITO | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| fe806eb0-5b81-4363-8c4c-2f9cc55bbe30 | GMICA | GMICA | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| abfdbbcb-3a69-4bf0-b0e7-f22c9e73bbf1 | CIUDAD RESIDENCIA DEL PROPIETARIO | CIUDAD RESIDENCIA DEL PROPIETARIO | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 786dc173-4111-419f-b412-667a4a2e7633 | COMBUSTIBLE | "COMBUSTIBLE " | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 9cdc274f-f42a-4fb4-8ad8-35f7409009d2 | RAZON SOCIAL | RAZON SOCIAL | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| d8feeb26-9e61-4118-900c-110e30e31cb2 | FINANCIACIÓN1 | FINANCIACIÓN1 | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 8159c59b-8833-4487-8665-e67119ff9d85 | REGIONAL ANGELA DUQUE | REGIONAL ANGELA DUQUE | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| c7bf1f56-5622-463d-afbb-f39c207db8bd | MERCADO OBJETIVO ANGELA DUQUE | "MERCADO OBJETIVO ANGELA DUQUE " | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| e51283b7-05e0-4e45-a3e6-33467185a35d | MERCADO OBJ | MERCADO OBJ | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| d033c061-d450-4b73-ae33-8bea25cbacaa | Tipo | Tipo | int64 | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| d1a51459-a0dd-4fd6-acb9-bec48cd2bbff | Llave | — | — | Calculada DAX | Visible | 0 | 0 | 0 | 1 | NA | 0 | NA | 0 | Uso técnico | — |

Expresiones de columnas calculadas de VO:

```dax
-- Llave
DATE([AÑO MI],[MES MI],[DIA MI])&"|Usados|"&[marca]&"|"&[LINEA]&"|N/A|"&[COMBUSTIBLE ]&"|"&[SEGMENTO]&"|"&[DEPARTAMENTO]
```

### vw_UnidadDeNegocio (2) (24 columnas)

Evidencia: `GC - Usados.SemanticModel/definition/tables/vw_UnidadDeNegocio (2).tmdl`.

| column_id | Columna | Nombre en origen | Tipo | Clase | Visibilidad | V | F | D | M | PQ | BK | SQL | SEC | Estado de uso | Nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1b7bde87-5908-493b-b80a-f116a89d56a7 | CodEmpresa | CodEmpresa | string | Origen | Visible | 0 | 0 | 2 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Centro, EC-M |
| e6af6ab3-71df-423d-86f8-dc7254bc2c83 | NombreEmpresa | NombreEmpresa | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 551868fb-023a-43cc-82db-6a8f5fe23f60 | CodCentro | CodCentro | string | Origen | Visible | 0 | 0 | 2 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Centro, EC-M |
| c94735b0-3875-4a6a-9cf6-7f422b14a8ef | NombreCentro | NombreCentro | string | Origen | Visible | 0 | 0 | 1 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Centro |
| 5cd86dd3-07da-406a-827a-5816d9377eaa | CodSeccion | CodSeccion | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 5f95aec9-4ec5-47cc-b34a-fa678aa63939 | NombreSeccion | NombreSeccion | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| f80b58f8-afae-4bfe-9808-c4f2c322bd8f | CodUnidadNegocio | CodUnidadNegocio | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 5a08e417-6bee-45cc-82a5-9b5594e56c66 | NombreUnidadNegocio | NombreUnidadNegocio | string | Origen | Visible | 0 | 0 | 0 | 0 | 1 | 0 | NA | 0 | Uso técnico | La usa la carga de entregas_totales (paso 10 «Se expandió vw_UnidadDeNegocio (2)») al combinar consultas (4) |
| 3141a8ce-e325-4526-a400-94a4474fb8f7 | NombreEmp-Centro | NombreEmp-Centro | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 9d03a048-768a-498f-ac2d-7024fe03defb | NombreECSeccion | NombreECSeccion | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| a3ea1a93-479b-4504-b3ce-b0de565a38f2 | ECS | ECS | string | Origen | Visible | 0 | 0 | 1 | 0 | 1 | 0 | NA | 0 | En uso | Uso indirecto vía EC-M |
| a51e56b8-8c84-4644-b6e7-8f9402285845 | CodMarca | CodMarca | string | Origen | Visible | 0 | 0 | 2 | 0 | 0 | 0 | NA | 0 | En uso | Uso indirecto vía Centro, EC-M |
| 5c5f3be2-72b5-4802-98e6-0583c801ee83 | NombreMarca | NombreMarca | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 27881aee-af87-4511-89a9-f7217b0cbe97 | NombreECUnidadNegocio | NombreECUnidadNegocio | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| b24d0580-2665-45fd-b8cb-45ade15ca18d | CUnidadNegocio | CUnidadNegocio | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| e7c7ccc5-5f34-4ea0-8f42-69a1feefb4a3 | NCCentro | NCCentro | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 128658d2-1111-49fe-a9a2-9744b46bb50b | NCMarcas | NCMarcas | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 100a141c-168c-48d8-9146-4455778c0f0e | NCGerencias | NCGerencias | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 301b7db0-23d4-4f12-b0b2-2bd8a9f23d5e | Sigla | Sigla | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 7247dc8c-5a92-4eb8-a0c8-e4f4d03e6652 | LlaveLim | LlaveLim | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| c1e07042-8273-47a1-bd08-8fefce6a0502 | MJ | MJ | string | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |
| 05b47d01-11bf-4ca1-b4b0-3997a4001a43 | Permisos_Marcas | Permisos_Marcas | string | Origen | Visible | 0 | 0 | 0 | 0 | 1 | 0 | NA | 0 | Uso técnico | La usa la carga de entregas_totales (paso 10 «Se expandió vw_UnidadDeNegocio (2)») al combinar consultas (4) |
| 61f13fda-860d-4dfd-9e63-16bc48660a20 | EC-M | — | — | Calculada DAX | Visible | 0 | 0 | 1 | 0 | NA | 0 | NA | 0 | En uso | Uso indirecto vía Centro |
| 490d81e5-8028-4394-a4f1-e1a17acf5c7b | Columna | Columna | — | Origen | Visible | 0 | 0 | 0 | 0 | 0 | 0 | NA | 0 | Sin uso interno identificado | — |

Expresiones de columnas calculadas de vw_UnidadDeNegocio (2):

```dax
-- EC-M
IF(
    [CodEmpresa] & [CodCentro] & "-" & [CodMarca] = [ECS],
    "SI",
    IF(
        [CodCentro] = "137",
        "SI",
            "NO"
        )
    )
```

## 6.2 Tablas de fecha automáticas

Las genera Power BI por la inteligencia de tiempo automática; tienen la misma estructura. Se listan sus IDs completos por columna.

| table_id | Tabla | Origen (relación) | Columnas | column_id por columna | Estado de uso |
|---|---|---|---:|---|---|
| 47611c44-7ad4-4425-8f1b-85b3536a7022 | DateTableTemplate_59843563-01d2-4298-8339-7c76c71dab6e | Plantilla (sin relación) | 7 | Date=f2a27750-5386-4df0-93d7-e87f40534aa5; Año=c6bf1b1c-f42a-4713-9740-35674b50e5e1; NroMes=90a5d736-2138-4eb8-9f3b-04c5413f7eef; Mes=58fc2f67-56e4-4d3e-98b1-245ce87de986; NroTrimestre=518958ae-a4cc-4ad1-a137-43ba5b99778d; Trimestre=a9a59ba7-6670-4206-981c-3e3ba16dbcce; Día=f22c1989-16e5-4a97-95ed-20747f280fbd | Uso desconocido 1, Uso técnico 6 |
| 329d2fc7-de85-4dd0-8583-56f0b7c64eb2 | LocalDateTable_0bd017bb-958b-437d-a4e4-f1d8181af785 | Inventario VO[FechaFactura] | 7 | Date=5e0b35cb-cccc-4077-9d43-c0997d583cb9; Año=d0273c0c-73bf-47b7-b2d6-3f19e825b0cd; NroMes=89bf6cab-38aa-42d2-acab-cc5b99f6eb43; Mes=5140088c-a15f-435f-973b-47f89a0f7e77; NroTrimestre=5a3ad688-ca04-424e-bb54-d62287cd8636; Trimestre=479d4ded-3325-48ea-b489-f604d2c2d706; Día=c161a748-66c6-4c9b-822b-323c907cc015 | Uso técnico 7 |
| 4b14a411-a960-4675-976c-92dca13aee2c | LocalDateTable_1997422b-301e-407c-b06e-a5969b431445 | entregas_totales[fechamatriculacion] | 7 | Date=f15875b1-212e-49b9-9638-fba49a6b6f1a; Año=85603981-aff6-4d67-b9bc-c33e1bd489f7; NroMes=5d2cff29-4c6e-4348-8fd4-978d98cdd022; Mes=1edc2f01-d369-4223-a59a-75c649019d2d; NroTrimestre=6c8e9b70-942d-4826-aed1-1fd25ec5cca3; Trimestre=70560a34-7323-4369-8a20-915d05903888; Día=4397ae69-e60a-4287-91f5-015868a51897 | Uso técnico 7 |
| c3c35f2e-798e-4d32-b607-9ecae52f4935 | LocalDateTable_1a6f0714-28d6-48cf-a1f7-08e767e2d422 | FacturadosNoEntregadosVN_VO[FechaFacturaPrincipal] | 7 | Date=7ee2bbad-3bab-4d4a-8f10-313914fd25c9; Año=b8f85a12-2ab8-47bf-b27c-5f8c87e0448b; NroMes=f8cf1278-a230-41b4-a0eb-88647965f380; Mes=13bf51e7-1ee7-430c-bc5d-fe2578a42ba4; NroTrimestre=9551652d-d976-45f3-99cb-3655c854a3ba; Trimestre=b87c03c8-ca75-41c1-a42d-32669e343d48; Día=147f7718-ef3b-4050-ade2-89eeec372ef8 | Uso técnico 7 |
| b9476432-8785-46c2-b1c7-725bda25e5f5 | LocalDateTable_1d34ebb3-e5df-46cf-a065-7ad89747cb22 | Calendario[Fecha] | 7 | Date=b2bd3995-1ae7-499e-b161-f2beb736d35b; Año=aa058c4e-8146-495d-9a57-af5d40dca265; NroMes=dd1effaf-0006-421e-bf58-c797f12752f8; Mes=4f5dc2b9-28d1-431a-aa4c-e3be4084330f; NroTrimestre=7592d5c1-8081-428d-b9de-11397389f654; Trimestre=f781f0fc-7788-465c-96f0-ed51f5a76961; Día=1b14da97-a95e-414d-bbe4-d12b5ac60ccf | Uso técnico 7 |
| 8baf6413-d8ca-4e78-bbb4-976164457c2e | LocalDateTable_297d685a-3029-4779-ac84-f935fc11a3bd | entregas_totales[fechadecorte] | 7 | Date=f483f9ed-e599-4ddd-ba87-8f5da0db2081; Año=2361a12b-bc48-49fa-9b55-30f70a8154f6; NroMes=5ac2fd25-d0ea-493a-ad2e-99e2c59c7493; Mes=6ac60764-7536-4d66-8f13-2122470da073; NroTrimestre=b8d7a47a-bda4-42f7-ab83-081f4256070f; Trimestre=ba6296d5-2521-46ad-8fd1-5a929c61fbb3; Día=c76818a9-b1d8-4683-824b-987efbf8ade6 | Uso técnico 7 |
| 27345612-db7b-41cc-a922-098c536cfe30 | LocalDateTable_2b5ce7f8-dd8a-423a-b1c8-f4090442f8b0 | FECHA ACTUALIZACIÓN[Fecha] | 7 | Date=ac552cdd-828b-4d7b-880e-907017e7e27a; Año=da508263-eb75-4887-b3ce-ae68716e96ef; NroMes=1fb268ca-e2d4-4cf4-98d2-a2d88b60a8a9; Mes=9c7f9265-52ca-46da-9bd5-bcb781b9f9f5; NroTrimestre=cf103091-0844-4824-8a26-10b55b9ad28e; Trimestre=f4689608-86b1-47a6-b4e4-05cd8ba9488d; Día=260e3235-3217-4ba7-b311-10fc5a9d5284 | Uso técnico 7 |
| 6c1e85fe-4c4a-4fd1-b8dd-0eccb8071f20 | LocalDateTable_3b334399-f423-4340-963f-b627defa1ebf | spiga_Compras_SEL_StockVO[Inicio de mes] | 7 | Date=d2b7498a-c12c-4a6d-aa59-2cfa9383ff09; Año=1c3656e3-6d7f-4740-94f1-554031f0420c; NroMes=8785e871-ad83-4ed0-85de-b2d93d71de7a; Mes=a1be248f-8d61-4476-9c46-d54bed716d8d; NroTrimestre=0ef54891-053b-4588-8fe4-92a1274f91c0; Trimestre=06f420b9-180b-422f-b6b1-e4b149e61c33; Día=2a1d8f8f-8722-48b9-8ea5-5906eac2b872 | Uso técnico 7 |
| d89bd2d5-54ca-4cb0-916a-331768bc11ac | LocalDateTable_4da35f37-b556-4017-adb3-82fd633cb2d4 | FacturadosNoEntregadosVN_VO[FechaEntregaCliente] | 7 | Date=d3ca9081-e564-4c01-b291-d0fea51404dc; Año=34c7696f-e33c-4a7b-82e9-afa2f7de8097; NroMes=7aec0a0d-7664-4ae3-bd54-bc0c33ba669c; Mes=fb93bc94-869f-46ae-ab42-7e6407eb5196; NroTrimestre=79d24990-4ba7-4cd5-9fcf-699d5722e0c3; Trimestre=71e4784c-1b51-4aa9-9ab7-8b0906e7f551; Día=87b86e11-5e8a-4a4f-8c65-f89bc3ae1166 | Uso técnico 7 |
| 2e88e192-39ba-4e52-8254-89b3e4bb8ca7 | LocalDateTable_504fdba9-182a-48ff-83b2-01fe8d3d91aa | CustodioCompras[FechaAlta] | 7 | Date=db647dbc-a631-4185-b33d-b1892337d234; Año=1f70028a-c017-45b2-9b6f-9eb61bd09a0f; NroMes=9f7b6e5a-7aee-4b89-a477-1a919156df89; Mes=3ad220bd-5cd4-4bb2-b357-b86202b37fe1; NroTrimestre=f5434e09-739d-4bca-a117-c6e2670bde89; Trimestre=36c57bc1-f52b-4919-b821-e58387fc1272; Día=e5606f45-c627-41bb-ac10-08f9975bbaa9 | Uso técnico 7 |
| 5c3658f5-12c8-4dff-9418-1f3c02d446f3 | LocalDateTable_5506d67c-3620-498b-b6d1-ac540de0ce21 | entregas_totales[fechafactura] | 7 | Date=4a684cf7-b806-41f4-9338-3cf33fc2bd28; Año=fc049bed-02b5-4e9d-9e74-edefc33b731f; NroMes=0ab7e2de-1826-4cc0-9b24-dafa0f1379cf; Mes=67405509-20b8-42d2-b50e-ab6123d0a8f8; NroTrimestre=2583aa27-f4e0-45ba-b4e7-304d983e744a; Trimestre=350cf306-719f-46c1-9cb2-37a16de86b23; Día=191af489-336e-49b4-a196-590830457a03 | Uso técnico 7 |
| bada4860-ad16-4af9-8cfc-ea4293b7b247 | LocalDateTable_59b1ab63-a0e5-44fa-9eb7-70a253611d62 | Inventario VO[FechaDeCorte] | 7 | Date=2a2b2b43-105f-4bb3-8e3d-3bc21c524331; Año=240e4f1e-f66a-4431-bed8-341df4b44cf0; NroMes=d97a820d-145e-420c-b147-2da0b53a0d11; Mes=b0b18d56-45ee-4a71-9864-281def2bb4c5; NroTrimestre=14cceec6-9235-4d3f-a79c-eee91adf57d7; Trimestre=a6596933-d4d1-4e53-8684-42f9a1bbe7bd; Día=a36ac352-c50e-4600-a1f1-a81b3b79ce34 | Uso técnico 7 |
| fd334d18-454f-4ffb-b339-1db98a994a1a | LocalDateTable_6782c623-dedf-4a0d-a43e-56e8ba3d48df | Inventario VO[Fecha] | 7 | Date=6f370125-df1b-43e3-810d-f8e0c395b473; Año=b7ccee25-b4ed-4d98-bcfc-d59f32380db3; NroMes=4c1fe75f-238e-4166-b5c5-e9e76d9db0d4; Mes=2a5ab8b5-0f55-4ba2-a4b4-af438e8277c0; NroTrimestre=5b5e7f74-890a-414e-ac11-cb54c4784aab; Trimestre=d54b7b66-18dc-4172-92a2-887b8028178f; Día=5857af83-156d-4d05-ba55-844e62f85544 | Uso técnico 7 |
| 022172d0-474e-463d-a071-2378fcdf3aef | LocalDateTable_67b2e102-bfb4-49a1-85ff-61fba9d9d389 | FacturadosNoEntregadosVN_VO[FechaVenta] | 7 | Date=66609882-22ad-44fd-b34c-cd557a2f8c07; Año=2ad11f7f-ea8d-4722-bd2e-efe766301c7b; NroMes=75fc40a4-3ff0-4a0d-acb9-c54db07ff706; Mes=c5abd9a3-3e5d-4d22-87c0-46eb9cc9a353; NroTrimestre=430787d6-f77d-4cf6-abd8-8408becc9fdc; Trimestre=c2fd9ff5-7162-4de6-b6c4-5402bfb94b3b; Día=28dc0008-82d5-4dec-82a1-af134ec575f4 | Uso técnico 7 |
| 5bc11360-dd90-4fca-b4df-cf695f51ba72 | LocalDateTable_71f2c9a5-7e05-4f6c-a48f-c1f2c23a8cfd | VO[FECHA] | 7 | Date=8fb97798-b9da-4319-b8cc-625f2927d8dc; Año=18624941-6818-4545-9ac5-9a9d19a6fe6c; NroMes=11ff9d25-6040-4a4e-bd04-927f2b4e5255; Mes=5f58b1ab-d819-4bef-88e4-7f68a6b638f5; NroTrimestre=db8a9a2a-ab51-4c14-a9dd-d0fe7ab61c97; Trimestre=d63b11e2-1eae-4a76-ba06-64667ac2722a; Día=5fe29995-3b72-4be1-b1e5-0dc056af29d1 | Uso técnico 7 |
| c59e0ae9-903b-4785-8476-102a184ef5ef | LocalDateTable_7713ebb4-2adf-4e60-a978-a98a05e700ad | FacturadosNoEntregadosVN_VO[FechaDeCorte] | 7 | Date=b1c1e947-841c-46eb-8085-20ce930f038f; Año=12949399-462a-4209-b132-96dd7a9a1f90; NroMes=1e93b693-28ee-4375-8137-99b81f1202af; Mes=889bce4a-c1ab-4df2-b73e-48a4f31cf8fb; NroTrimestre=9f5a1f8d-2f0f-489e-9944-0f3fe08e6046; Trimestre=d7b0ee11-a789-438c-a71a-7f9826a6c4f0; Día=440db6db-5692-4b5b-9e0f-ff1651f9fe40 | Uso técnico 7 |
| 5ebb841f-41ef-44cc-ac8a-d447e482b651 | LocalDateTable_8866e266-07ef-4ea1-a59a-9b59a89873b4 | CustodioCompras[fechadecorte] | 7 | Date=54678050-3827-4158-8b70-5f5cd2286d4a; Año=af4521aa-dec3-4e77-8d5a-e0773d825d9d; NroMes=cffe40db-76bc-43c4-9124-abbd14e19877; Mes=91e5ad5a-55e1-418a-b90d-9d9d06406b07; NroTrimestre=2a3f256e-f5bd-4bdf-a593-b8257b89233a; Trimestre=bd052a1d-1cf6-4d39-a6bc-95c8ac0064a0; Día=86551957-77ef-4209-856b-ac8bd42c2abb | Uso técnico 7 |
| ae8b9469-d596-4488-ae79-663dba774031 | LocalDateTable_88e658dd-ea51-409b-b97f-1fa708dec5f3 | entregas_totales[fechaentregacliente] | 7 | Date=51eb4b68-fd99-450c-aa17-8ed4ef8cfd48; Año=2d9e9bac-f400-4cf8-bb5b-c60192eda344; NroMes=7f2a9c0b-3cae-4c8a-8530-d5c70d0a2fe0; Mes=6f72ef0a-85a2-4dfb-bf16-d7fb2c6bd2a3; NroTrimestre=83716717-c620-4a9e-bf3e-7eadc442f171; Trimestre=1e54310f-2479-49af-8bcb-56906a6ea972; Día=ce1ddd49-dde9-43c3-ae3b-db70e529607b | Uso técnico 7 |
| 37c9f301-6927-4100-9063-2e0fb0bdcd9e | LocalDateTable_8ca04138-3e89-48ea-a942-22f3410aeb84 | Stock_VO[FechaDeCorte] | 7 | Date=46d870f9-f674-4c07-a3d9-470c02065f29; Año=333bc37e-4474-4f10-b42d-f86da5b58762; NroMes=4ade420d-b6ff-47b2-be4f-0185462f9746; Mes=4ced6e0c-1e6f-406a-84e9-02ad048e67f3; NroTrimestre=ab33f239-083d-4778-9af7-0d186b3c3d7e; Trimestre=aca65ebc-f0a8-40c4-9f10-d671132a78cc; Día=1494a381-b30b-4884-abad-0e8d0797eb8b | Uso técnico 7 |
| c9e79f24-7695-4cfe-8e0b-234061d9bfe4 | LocalDateTable_941c151a-9d7f-484f-b6bd-680e798f1d35 | spiga_Compras_SEL_StockVO[FechaRecepcion] | 7 | Date=d0b4c333-17d8-4079-be98-6fdc390ef1e8; Año=f6daf1e0-fd23-42f0-9e3d-a69eae0600dc; NroMes=8d1edb94-b859-4661-9421-d109dbfa06fc; Mes=e5861e04-6e7c-4686-b850-3b949d7cd409; NroTrimestre=b121b920-234d-4c6c-826d-111719a86bb2; Trimestre=8871d91e-2637-40eb-9f79-2213148040e8; Día=30138d9f-1edc-4bc4-a122-fedaac085669 | Uso técnico 7 |
| 5f203cbc-349a-4bd9-94a6-7f59e86af2b6 | LocalDateTable_951461f7-24e2-4270-88ab-5e76994dd265 | Inventarios_VN[FechaDeCorte] | 7 | Date=a9e7b3cc-f329-40a4-a392-4fa85c23fff7; Año=895d1796-e043-4589-bb31-221156077892; NroMes=a8800112-ba7b-4483-a81e-a476277790a9; Mes=06b5a747-44e3-4d2d-aab4-dfe35643af95; NroTrimestre=61d67a90-96d7-426a-96c5-3d3de74fcdf5; Trimestre=b798682a-8212-4153-a9fe-bdf5cbbe337f; Día=c77dec4b-c67a-4671-a14e-a7057af016d4 | Uso técnico 7 |
| 52fd4d2e-f093-4ee2-8b07-8b8aea840bcd | LocalDateTable_99149921-54f2-4f62-9041-9e79dca338c5 | entregas_totales[fechamod] | 7 | Date=e08e59df-e593-43ae-8d70-acbc75468ae6; Año=5ad515bf-c4bc-45ce-abc0-d1cd4ad714c5; NroMes=4275fccf-fdea-4462-8169-a4e424842e43; Mes=a4bd64d7-1f88-4166-af93-3029afb9178e; NroTrimestre=f8e02771-cea6-4bf7-8e32-568636845122; Trimestre=c1169f0a-ea06-4e59-b72f-598f271781b6; Día=1a8d327f-da05-4ffc-ae3a-5828440c8c62 | Uso técnico 7 |
| caee6193-ce09-416f-9f77-3483263b3eb7 | LocalDateTable_a7e944ca-bee1-43c3-a140-d475369f027d | entregas_totales[Inicio del mes] | 7 | Date=51e681eb-89a8-4ddb-aaa0-1b92aed1ea03; Año=871e9ce3-da4d-4f52-9118-41c33ebb1b7b; NroMes=ffac3b30-6a46-4a5a-bfe9-56dc0481c013; Mes=4f9be79e-867a-4d12-a344-03b2d6c0af1a; NroTrimestre=99a4fb8d-0771-4aee-8be6-79ab028d0019; Trimestre=dd57f531-873d-42ce-b49c-075443771c61; Día=dc4d00d5-a5fa-4bb1-b335-c79de4d8bef7 | Uso técnico 7 |
| 0a04c657-ca35-4501-af5f-c726190609ff | LocalDateTable_a877fcdc-95cd-4948-b112-1b892e631a9d | Inventarios_VN[Fecha] | 7 | Date=fc232c10-cd14-4a62-afc9-50157490e0f7; Año=cfa30d13-0888-471a-bd48-7e81db58d0c8; NroMes=f8846eb1-d6eb-4dab-a4c6-5d19b92b3008; Mes=baeba907-d336-4d98-8ca5-385eb08ad293; NroTrimestre=501e04ad-4a20-44a7-9c5f-6081b09ecc56; Trimestre=8cd7b3ad-e7de-4b6d-95ba-12c54c0f35a7; Día=b67b71fe-62c0-45a0-9032-fc4105764ec5 | Uso técnico 7 |
| 4b6c97c6-1243-421e-bbd6-cd0451711026 | LocalDateTable_a879bf02-d46e-42c0-ad14-ca4fffe9b177 | spiga_Compras_SEL_StockVO[FechaDeCorte] | 7 | Date=3618b419-9fb0-440a-8d11-554d819056ad; Año=eda67d13-d27d-44bd-a6a5-4352a69bd3aa; NroMes=5880e57a-a478-4a91-9ae6-ec820c82d096; Mes=eeb85adf-aaf7-4c73-9de5-8afacdb2045f; NroTrimestre=1a54a4a5-e469-4bd0-9cc1-ec49b487e6c9; Trimestre=4b0bbd13-e8a4-4dac-83e7-c4672725bddc; Día=01e194fa-b64c-4255-9b53-a4e7978717fb | Uso técnico 7 |
| 49896979-1eda-43ee-a4e6-eeea50178eb6 | LocalDateTable_aaa88875-d2ac-4fc2-a385-a65ebcc25743 | CustodioCompras[Inicio de Mes] | 7 | Date=f6e41b53-13a0-4e6c-a0a7-61ac387c9459; Año=a4e99e04-2cc4-43c9-a91f-5028f18f4c6e; NroMes=68adb80d-6b14-4931-8a77-774f5c6dc36d; Mes=30fed833-f11b-415d-a5eb-4a5bd340f03e; NroTrimestre=61477b9a-5329-425e-92e7-a52bb52fb4fa; Trimestre=c338cf58-c044-43b9-86ce-dbb1307a8dc9; Día=187d3c11-11fe-486e-8d20-1ee56b041656 | Uso técnico 7 |
| 693fbdd5-0c09-40f1-a265-8a12d7ca59ca | LocalDateTable_bac0e2b5-91dd-4334-9173-92ef06c1a6fc | runt_final[#Fecha] | 7 | Date=2f24dca4-ac58-44c1-872f-991f7a74942c; Año=764d840d-d51a-4fdb-91a1-c01634a98232; NroMes=23b7958c-1d2f-4b96-9afa-681b3b897481; Mes=9884bce7-3007-4821-89e7-26a52a87b863; NroTrimestre=01c239fd-0498-4653-a6d3-42d7f89952c1; Trimestre=6b515949-ba44-4a10-9367-589a1d2f6334; Día=100251ef-fada-4967-9c03-ae5f9767cb77 | Uso técnico 7 |
| 75476f36-07df-4645-af4f-03115b107ad6 | LocalDateTable_c719db26-a888-463b-ac8f-b42854648c6b | Inventarios_VN[FechaFactura] | 7 | Date=2c70bac7-1c3d-4d4d-96a4-0cb3bc0438c5; Año=8d955352-e504-47c4-98e1-9aae11e43fae; NroMes=9c5dec11-fb62-43c9-abaa-af7202d611b3; Mes=9787dd85-6679-4b9c-a3ca-70e015c7b784; NroTrimestre=63fe6f73-c1ce-4e50-b95a-8abd5b1a9926; Trimestre=ebf63149-b995-459c-9bf1-478c03786979; Día=71006e66-23e9-46aa-8f42-61c683f2d7d5 | Uso técnico 7 |
| 5ecc7fc4-a4b3-47be-9118-0c5c642b6624 | LocalDateTable_e27c67c8-303b-4b92-a7df-0540b05cd583 | VO[FECHA FINAL] | 7 | Date=2e850e62-b249-46be-8bdc-a87dc56d8b16; Año=b1e32299-8993-41ce-a220-289754df4f6c; NroMes=30c821e1-1ed8-4457-b696-94e02c60d6ea; Mes=92a6d5e4-a2c1-4efd-8c75-d22174d91637; NroTrimestre=96214b3a-ad18-4483-a413-160145322717; Trimestre=750d640c-b7ce-44c5-833d-8b48887aa10b; Día=5b784e97-7249-4c87-ab8b-f79d3f1572db | Uso técnico 7 |
| e8d3d0bb-e0a8-4e92-9bac-5c1a8cbe1301 | LocalDateTable_ea517c7a-50b7-48bc-9421-fc41f51f92bd | FacturadosNoEntregadosVN_VO[Inicio De Mes] | 7 | Date=2145b02f-d8ef-48ef-9bf5-2ea0f6ae7baa; Año=83d7dc19-639b-4c95-a302-3eccd139d22c; NroMes=7f9e3e22-3307-4fc4-baa2-bdb5a62b75a1; Mes=1d0f473d-4bd8-415b-98e4-acb1db6b4c75; NroTrimestre=6be6d7a5-9cc4-4353-88b9-ffb71f4b16c4; Trimestre=5f368722-e135-4b42-ad26-c27aac46ae12; Día=4de64887-d26f-45c2-a6ed-db47d1ece08e | Uso técnico 7 |
| ad5b4a0b-eac3-4906-a16c-253e2782e3ee | LocalDateTable_f16a6e6f-bb75-4c23-8207-9ffe5540fd9d | CustodioCompras[FechaAsiento] | 7 | Date=fd08d65b-5b14-43a5-8c4d-c7a51bc7b51e; Año=80a40384-7665-4de0-839c-57fe818ed245; NroMes=7ffbac6a-0108-4fe4-960c-120491f1503c; Mes=b888f107-6adb-4e6e-afa4-0136e25465a5; NroTrimestre=80d13d19-c334-48af-82f8-9ea5035c5480; Trimestre=9f97b36b-4583-400f-bb27-40d3235d7d5c; Día=7a077799-d7f7-4af7-8e3e-484d82e78692 | Uso técnico 7 |
| e739cb78-02aa-4b6f-bd45-4b836ee611de | LocalDateTable_f1c833da-827f-486c-b595-4623a7dd3eac | FacturadosNoEntregadosVN_VO[Fecha nueva] | 7 | Date=ac0970ce-340a-4b05-b6bc-e9fc441f3dc2; Año=fe1d4d52-2f64-469e-a732-81aa4f21258c; NroMes=d3520ed1-c1e7-4ab3-8144-cff13705930f; Mes=9a5c7ede-d30b-4068-b48f-1146261b828c; NroTrimestre=f4751f9a-0582-425a-88b6-1f8aac65f717; Trimestre=920df447-8ceb-4649-b7a0-d9c945a3699d; Día=b7c6e8c9-a529-4c79-ad6b-dca008042973 | Uso técnico 7 |
| b097b806-979e-497a-9af5-48ab5593624e | LocalDateTable_f91e47a0-6ec9-4757-8b8c-194a67c9ebb7 | spiga_Compras_SEL_StockVO[FechaAlta] | 7 | Date=fedb0f43-eee5-4409-b4af-cebb072699cf; Año=2938f741-aa1a-4bd7-bfea-66495a2c8adf; NroMes=4289a65d-9be0-4576-b142-6c33983ff10d; Mes=bbe44f57-cc60-4a66-9995-50ae217181cd; NroTrimestre=44c16bdf-9a2a-4da5-89ec-c8514ad595f0; Trimestre=7ab5cb8b-5988-404b-a8ff-73c7a8750232; Día=8986d114-7fe9-47cd-8f89-6e68057d8b1d | Uso técnico 7 |

# 7. Medidas

Evidencia: `GC - Usados.SemanticModel/definition/tables/<Tabla>.tmdl`. Las expresiones completas están en el bloque de código al final de la sección.

| measure_id | Medida | Tabla | Formato | Usa | V | F | BK | D | Estado de uso | Nota |
|---|---|---|---|---|---|---|---|---|---|---|
| 9e1657e3-467e-43c3-94f2-f2caa75fd9f2 | #_Entregas | _Medidas | #,0 | entregas_totales[cantidad] | 42 | 0 | 8 | 13 | En uso | — |
| b258de1a-13c5-422e-9a22-e3c55d6f8537 | #_Precio | _Medidas | — | entregas_totales[valor] | 0 | 0 | 0 | 0 | Sin uso interno identificado | — |
| 0b499170-2a8c-4c7a-8f39-94fcbc1cc8e9 | #_Traspasos | _Medidas | #,0 | — | 36 | 0 | 10 | 17 | En uso | — |
| ceca235b-2cf0-4e49-806a-2c04224e4629 | %_ Mercado Nacional | _Medidas | 0.0%;-0.0%;0.0% | #_Entregas, #_Traspasos, #_Matrículas | 10 | 0 | 4 | 0 | En uso | — |
| beb20ded-a7e0-43cc-bb9d-b1dba97cbd1d | #_FacturadosNoEntregados | _Medidas | #,0 | FacturadosNoEntregadosVN_VO[vin Consignación], FacturadosNoEntregadosVN_VO[Cantidad] | 6 | 0 | 8 | 3 | En uso | — |
| a2c47fa4-3eba-463b-be85-8bb22e2e5b9d | #_Matrículas | _Medidas | #,0 | runt_final[Cantidad] | 4 | 0 | 4 | 2 | En uso | — |
| 26775b8c-dad8-4cd3-bb3e-bef1877d7e6c | #_Entregas + #_FacturadosNoEntregados | _Medidas | #,0 | #_Entregas, #_FacturadosNoEntregados | 4 | 0 | 8 | 2 | En uso | — |
| 1d167925-f931-45a5-a47e-af5835147b3c | #_InventarioDisponible | _Medidas | #,0 | Inventario VO[vin], Inventario VO[DescripcionCompraEstados], Inventario VO[UsoDestino], Inventario VO[pacto] | 4 | 0 | 8 | 1 | En uso | — |
| dbc77dbe-8c6f-404c-9585-8051632fcb77 | #_InventarioReserva | _Medidas | #,0 | Inventarios_VN[vin], Inventarios_VN[DescripcionCompraEstados], Inventarios_VN[pacto], Inventario VO[vin], Inventario VO[DescripcionCompraEstados], Inventario VO[pacto], CustodioCompras[vin], CustodioCompras[DescripcionEstadoCompra] | 4 | 0 | 8 | 1 | En uso | — |
| 35e0d29a-fcd4-4f56-8faa-3287e31434fe | #_InventarioCustodioCompras | _Medidas | #,0 | CustodioCompras[vin], CustodioCompras[DescripcionEstadoCompra], spiga_Compras_SEL_StockVO[vin], spiga_Compras_SEL_StockVO[DescripcionEstadoCompra] | 4 | 0 | 8 | 1 | En uso | — |
| a2cd8d21-0632-41bf-9eef-2be76879fab6 | #_InventarioPacto | _Medidas | #,0 | Inventarios_VN[pacto], Inventario VO[pacto] | 4 | 0 | 8 | 1 | En uso | — |
| 2f4f2409-2d10-493e-a32f-8fe1122299b7 | #_InventarioTotal | _Medidas | #,0 | #_InventarioDisponible, #_InventarioReserva, #_InventarioCustodioCompras, #_InventarioPacto | 8 | 0 | 8 | 3 | En uso | — |
| e8ccacf1-28cd-4a24-85b7-233d9cdcbc37 | #_InventarioMes | _Medidas | #,0.00 | #_InventarioTotal, #_Entregas + #_FacturadosNoEntregados | 8 | 0 | 8 | 1 | En uso | — |
| 579bce32-360f-4739-a9be-878773b9befb | #_SugeridoVentas | _Medidas | #,0 | #_Entregas, #_FacturadosNoEntregados, #_InventarioTotal | 6 | 0 | 8 | 0 | En uso | — |
| 5007c37f-f64f-4b96-b797-4bc74e9628d1 | #_InventarioMes Color | _Medidas | — | #_InventarioMes | 4 | 0 | 0 | 0 | En uso | — |
| 2d347c7d-7950-49d8-9f3a-468717b37da4 | #_SugeridoVentas Medida | _Medidas | 0 | #_Entregas, #_FacturadosNoEntregados, #_InventarioTotal | 0 | 0 | 0 | 1 | En uso | — |
| 127370d0-d0c7-4d82-a24f-9916f79d6515 | #_SugeridoVentas Medida Color | _Medidas | — | #_SugeridoVentas Medida | 4 | 0 | 0 | 0 | En uso | — |
| 3e50917d-180e-4c75-9f7b-e9379ab42ee8 | #_InventarioDías | _Medidas | #,0 | Inventario VO[Dias2], Inventarios_VN[Dias2] | 8 | 0 | 8 | 0 | En uso | — |
| 297a07e5-be7c-4951-9347-2f1095f5ad34 | #_EntregasUsados | _Medidas | 0 | #_Entregas | 0 | 0 | 0 | 0 | Sin uso interno identificado | — |
| 67ee374f-bf8e-4f73-80c4-9b438d2ecaf8 | #_EntregasUsados + #_FacturadosNoEntregadosUsados | _Medidas | #,0 | #_Entregas + #_FacturadosNoEntregados | 0 | 0 | 0 | 0 | Sin uso interno identificado | — |
| 860c28de-3c2f-4e86-9095-6d0a6403683c | #_Clientes | _Medidas | #,0 | entregas_totales[Llave Tercero] | 11 | 0 | 6 | 1 | En uso | — |
| 93754c3e-2c34-4ff4-8e95-da6270c8f09c | Fecha Max Actual | _Medidas | Short Date | Calendario[Fecha] | 0 | 0 | 0 | 11 | En uso | — |
| 62eab76b-d2c6-4548-aa12-fdcab04c9627 | Fecha Max Actual 1 | _Medidas | Short Date | Fecha Max Actual | 0 | 0 | 0 | 1 | En uso | — |
| aafa531b-d3a9-4176-b8b0-64fc5e73bca3 | Fecha Max Anterior | _Medidas | Short Date | Fecha Max Actual 1, Calendario[Fecha] | 0 | 0 | 0 | 4 | En uso | — |
| 1379e140-09a1-4ef6-bab9-1b780454be76 | #_TraspasosMesActual | _Medidas | #,0 | Fecha Max Actual, #_Traspasos, LinkTable[Fecha] | 0 | 0 | 0 | 2 | En uso | — |
| ee594c4a-22bb-44fe-961a-b61e89ffba72 | #_TraspasosMesAnterior | _Medidas | #,0 | Fecha Max Anterior, #_Traspasos, LinkTable[Fecha] | 0 | 0 | 0 | 1 | En uso | — |
| bc752e13-1606-4c90-9042-b4f11516c1ee | #_TraspasosPeriodoActVSPeriodoAnt | _Medidas | 0%;-0%;0% | #_TraspasosMesActual, #_TraspasosMesAnterior | 3 | 0 | 2 | 0 | En uso | — |
| 0d24569e-0bcd-401c-85db-8ddf3e639985 | #_TopDepartamento | _Medidas | — | LinkTable[Departamento Final], #_Traspasos | 2 | 0 | 0 | 1 | En uso | — |
| f2f0f620-67ab-4a08-b077-5dd472f8706a | #_TopDepartamentoParticipación | _Medidas | #,0%;-#,0%;#,0% | #_TopDepartamento, #_Traspasos, LinkTable[Departamento Final] | 2 | 0 | 2 | 0 | En uso | — |
| fb6c8bcd-d537-4409-9c08-505c921b85a4 | #_TopMarca | _Medidas | — | LinkTable[Marca Final], #_Traspasos | 2 | 0 | 0 | 1 | En uso | — |
| 45ea3238-ff62-471f-b2e6-75c8931a7c93 | #_TopMarcaParticipación | _Medidas | #,0%;-#,0%;#,0% | #_TopMarca, #_Traspasos, LinkTable[Marca Final] | 2 | 0 | 2 | 0 | En uso | — |
| 0b92041a-ddc0-4713-af47-9d0d6af4f538 | #_TopSegmento | _Medidas | — | LinkTable[Segmento], #_Traspasos | 2 | 0 | 0 | 1 | En uso | — |
| 6b2fc40c-63c8-49c9-901a-7053ebff151d | #_TopSegmentoParticipación | _Medidas | 0%;-0%;0% | #_TopSegmento, #_Traspasos, LinkTable[Segmento] | 2 | 0 | 2 | 0 | En uso | — |
| 4531b166-3e72-4426-8ec1-b879269fec24 | #_TopCombustible | _Medidas | — | LinkTable[Combustible Final], #_Traspasos | 2 | 0 | 0 | 1 | En uso | — |
| c9f4c39b-f413-4680-a318-8a7202d5fafd | #_TopCombustibleParticipación | _Medidas | 0%;-0%;0% | #_TopCombustible, #_Traspasos, LinkTable[Combustible Final] | 2 | 0 | 2 | 0 | En uso | — |
| 65212496-f57b-471b-aca6-7e5a4c6b4868 | #_TraspasosAñoActual | _Medidas | 0 | Fecha Max Actual, #_Traspasos, LinkTable[Fecha] | 0 | 0 | 0 | 1 | En uso | — |
| 55d50c30-66a7-42f3-af70-ed42215de781 | #_TraspasosAñoAnterior | _Medidas | 0 | Fecha Max Actual, #_Traspasos, LinkTable[Fecha] | 0 | 0 | 0 | 1 | En uso | — |
| 5e8bb650-9d94-4a77-8a98-89a4755ddb4d | #_TraspasosTituloAñoAnteriorVSAñoActual | _Medidas | — | Fecha Max Actual | 3 | 0 | 0 | 0 | En uso | — |
| d2f92b03-d8c7-46f5-90a6-fc667f800482 | #_TraspasosAñoVS | _Medidas | — | #_TraspasosAñoActual, #_TraspasosAñoAnterior | 3 | 0 | 2 | 0 | En uso | — |
| e389e133-ef9d-485a-843a-49925e37faed | #_TraspasosTituloMesAnteriorVSMesActual | _Medidas | — | Fecha Max Actual, Fecha Max Anterior | 3 | 0 | 0 | 0 | En uso | — |
| edf2f946-8a81-4e7b-a5af-10f4c133d7c4 | #_TopMarcaGamaEntregas1 | _Medidas | — | LinkTable[Marca Final], LinkTable[Gama Final], #_Entregas | 2 | 0 | 2 | 0 | En uso | — |
| 6bee9f2a-c369-4a48-a3c6-850ca42e9b20 | #_TopMarcaGamaEntregas2 | _Medidas | — | LinkTable[Marca Final], LinkTable[Gama Final], #_Entregas | 2 | 0 | 2 | 0 | En uso | — |
| 2bbd4bdb-3f08-43e8-8ae4-07eab6ef961d | #_TopMarcaGamaEntregas3 | _Medidas | — | LinkTable[Marca Final], LinkTable[Gama Final], #_Entregas | 2 | 0 | 2 | 0 | En uso | — |
| 7babb538-d355-4773-95c3-dc55a33fe064 | #_TopMarcaGamaEntregas4 | _Medidas | — | LinkTable[Marca Final], LinkTable[Gama Final], #_Entregas | 2 | 0 | 2 | 0 | En uso | — |
| 5dc50ec6-ea42-46de-bdef-c01b84d5f748 | #_TopMarcaGamaEntregas5 | _Medidas | — | LinkTable[Marca Final], LinkTable[Gama Final], #_Entregas | 2 | 0 | 2 | 0 | En uso | — |
| d3a24e4d-9357-4a2d-b1ad-077e326771a3 | #_TraspasosMesActualAñoAnterior | _Medidas | 0 | Fecha Max Actual, #_Traspasos, LinkTable[Fecha] | 0 | 0 | 0 | 1 | En uso | — |
| 55e97095-1cb3-4a0f-86e4-42ee1b07190a | #_TraspasosTituloMesActVSAñoAnt | _Medidas | — | Fecha Max Actual, Fecha Max Anterior | 2 | 0 | 0 | 0 | En uso | — |
| ef7ad325-c5bb-4a5a-829f-2ca82e1b1bbb | #_TraspasosMesActualVSMesAñoAnterior | _Medidas | — | #_TraspasosMesActual, #_TraspasosMesActualAñoAnterior | 2 | 0 | 0 | 0 | En uso | — |
| 8d9f193b-a6d0-4d06-83d3-ed75a7b63545 | #_TraspasosAñoAnteriorHastaFechaActual | _Medidas | 0 | Fecha Max Actual, #_Traspasos, LinkTable[Fecha] | 0 | 0 | 0 | 0 | Sin uso interno identificado | — |
| 4a3b6b11-5d7c-4595-9216-13df6fed2adb | #_TraspasosAñoActualHastaFechaActual | _Medidas | 0 | Fecha Max Actual, #_Traspasos, LinkTable[Fecha] | 0 | 0 | 0 | 0 | Sin uso interno identificado | — |
| c906e80b-9b1a-4b9f-a114-b48a75666333 | #_Recurrencia | _Medidas | 0.0 | #_Entregas, #_Clientes | 2 | 0 | 2 | 0 | En uso | — |
| dd3ccf1c-c031-4306-b592-bfb2c093f8ff | #_RecurrenciaDías | _Medidas | #,0 | Tercero[Promedio Días] | 5 | 0 | 6 | 0 | En uso | — |
| f14d0cfe-57c8-4f88-a284-1e4f3eb88973 | #_MesVisitaHoy | _Medidas | #,0 | Tercero[Última Visita a Hoy] | 5 | 0 | 6 | 0 | En uso | — |
| b0c9c268-d763-42ac-8369-2ceed8dffca8 | #_ Mercado Nacional | _Medidas | #,0 | #_Traspasos, #_Matrículas | 8 | 0 | 4 | 0 | En uso | — |
| 0677e385-7714-4ca5-b150-f9868712cf5e | #_EntregasMesAnterior | _Medidas | #,0 | Fecha Max Anterior, #_Entregas, LinkTable[Fecha] | 2 | 0 | 0 | 1 | En uso | — |
| 939bc9ba-bda8-41af-bbae-6f2cbd4f4ea0 | #_EntregasMesActual | _Medidas | #,0 | Fecha Max Actual, #_Entregas, LinkTable[Fecha] | 2 | 0 | 0 | 1 | En uso | — |
| 4bff6926-7791-42cc-9305-3de18b06f558 | #_EntregasMesActVSMesAnt | _Medidas | #,0%;-#,0%;#,0% | #_EntregasMesActual, #_EntregasMesAnterior | 2 | 0 | 0 | 0 | En uso | — |

```dax
-- _Medidas[#_Entregas]
SUM(entregas_totales[Cantidad])

/*
DISTINCTCOUNTNOBLANK(FacturadosNoEntregadosVN_VO[vin Consignación])
+SUM(entregas_totales[Cantidad])
+SUM(FacturadosNoEntregadosVN_VO[Cantidad])*/

-- _Medidas[#_Precio]
SUM(entregas_totales[valor]) ---- + SUM(Inventario_VO[valorCompra]) + SUM(Inventarios_VN[valorcompra])

-- _Medidas[#_Traspasos]
COUNTROWS(VO)


/*
CALCULATE(
    SUM('VO'),
    USERELATIONSHIP(
        'LinkTable'[Llave VO],
        'VO - Excluyente'[Llave VO]
    )
)
CALCULATE( DISTINCTCOUNT('Trámites'[id]), FILTER('Trámites',[estado_actual]="Finalizado"||[estado_actual]="Aprobado Runt"))*/

-- _Medidas[%_ Mercado Nacional]
DIVIDE([#_Entregas],[#_Traspasos]+[#_Matrículas])

-- _Medidas[#_FacturadosNoEntregados]
DISTINCTCOUNTNOBLANK(FacturadosNoEntregadosVN_VO[vin Consignación])
+SUM(FacturadosNoEntregadosVN_VO[Cantidad])

-- _Medidas[#_Matrículas]
SUM('runt_final'[Cantidad])
/*
CALCULATE(
    SUM('runt_final'[Cantidad]),
    USERELATIONSHIP(
        'LinkTable'[Llave Runt],
        'runt_final'[Llave Runt]
    )
)*/

-- _Medidas[#_Entregas + #_FacturadosNoEntregados]
[#_Entregas]+[#_FacturadosNoEntregados]

-- _Medidas[#_InventarioDisponible]
/*
CALCULATE(DISTINCTCOUNT(Inventarios_VN[vin]),Inventarios_VN[DescripcionCompraEstados]="Disponible", Inventarios_VN[UsoDestino]<>"En Consignacion", Inventarios_VN[UsoDestino]<>"En Consignación Concesionarios",Inventarios_VN[UsoDestino]<>"Custodia",Inventarios_VN[pacto]=BLANK())
+*/

CALCULATE(DISTINCTCOUNT('Inventario VO'[vin]),'Inventario VO'[DescripcionCompraEstados]="Disponible",'Inventario VO'[UsoDestino]<>"Fuera de Standar",'Inventario VO'[pacto]=BLANK())

/*CALCULATE(DISTINCTCOUNT(Inventario_VO[vin]),Inventario_VO[DescripcionCompraEstados]="Disponible",Inventario_VO[UsoDestino]<>"Fuera de Standar",Inventario_VO[pacto]=BLANK())

-- _Medidas[#_InventarioReserva]
CALCULATE(DISTINCTCOUNT(Inventarios_VN[vin]),Inventarios_VN[DescripcionCompraEstados]="Reservado",Inventarios_VN[pacto]=BLANK() )
+CALCULATE(DISTINCTCOUNT('Inventario VO'[vin]),'Inventario VO'[DescripcionCompraEstados]="Reservado",'Inventario VO'[pacto]=BLANK())
+CALCULATE(DISTINCTCOUNT(CustodioCompras[VIN]),CustodioCompras[DescripcionEstadoCompra]="Reservado")

-- _Medidas[#_InventarioCustodioCompras]
CALCULATE(count(CustodioCompras[VIN]),CustodioCompras[DescripcionEstadoCompra]<>"Reservado")+ CALCULATE(COUNT(spiga_Compras_SEL_StockVO[vin]),spiga_Compras_SEL_StockVO[DescripcionEstadoCompra]<>"Reservado") 

-- _Medidas[#_InventarioPacto]
if(SUM(Inventarios_VN[pacto])+SUM('Inventario VO'[pacto])=0,BLANK(),SUM(Inventarios_VN[pacto])+SUM('Inventario VO'[pacto]))

-- _Medidas[#_InventarioTotal]
[#_InventarioDisponible]+[#_InventarioReserva]+[#_InventarioCustodioCompras]+[#_InventarioPacto]

-- _Medidas[#_InventarioMes]
DIVIDE([#_InventarioTotal],[#_Entregas + #_FacturadosNoEntregados])

-- _Medidas[#_SugeridoVentas]
var _1 = [#_Entregas]+[#_FacturadosNoEntregados]*1
                      var _2 = [#_InventarioTotal]
                      var _3= _1-_2
                      return IF(_3<0,0,_3)

-- _Medidas[#_InventarioMes Color]
var _1 = IF([#_InventarioMes]=BLANK(),"#B8D4F8",
                       IF([#_InventarioMes]>1.5 ,"#F5C9CD",
                       IF([#_InventarioMes]>=1 && [#_InventarioMes]<=1.5 ,"#E1FFE1",
                       IF([#_InventarioMes]<1 ,"#FFFFC5"))))
RETURN _1

-- _Medidas[#_SugeridoVentas Medida]
var _1 = [#_Entregas]+[#_FacturadosNoEntregados]*1
                      var _2 = [#_InventarioTotal]
                      return _1-_2

-- _Medidas[#_SugeridoVentas Medida Color]
IF([#_SugeridoVentas Medida]<0,"#F5C9CD","#76ABF1")

-- _Medidas[#_InventarioDías]
AVERAGE('Inventario VO'[Dias2])+AVERAGE(Inventarios_VN[Dias2])

-- _Medidas[#_EntregasUsados]
CALCULATE([#_Entregas],FILTER(LinkTable,[Tipo]="Usados"))

-- _Medidas[#_EntregasUsados + #_FacturadosNoEntregadosUsados]
CALCULATE([#_Entregas + #_FacturadosNoEntregados],FILTER(LinkTable,[Tipo]="Usados"))

-- _Medidas[#_Clientes]
DISTINCTCOUNTNOBLANK(entregas_totales[Llave Tercero])
----+ DISTINCTCOUNTNOBLANK(FacturadosNoEntregadosVN_VO[Llave Tercero])

-- _Medidas[Fecha Max Actual]
CALCULATE(MAX('Calendario'[Fecha]))

-- _Medidas[Fecha Max Actual 1]
DATE(YEAR([Fecha Max Actual]),MONTH([Fecha Max Actual]),1)

-- _Medidas[Fecha Max Anterior]
VAR FechaActual = [Fecha Max Actual 1]
RETURN
    CALCULATE(
        MAX('Calendario'[Fecha]),
        FILTER(
            ALL('Calendario'),
            'Calendario'[Fecha] < FechaActual
        )
    )

-- _Medidas[#_TraspasosMesActual]
VAR FechaF = FORMAT([Fecha Max Actual], "DD/MM/YYYY")
VAR R =
    CALCULATE(
        [#_Traspasos],
    REMOVEFILTERS(
        'LinkTable'[Fecha]
    ),  YEAR('LinkTable'[Fecha])=YEAR(FechaF)&&
            MONTH('LinkTable'[Fecha]) = MONTH(FechaF) -- Compara con el primer día del mes anterior
        )

RETURN R

-- _Medidas[#_TraspasosMesAnterior]
VAR FechaF = [Fecha Max Anterior]
VAR AnoF = YEAR(FechaF)
VAR MesF = MONTH(FechaF)
RETURN
    CALCULATE(
        [#_Traspasos],
        REMOVEFILTERS('Calendario'),
        REMOVEFILTERS('LinkTable'[Fecha]),
        YEAR('LinkTable'[Fecha]) = AnoF,
        MONTH('LinkTable'[Fecha]) = MesF
    )

-- _Medidas[#_TraspasosPeriodoActVSPeriodoAnt]
DIVIDE([#_TraspasosMesActual]-[#_TraspasosMesAnterior],[#_TraspasosMesAnterior])

-- _Medidas[#_TopDepartamento]
VAR TablaDepartamentos =
    FILTER(
        ADDCOLUMNS(
            ALLSELECTED('LinkTable'[Departamento Final]),
            "@Traspasos", CALCULATE([#_Traspasos])
        ),
        'LinkTable'[Departamento Final] <> "N/A"
            && NOT ISBLANK('LinkTable'[Departamento Final])
    )
VAR TopDepartamento =
    TOPN(
        1,
        TablaDepartamentos,
        [@Traspasos], DESC,
        'LinkTable'[Departamento Final], ASC
    )
RETURN
    CONCATENATEX(
        TopDepartamento,
        'LinkTable'[Departamento Final],
        ", "
    )

-- _Medidas[#_TopDepartamentoParticipación]
VAR DepartamentoTop = [#_TopDepartamento]
VAR Traspasos = CALCULATE(
        [#_Traspasos],
        FILTER(
            ALL('LinkTable'[Departamento Final]),
            'LinkTable'[Departamento Final] = DepartamentoTop
        )
    )
RETURN DIVIDE(traspasos,[#_Traspasos])

-- _Medidas[#_TopMarca]
VAR TablaMarcas =
    FILTER(
        ADDCOLUMNS(
            ALLSELECTED('LinkTable'[Marca Final]),
            "@Traspasos", CALCULATE([#_Traspasos])
        ),
        'LinkTable'[Marca Final] <> "N/A"
            && NOT ISBLANK('LinkTable'[Marca Final])
    )
VAR TopMarca =
    TOPN(
        1,
        TablaMarcas,
        [@Traspasos], DESC,
        'LinkTable'[Marca Final], ASC
    )
RETURN
    CONCATENATEX(
        TopMarca,
        'LinkTable'[Marca Final],
        ", "
    )

-- _Medidas[#_TopMarcaParticipación]
VAR DepartamentoTop = [#_TopMarca]
VAR Traspasos = CALCULATE(
        [#_Traspasos],
        FILTER(
            ALL('LinkTable'[Marca Final]),
            'LinkTable'[Marca Final] = DepartamentoTop
        )
    )
RETURN DIVIDE(traspasos,[#_Traspasos])

-- _Medidas[#_TopSegmento]
VAR TablaMarcas =
    FILTER(
        ADDCOLUMNS(
            ALLSELECTED('LinkTable'[Segmento]),
            "@Traspasos", CALCULATE([#_Traspasos])
        ),
        'LinkTable'[Segmento] <> "N/A"
            && NOT ISBLANK('LinkTable'[Segmento])
    )
VAR TopMarca =
    TOPN(
        1,
        TablaMarcas,
        [@Traspasos], DESC,
        'LinkTable'[Segmento], ASC
    )
RETURN
    CONCATENATEX(
        TopMarca,
        'LinkTable'[Segmento],
        ", "
    )

-- _Medidas[#_TopSegmentoParticipación]
VAR DepartamentoTop = [#_TopSegmento]
VAR Traspasos = CALCULATE(
        [#_Traspasos],
        FILTER(
            ALL('LinkTable'[Segmento]),
            'LinkTable'[Segmento] = DepartamentoTop
        )
    )
RETURN DIVIDE(traspasos,[#_Traspasos])

-- _Medidas[#_TopCombustible]
VAR TablaMarcas =
    FILTER(
        ADDCOLUMNS(
            ALLSELECTED('LinkTable'[Combustible Final]),
            "@Traspasos", CALCULATE([#_Traspasos])
        ),
        'LinkTable'[Combustible Final] <> "N/A"
            && NOT ISBLANK('LinkTable'[Combustible Final])
    )
VAR TopMarca =
    TOPN(
        1,
        TablaMarcas,
        [@Traspasos], DESC,
        'LinkTable'[Combustible Final], ASC
    )
RETURN
    CONCATENATEX(
        TopMarca,
        'LinkTable'[Combustible Final],
        ", "
    )

-- _Medidas[#_TopCombustibleParticipación]
VAR DepartamentoTop = [#_TopCombustible]
VAR Traspasos = CALCULATE(
        [#_Traspasos],
        FILTER(
            ALL('LinkTable'[Combustible Final]),
            'LinkTable'[Combustible Final] = DepartamentoTop
        )
    )
RETURN DIVIDE(traspasos,[#_Traspasos])

-- _Medidas[#_TraspasosAñoActual]
VAR FechaF = FORMAT([Fecha Max Actual], "DD/MM/YYYY")
VAR R =
    CALCULATE(
        [#_Traspasos],
    REMOVEFILTERS(
        'LinkTable'[Fecha]
    ),  YEAR('LinkTable'[Fecha])<=YEAR(FechaF)
        )

RETURN R

-- _Medidas[#_TraspasosAñoAnterior]
VAR FechaF = [Fecha Max Actual]
VAR AnoF = YEAR(FechaF)-1
VAR R =
    CALCULATE(
        [#_Traspasos],
        REMOVEFILTERS('LinkTable'[Fecha]),
        REMOVEFILTERS('Calendario'),
        YEAR('LinkTable'[Fecha]) = AnoF
        )

RETURN
    R

-- _Medidas[#_TraspasosTituloAñoAnteriorVSAñoActual]
YEAR([Fecha Max Actual]) &" vs " & YEAR([Fecha Max Actual])-1

-- _Medidas[#_TraspasosAñoVS]
DIVIDE([#_TraspasosAñoActual]-[#_TraspasosAñoAnterior],[#_TraspasosAñoAnterior])

-- _Medidas[#_TraspasosTituloMesAnteriorVSMesActual]
UPPER(LEFT(FORMAT([Fecha Max Actual], "mmmm"), 1)) &
LOWER(MID(FORMAT([Fecha Max Actual], "mmmm"), 2, LEN(FORMAT([Fecha Max Actual], "mmmm")))) &
" " & YEAR([Fecha Max Actual]) &
" vs " &
UPPER(LEFT(FORMAT([Fecha Max Anterior], "mmmm"), 1)) &
LOWER(MID(FORMAT([Fecha Max Anterior], "mmmm"), 2, LEN(FORMAT([Fecha Max Anterior], "mmmm")))) &
" " & YEAR([Fecha Max Anterior])

-- _Medidas[#_TopMarcaGamaEntregas1]
VAR TablaMarcaGama =
    FILTER(
        ADDCOLUMNS(
            SUMMARIZE(
                ALLSELECTED('LinkTable'),
                'LinkTable'[Marca Final],
                'LinkTable'[Gama Final]
            ),
            "@Entregas", CALCULATE([#_Entregas])
        ),
        'LinkTable'[Marca Final] <> "N/A"
            && NOT ISBLANK('LinkTable'[Marca Final])
            && 'LinkTable'[Gama Final] <> "N/A"
            && NOT ISBLANK('LinkTable'[Gama Final])
    )
VAR TopMarcaGama =
    TOPN(
        1,
        TablaMarcaGama,
        [@Entregas], DESC,
        'LinkTable'[Marca Final], ASC,
        'LinkTable'[Gama Final], ASC
    )
RETURN
    CONCATENATEX(
        TopMarcaGama,
        'LinkTable'[Marca Final] & " " & 'LinkTable'[Gama Final],
        ", "
    )

-- _Medidas[#_TopMarcaGamaEntregas2]
VAR TablaMarcaGama =
    FILTER(
        ADDCOLUMNS(
            SUMMARIZE(
                ALLSELECTED('LinkTable'),
                'LinkTable'[Marca Final],
                'LinkTable'[Gama Final]
            ),
            "@Entregas", CALCULATE([#_Entregas])
        ),
        'LinkTable'[Marca Final] <> "N/A"
            && NOT ISBLANK('LinkTable'[Marca Final])
            && 'LinkTable'[Gama Final] <> "N/A"
            && NOT ISBLANK('LinkTable'[Gama Final])
    )
VAR TopMarcaGama =
    TOPN(
        2,
        TablaMarcaGama,
        [@Entregas], DESC,
        'LinkTable'[Marca Final], ASC,
        'LinkTable'[Gama Final], ASC
    )
VAR SegundaMarcaGama =
    TOPN(
        1,
        TopMarcaGama,
        [@Entregas], ASC,
        'LinkTable'[Marca Final], DESC,
        'LinkTable'[Gama Final], DESC
    )
RETURN
    CONCATENATEX(
        SegundaMarcaGama,
        'LinkTable'[Marca Final] & " " & 'LinkTable'[Gama Final],
        ", "
    )

-- _Medidas[#_TopMarcaGamaEntregas3]
VAR TablaMarcaGama =
    FILTER(
        ADDCOLUMNS(
            SUMMARIZE(
                ALLSELECTED('LinkTable'),
                'LinkTable'[Marca Final],
                'LinkTable'[Gama Final]
            ),
            "@Entregas", CALCULATE([#_Entregas])
        ),
        'LinkTable'[Marca Final] <> "N/A"
            && NOT ISBLANK('LinkTable'[Marca Final])
            && 'LinkTable'[Gama Final] <> "N/A"
            && NOT ISBLANK('LinkTable'[Gama Final])
    )
VAR TopMarcaGama =
    TOPN(
        3,
        TablaMarcaGama,
        [@Entregas], DESC,
        'LinkTable'[Marca Final], ASC,
        'LinkTable'[Gama Final], ASC
    )
VAR TerceraMarcaGama =
    TOPN(
        1,
        TopMarcaGama,
        [@Entregas], ASC,
        'LinkTable'[Marca Final], DESC,
        'LinkTable'[Gama Final], DESC
    )
RETURN
    CONCATENATEX(
        TerceraMarcaGama,
        'LinkTable'[Marca Final] & " " & 'LinkTable'[Gama Final],
        ", "
    )

-- _Medidas[#_TopMarcaGamaEntregas4]
VAR TablaMarcaGama =
    FILTER(
        ADDCOLUMNS(
            SUMMARIZE(
                ALLSELECTED('LinkTable'),
                'LinkTable'[Marca Final],
                'LinkTable'[Gama Final]
            ),
            "@Entregas", CALCULATE([#_Entregas])
        ),
        'LinkTable'[Marca Final] <> "N/A"
            && NOT ISBLANK('LinkTable'[Marca Final])
            && 'LinkTable'[Gama Final] <> "N/A"
            && NOT ISBLANK('LinkTable'[Gama Final])
    )
VAR TopMarcaGama =
    TOPN(
        4,
        TablaMarcaGama,
        [@Entregas], DESC,
        'LinkTable'[Marca Final], ASC,
        'LinkTable'[Gama Final], ASC
    )
VAR CuartaMarcaGama =
    TOPN(
        1,
        TopMarcaGama,
        [@Entregas], ASC,
        'LinkTable'[Marca Final], DESC,
        'LinkTable'[Gama Final], DESC
    )
RETURN
    CONCATENATEX(
        CuartaMarcaGama,
        'LinkTable'[Marca Final] & " " & 'LinkTable'[Gama Final],
        ", "
    )

-- _Medidas[#_TopMarcaGamaEntregas5]
VAR TablaMarcaGama =
    FILTER(
        ADDCOLUMNS(
            SUMMARIZE(
                ALLSELECTED('LinkTable'),
                'LinkTable'[Marca Final],
                'LinkTable'[Gama Final]
            ),
            "@Entregas", CALCULATE([#_Entregas])
        ),
        'LinkTable'[Marca Final] <> "N/A"
            && NOT ISBLANK('LinkTable'[Marca Final])
            && 'LinkTable'[Gama Final] <> "N/A"
            && NOT ISBLANK('LinkTable'[Gama Final])
    )
VAR TopMarcaGama =
    TOPN(
        5,
        TablaMarcaGama,
        [@Entregas], DESC,
        'LinkTable'[Marca Final], ASC,
        'LinkTable'[Gama Final], ASC
    )
VAR QuintaMarcaGama =
    TOPN(
        1,
        TopMarcaGama,
        [@Entregas], ASC,
        'LinkTable'[Marca Final], DESC,
        'LinkTable'[Gama Final], DESC
    )
RETURN
    CONCATENATEX(
        QuintaMarcaGama,
        'LinkTable'[Marca Final] & " " & 'LinkTable'[Gama Final],
        ", "
    )

-- _Medidas[#_TraspasosMesActualAñoAnterior]
VAR FechaF = [Fecha Max Actual]
VAR AnoF = YEAR(FechaF)-1
VAR MesF = MONTH(FechaF)
VAR R =
    CALCULATE(
        [#_Traspasos],
        REMOVEFILTERS('LinkTable'[Fecha]),
        REMOVEFILTERS('Calendario'),
            YEAR('LinkTable'[Fecha]) = AnoF
               , MONTH('LinkTable'[Fecha]) = MesF
        )

RETURN
    R

-- _Medidas[#_TraspasosTituloMesActVSAñoAnt]
UPPER(LEFT(FORMAT([Fecha Max Actual], "mmmm"), 1)) &
LOWER(MID(FORMAT([Fecha Max Actual], "mmmm"), 2, LEN(FORMAT([Fecha Max Actual], "mmmm")))) &
" " & YEAR([Fecha Max Actual]) &
" vs " &
UPPER(LEFT(FORMAT([Fecha Max Actual], "mmmm"), 1)) &
LOWER(MID(FORMAT([Fecha Max Actual], "mmmm"), 2, LEN(FORMAT([Fecha Max Anterior], "mmmm")))) &
" " & YEAR([Fecha Max Actual])-1

-- _Medidas[#_TraspasosMesActualVSMesAñoAnterior]
DIVIDE([#_TraspasosMesActual]-[#_TraspasosMesActualAñoAnterior],[#_TraspasosMesActualAñoAnterior])

-- _Medidas[#_TraspasosAñoAnteriorHastaFechaActual]
VAR FechaF = [Fecha Max Actual]
VAR AnoF = YEAR(FechaF)-1
VAR FechaAnt = DATE(AnoF,MONTH([Fecha Max Actual]),DAY([Fecha Max Actual]))
VAR R =
    CALCULATE(
        [#_Traspasos],
        REMOVEFILTERS('LinkTable'[Fecha]),
        REMOVEFILTERS('Calendario'),
            YEAR('LinkTable'[Fecha]) = AnoF ,
            'LinkTable'[Fecha]<=FechaAnt
        )

RETURN
    R

-- _Medidas[#_TraspasosAñoActualHastaFechaActual]
VAR FechaF = [Fecha Max Actual]
VAR AnoF = YEAR(FechaF)
VAR FechaAnt = DATE(AnoF,MONTH([Fecha Max Actual]),DAY([Fecha Max Actual]))
VAR R =
    CALCULATE(
        [#_Traspasos],
        REMOVEFILTERS('LinkTable'[Fecha]),
        FILTER(
            ALL('LinkTable'),
            YEAR('LinkTable'[Fecha]) = AnoF &&
            'LinkTable'[Fecha]<=FechaAnt
        )
    )
RETURN
    R

-- _Medidas[#_Recurrencia]
DIVIDE([#_Entregas],[#_Clientes])---AVERAGE(Tercero[Entregas])

-- _Medidas[#_RecurrenciaDías]
AVERAGE(Tercero[Promedio Días])

-- _Medidas[#_MesVisitaHoy]
AVERAGE(Tercero[Última Visita a Hoy])

-- _Medidas[#_ Mercado Nacional]
[#_Traspasos]+[#_Matrículas]

-- _Medidas[#_EntregasMesAnterior]
VAR FechaF = [Fecha Max Anterior]
VAR AnoF = YEAR(FechaF)
VAR MesF = MONTH(FechaF)
VAR R =
    CALCULATE(
        [#_Entregas],
        REMOVEFILTERS('LinkTable'[Fecha]),
        REMOVEFILTERS('Calendario'),
            YEAR('LinkTable'[Fecha]) = AnoF,
                MONTH('LinkTable'[Fecha]) = MesF
        )

RETURN
    R

-- _Medidas[#_EntregasMesActual]
VAR FechaF = FORMAT([Fecha Max Actual], "DD/MM/YYYY")
VAR R =
    CALCULATE(
        [#_Entregas],
    REMOVEFILTERS(
        'LinkTable'[Fecha]
    ),  YEAR('LinkTable'[Fecha])=YEAR(FechaF)&&
            MONTH('LinkTable'[Fecha]) = MONTH(FechaF) -- Compara con el primer día del mes anterior
        )

RETURN R

-- _Medidas[#_EntregasMesActVSMesAnt]
DIVIDE([#_EntregasMesActual]-[#_EntregasMesAnterior],[#_EntregasMesAnterior])
```

# 8. Páginas

Evidencia: `GC - Usados.Report/definition/pages/<page_id>/page.json`.

| page_id | Página | Orden | Visibilidad | Tamaño | Ajuste | Fondo | Tipo | Visuales |
|---|---|---:|---|---|---|---|---|---:|
| 0ccb8fde81311cc47ce7 | Análisis de Mercado - Finandina A | 1 | Oculta | 1300×1200 | FitToPage | #F6F6F5 | Normal | 27 |
| 7969fdead720b5ad9044 | Análisis de Mercado - Finandina | 2 | Visible | 1280×720 | FitToPage | #F6F6F5 | Normal | 28 |
| 7d10678b1286f2e06dcc | Entregas/Inventario B | 3 | Oculta | 1300×1500 | FitToPage | #F6F6F5 | Normal | 29 |
| dce4b60237b79978e8a5 | Entregas/Inventario | 4 | Visible | 1280×720 | FitToPage | #F6F6F5 | Normal | 32 |
| 0fb25469bde0887f2205 | Clientes C | 5 | Oculta | 1300×1200 | FitToPage | #F6F6F5 | Default | 26 |
| 3095349bcb0e2043a100 | Clientes | 6 | Visible | 1280×720 | FitToPage | #F6F6F5 | Normal | 37 |
| 4e9f4a91a6156f3ae9cb | Comparativa D | 7 | Oculta | 1300×1500 | FitToPage | #F6F6F5 | Normal | 29 |
| 142283710a501749aa2c | Comparativa | 8 | Visible | 1280×720 | FitToPage | #F6F6F5 | Normal | 44 |
| bfa9c0bd4af4d1694b26 | General - Finandina | 9 | Oculta | 1280×720 | FitToPage | #F6F6F5 | Normal | 19 |

**Páginas referenciadas que no existen:**

| page_id | Bookmarks que la usan | Botones que navegan a ella |
|---|---|---|
| 9630eb975328dbb52d75 | — | 3cb9cebd7034286e9985 · Precio; 43f074d8496e010ad9c6 · Inventario; 53b8efb0ec6bcb976b06 · Días; 694ee495cee0300a1d79 · General; 9d81f1453b09e08c0366 · Marca; eac651da13ae507b8926 · Tendencia; fd54952bc00d075de45e · Gamas; 3b8e47223c907629b807 · Detalle; 7bf7d3b5b05a550ce3a4 · Inventario; b0ab326766b14c79844b · Gamas; f5ecf56f97a068555988 · General; 3c8d2fa392847015338c · Tendencia; a3cdf1f28a9d62664545 · Días; 61e78b375d9ee51d0684 · Inventario; 624dc02ea8b5c3c08ed2 · Inventario; adc3d1586cc664704968 · Gamas |

# 9. Visuales

Evidencia: `GC - Usados.Report/definition/pages/<page_id>/visuals/<visual_id>/visual.json`. Posición y tamaño en píxeles enteros del lienzo.

Por cada página hay dos tablas: la primera dice **qué es y dónde está** cada visual (una fila por visual); la segunda, **qué datos usa** (una fila por campo). Clases: «Con binding válido» = muestra datos y todos sus campos existen; «Decorativo» = imagen, forma o texto sin datos; «Botón/acción»; «Referencia rota» = algún campo de datos apunta a una entidad que no existe, por lo que el visual no puede dibujarse. Un «Formato huérfano» es una regla de formato (colores por categoría, formato condicional) que apunta a una entidad inexistente: no impide que el visual funcione y no lo convierte en referencia rota.

## 9.1 Análisis de Mercado - Finandina A (`0ccb8fde81311cc47ce7`) — 27 visuales

| visual_id | Nombre | Tipo | Oculto | x | y | Ancho | Alto | z | Grupo | Clase | Formato huérfano | Estado de uso |
|---|---|---|---|---:|---:|---:|---:|---:|---|---|---|---|
| 05a17232d0a200b1337a | Traspasos | card | No | 14 | 164 | 160 | 80 | 4000 | — | Con binding válido | No | En uso |
| 191c2a35324a817aacfd | Traspasos por Segmento | pieChart | No | 8 | 862 | 462 | 264 | 24000 | — | Con binding válido | No | En uso |
| 38200ed46968c9ce2b50 | Segmentación: LinkTable[Marca] | slicer | No | 161 | 80 | 99 | 71 | 9000 | — | Con binding válido | No | En uso |
| 445ddb3149f7a21a790b | Traspasos por Marca y Línea | clusteredBarChart | No | 721 | 532 | 568 | 324 | 23000 | — | Con binding válido | No | En uso |
| 463f57c6d417beee4353 | Departamento Líder | card | No | 601 | 164 | 184 | 80 | 14000 | — | Con binding válido | No | En uso |
| 4c6b29931b0e92f77ce8 | Segmentación: LinkTable[Segmento] | slicer | No | 532 | 80 | 169 | 71 | 7000 | — | Con binding válido | No | En uso |
| 4cb77852ef595fda2b68 | Última Actualización: | card | No | 517 | 16 | 214 | 52 | 3000 | — | Con binding válido | No | En uso |
| 4f4f63238b41fbc65585 | Segmentación: Línea (LinkTable[Gama]) | slicer | No | 267 | 80 | 105 | 71 | 8000 | — | Con binding válido | No | En uso |
| 60d770ac960d867e3d51 | Segmento Líder | card | No | 1133 | 164 | 154 | 80 | 17000 | — | Con binding válido | No | En uso |
| 613665f3cc26fe25f601 | Traspasos por Día de la Semana | clusteredColumnChart | No | 9 | 252 | 536 | 271 | 18000 | — | Con binding válido | No | En uso |
| 6c23361dfa022b6eb113 | Notas: / La información corresponde a registros de vehículos [texto recortado] | textbox | No | 0 | 1127 | 1298 | 74 | 26000 | — | Decorativo | No | En uso |
| 8601b51fe5a008c28485 | Forma sin título | shape | No | 500 | 16 | 16 | 42 | 2000 | — | Decorativo | No | En uso |
| 86ccd82629ea16ba1c88 | Combustible Líder | card | No | 944 | 164 | 168 | 80 | 16000 | — | Con binding válido | No | En uso |
| 873fcd954a78b6337d3d | Segmentación: LinkTable[Combustible] | slicer | No | 847 | 80 | 151 | 71 | 12000 | — | Con binding válido | No | En uso |
| 9a980073797450f114a7 | Variación Año | card | No | 446 | 164 | 136 | 80 | 20000 | — | Con binding válido | No | En uso |
| b2317257da83b7377c94 | Imagen: Logo-Nebula_(1)5102427375064219.png | image | No | 1164 | 16 | 88 | 45 | 5000 | — | Decorativo | No | En uso |
| b2582d517cda79ef43f3 | Traspasos por Tecnología y Combustible | clusteredColumnChart | No | 478 | 862 | 812 | 264 | 25000 | — | Con binding válido | No | En uso |
| bc27a5fa81e01c2487c8 | Segmentación: LinkTable[Tecnología] | slicer | No | 706 | 80 | 136 | 70 | 10000 | — | Con binding válido | No | En uso |
| c209f1c668541a331e47 | Segmentación: Departamento (LinkTable[Departamento Final]) | slicer | No | 376 | 80 | 151 | 71 | 11000 | — | Con binding válido | No | En uso |
| c3e1c43d3ddfccf5b2ce | Forma sin título | shape | No | 0 | 0 | 1299 | 157 | 0 | — | Decorativo | No | En uso |
| ca932e74a9d76b8146be | Marca Líder | card | No | 804 | 164 | 120 | 80 | 15000 | — | Con binding válido | No | En uso |
| d1c1ab30f896ab3748e1 | Análisis de Mercado - Finandina | textbox | No | 10 | 9 | 499 | 58 | 1000 | — | Decorativo | No | En uso |
| d694802594a5a09b14b3 | Entregas Traspasos y Matrículas por Centro y Marca | pivotTable | No | 282 | 532 | 431 | 322 | 22000 | — | Con binding válido | No | En uso |
| d97f81e5dd628202a66b | Traspasos por Departamento | azureMap | No | 9 | 531 | 272 | 323 | 21000 | — | Con binding válido | No | En uso |
| e052eee231e0ef2820d9 | Tendencia de Traspasos | lineClusteredColumnComboChart | No | 554 | 252 | 735 | 270 | 19000 | — | Con binding válido | No | En uso |
| f038f8ee777d5cfb3e10 | Segmentación: Fecha (Calendario[Año]) | slicer | No | 8 | 80 | 148 | 71 | 6000 | — | Con binding válido | No | En uso |
| ffd6eeb2a215e1830695 | Variación Periodo | card | No | 194 | 164 | 231 | 80 | 13000 | — | Con binding válido | No | En uso |

Bindings de Análisis de Mercado - Finandina A (47):

| visual_id | Visual | Rol | Campo | Agregación | Referencia |
|---|---|---|---|---|---|
| 05a17232d0a200b1337a | Traspasos | Values | _Medidas[#_Traspasos] | — | Válida |
| 191c2a35324a817aacfd | Traspasos por Segmento | Category | LinkTable[Segmento] | — | Válida |
| 191c2a35324a817aacfd | Traspasos por Segmento | Series | LinkTable[Tipo] | — | Válida |
| 191c2a35324a817aacfd | Traspasos por Segmento | Y | _Medidas[#_Traspasos] | — | Válida |
| 38200ed46968c9ce2b50 | Segmentación: LinkTable[Marca] | Values | LinkTable[Marca] | — | Válida |
| 445ddb3149f7a21a790b | Traspasos por Marca y Línea | Category | LinkTable[Marca] | — | Válida |
| 445ddb3149f7a21a790b | Traspasos por Marca y Línea | Category | LinkTable[Gama] | — | Válida |
| 445ddb3149f7a21a790b | Traspasos por Marca y Línea | Tooltips | Expresión «%TG #_Traspasos» | Cálculo visual | Válida |
| 445ddb3149f7a21a790b | Traspasos por Marca y Línea | Y | _Medidas[#_Traspasos] | — | Válida |
| 463f57c6d417beee4353 | Departamento Líder | Values | _Medidas[#_TopDepartamentoParticipación] | — | Válida |
| 463f57c6d417beee4353 | Departamento Líder | Formato/propiedad | _Medidas[#_TopDepartamento] | — | Válida |
| 4c6b29931b0e92f77ce8 | Segmentación: LinkTable[Segmento] | Values | LinkTable[Segmento] | — | Válida |
| 4cb77852ef595fda2b68 | Última Actualización: | Values | FECHA ACTUALIZACIÓN[Fecha] | Min | Válida |
| 4f4f63238b41fbc65585 | Segmentación: Línea (LinkTable[Gama]) | Values | LinkTable[Gama] | — | Válida |
| 60d770ac960d867e3d51 | Segmento Líder | Values | _Medidas[#_TopSegmentoParticipación] | — | Válida |
| 60d770ac960d867e3d51 | Segmento Líder | Formato/propiedad | _Medidas[#_TopSegmento] | — | Válida |
| 613665f3cc26fe25f601 | Traspasos por Día de la Semana | Category | Calendario[Día Semana] | — | Válida |
| 613665f3cc26fe25f601 | Traspasos por Día de la Semana | Y | _Medidas[#_Traspasos] | — | Válida |
| 86ccd82629ea16ba1c88 | Combustible Líder | Values | _Medidas[#_TopCombustibleParticipación] | — | Válida |
| 86ccd82629ea16ba1c88 | Combustible Líder | Formato/propiedad | _Medidas[#_TopCombustible] | — | Válida |
| 873fcd954a78b6337d3d | Segmentación: LinkTable[Combustible] | Values | LinkTable[Combustible] | — | Válida |
| 9a980073797450f114a7 | Variación Año | Values | _Medidas[#_TraspasosAñoVS] | — | Válida |
| 9a980073797450f114a7 | Variación Año | Formato/propiedad | _Medidas[#_TraspasosTituloAñoAnteriorVSAñoActual] | — | Válida |
| b2582d517cda79ef43f3 | Traspasos por Tecnología y Combustible | Category | LinkTable[Tecnología] | — | Válida |
| b2582d517cda79ef43f3 | Traspasos por Tecnología y Combustible | Category | LinkTable[Combustible Final] | — | Válida |
| b2582d517cda79ef43f3 | Traspasos por Tecnología y Combustible | Tooltips | Expresión «%TG #_Traspasos» | Cálculo visual | Válida |
| b2582d517cda79ef43f3 | Traspasos por Tecnología y Combustible | Y | _Medidas[#_Traspasos] | — | Válida |
| bc27a5fa81e01c2487c8 | Segmentación: LinkTable[Tecnología] | Values | LinkTable[Tecnología] | — | Válida |
| c209f1c668541a331e47 | Segmentación: Departamento (LinkTable[Departamento Final]) | Values | LinkTable[Departamento Final] | — | Válida |
| ca932e74a9d76b8146be | Marca Líder | Values | _Medidas[#_TopMarcaParticipación] | — | Válida |
| ca932e74a9d76b8146be | Marca Líder | Formato/propiedad | _Medidas[#_TopMarca] | — | Válida |
| d694802594a5a09b14b3 | Entregas Traspasos y Matrículas por Centro y Marca | Rows | LinkTable[Departamento Final] | — | Válida |
| d694802594a5a09b14b3 | Entregas Traspasos y Matrículas por Centro y Marca | Rows | LinkTable[Segmento] | — | Válida |
| d694802594a5a09b14b3 | Entregas Traspasos y Matrículas por Centro y Marca | Values | _Medidas[#_Traspasos] | — | Válida |
| d694802594a5a09b14b3 | Entregas Traspasos y Matrículas por Centro y Marca | Values | Expresión «% Traspasos» | Cálculo visual | Válida |
| d97f81e5dd628202a66b | Traspasos por Departamento | Category | LinkTable[País] | — | Válida |
| d97f81e5dd628202a66b | Traspasos por Departamento | Size | _Medidas[#_Traspasos] | — | Válida |
| e052eee231e0ef2820d9 | Tendencia de Traspasos | Category | Calendario[Año] | — | Válida |
| e052eee231e0ef2820d9 | Tendencia de Traspasos | Category | Calendario[Mes nombre] | — | Válida |
| e052eee231e0ef2820d9 | Tendencia de Traspasos | Series | LinkTable[Segmento] | — | Válida |
| e052eee231e0ef2820d9 | Tendencia de Traspasos | Y | _Medidas[#_Traspasos] | — | Válida |
| e052eee231e0ef2820d9 | Tendencia de Traspasos | Y2 | _Medidas[#_Traspasos] | — | Válida |
| f038f8ee777d5cfb3e10 | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[Año] | — | Válida |
| f038f8ee777d5cfb3e10 | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[Mes nombre] | — | Válida |
| f038f8ee777d5cfb3e10 | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[# Día - Día Semana] | — | Válida |
| ffd6eeb2a215e1830695 | Variación Periodo | Values | _Medidas[#_TraspasosPeriodoActVSPeriodoAnt] | — | Válida |
| ffd6eeb2a215e1830695 | Variación Periodo | Formato/propiedad | _Medidas[#_TraspasosTituloMesAnteriorVSMesActual] | — | Válida |

## 9.2 Análisis de Mercado - Finandina (`7969fdead720b5ad9044`) — 28 visuales

| visual_id | Nombre | Tipo | Oculto | x | y | Ancho | Alto | z | Grupo | Clase | Formato huérfano | Estado de uso |
|---|---|---|---|---:|---:|---:|---:|---:|---|---|---|---|
| 009581f3cc05a5bca3cd | Traspasos por Segmento | pieChart | No | 488 | 488 | 385 | 223 | 24000 | — | Con binding válido | No | En uso |
| 0220d6a089a8cb92560d | Segmentación: LinkTable[Marca] | slicer | No | 161 | 80 | 99 | 71 | 11000 | — | Con binding válido | No | En uso |
| 1b42ab470228027806ec | Variación Periodo | card | No | 194 | 164 | 231 | 80 | 15000 | — | Con binding válido | No | En uso |
| 21f765295cb07ce5b549 | Análisis de Mercado - Finandina | textbox | No | 10 | 9 | 499 | 58 | 3000 | — | Decorativo | No | En uso |
| 2cd7bfe0ae7250625655 | Traspasos por Departamento | azureMap | No | 681 | 251 | 273 | 229 | 21000 | — | Con binding válido | No | En uso |
| 2cf80ab98068add02471 | Segmentación: LinkTable[Tecnología] | slicer | No | 706 | 80 | 136 | 70 | 12000 | — | Con binding válido | No | En uso |
| 3c5e30985ea31ec29c0d | Traspasos | card | No | 18 | 164 | 160 | 80 | 6000 | — | Con binding válido | No | En uso |
| 3c8d2fa392847015338c | Tendencia | shape | Sí | 565 | 257 | 100 | 24 | 27000 | — | Botón/acción | No | En uso |
| 5605a6d48d225d1ee00d | Tendencia de Traspasos | lineClusteredColumnComboChart | No | 8 | 251 | 663 | 231 | 1000 | — | Con binding válido | No | En uso |
| 58182ea5861697c42b7e | Segmentación: Departamento (LinkTable[Departamento Final]) | slicer | No | 376 | 80 | 151 | 71 | 13000 | — | Con binding válido | No | En uso |
| 714b9243e1a58a15037c | Combustible Líder | card | No | 928 | 164 | 172 | 80 | 18000 | — | Con binding válido | No | En uso |
| 7ae376290adccc20772c | Forma sin título | shape | No | 0 | 0 | 1299 | 157 | 2000 | — | Decorativo | No | En uso |
| 8cd42538520bee5b268b | Traspasos por Tecnología y Combustible | clusteredColumnChart | No | 881 | 488 | 391 | 223 | 25000 | — | Con binding válido | No | En uso |
| 8fd92463528becc328b1 | Departamento Líder | card | No | 593 | 164 | 190 | 80 | 16000 | — | Con binding válido | No | En uso |
| 913013115550923c2071 | Forma sin título | shape | No | 500 | 16 | 16 | 42 | 4000 | — | Decorativo | No | En uso |
| a3cdf1f28a9d62664545 | Días | shape | No | 565 | 257 | 100 | 24 | 26000 | — | Botón/acción | No | En uso |
| a51859edec42086053e5 | Marca Líder | card | No | 793 | 164 | 120 | 80 | 17000 | — | Con binding válido | No | En uso |
| ad189ae90e0047ed42d8 | Segmentación: LinkTable[Segmento] | slicer | No | 532 | 80 | 169 | 71 | 9000 | — | Con binding válido | No | En uso |
| b5428fe188a770087824 | Segmentación: Línea (LinkTable[Gama]) | slicer | No | 267 | 80 | 105 | 71 | 10000 | — | Con binding válido | No | En uso |
| c6f940f6bcea8b0ddb0e | Imagen: Logo-Nebula_(1)5102427375064219.png | image | No | 1164 | 16 | 88 | 45 | 7000 | — | Decorativo | No | En uso |
| cc9c228c3e8429505588 | Segmento Líder | card | No | 1111 | 164 | 154 | 80 | 19000 | — | Con binding válido | No | En uso |
| dbb610e2dcc2449909a7 | Variación Año | card | No | 442 | 164 | 136 | 80 | 20000 | — | Con binding válido | No | En uso |
| e739e7021b46012ae126 | Traspasos por Marca y Línea | clusteredBarChart | No | 8 | 488 | 472 | 224 | 23000 | — | Con binding válido | No | En uso |
| e742d4a3a0e8a0183697 | Segmentación: Fecha (Calendario[Año]) | slicer | No | 8 | 80 | 148 | 71 | 8000 | — | Con binding válido | No | En uso |
| e965e27feb00c0188c89 | Última Actualización: | card | No | 517 | 16 | 214 | 52 | 5000 | — | Con binding válido | No | En uso |
| ebd80e4d522550d8ba03 | Segmentación: LinkTable[Combustible] | slicer | No | 847 | 80 | 151 | 71 | 14000 | — | Con binding válido | No | En uso |
| ecd998631b1105d1508a | Entregas Traspasos y Matrículas por Centro y Marca | pivotTable | No | 954 | 253 | 318 | 227 | 22000 | — | Con binding válido | No | En uso |
| ee5d1940c00630013de7 | Traspasos por Día de la Semana | clusteredColumnChart | Sí | 8 | 252 | 663 | 229 | 0 | — | Con binding válido | No | En uso |

Bindings de Análisis de Mercado - Finandina (47):

| visual_id | Visual | Rol | Campo | Agregación | Referencia |
|---|---|---|---|---|---|
| 009581f3cc05a5bca3cd | Traspasos por Segmento | Category | LinkTable[Segmento] | — | Válida |
| 009581f3cc05a5bca3cd | Traspasos por Segmento | Series | LinkTable[Tipo] | — | Válida |
| 009581f3cc05a5bca3cd | Traspasos por Segmento | Y | _Medidas[#_Traspasos] | — | Válida |
| 0220d6a089a8cb92560d | Segmentación: LinkTable[Marca] | Values | LinkTable[Marca] | — | Válida |
| 1b42ab470228027806ec | Variación Periodo | Values | _Medidas[#_TraspasosPeriodoActVSPeriodoAnt] | — | Válida |
| 1b42ab470228027806ec | Variación Periodo | Formato/propiedad | _Medidas[#_TraspasosTituloMesAnteriorVSMesActual] | — | Válida |
| 2cd7bfe0ae7250625655 | Traspasos por Departamento | Category | LinkTable[País] | — | Válida |
| 2cd7bfe0ae7250625655 | Traspasos por Departamento | Size | _Medidas[#_Traspasos] | — | Válida |
| 2cf80ab98068add02471 | Segmentación: LinkTable[Tecnología] | Values | LinkTable[Tecnología] | — | Válida |
| 3c5e30985ea31ec29c0d | Traspasos | Values | _Medidas[#_Traspasos] | — | Válida |
| 5605a6d48d225d1ee00d | Tendencia de Traspasos | Category | Calendario[Año] | — | Válida |
| 5605a6d48d225d1ee00d | Tendencia de Traspasos | Category | Calendario[Mes nombre] | — | Válida |
| 5605a6d48d225d1ee00d | Tendencia de Traspasos | Series | LinkTable[Segmento] | — | Válida |
| 5605a6d48d225d1ee00d | Tendencia de Traspasos | Y | _Medidas[#_Traspasos] | — | Válida |
| 5605a6d48d225d1ee00d | Tendencia de Traspasos | Y2 | _Medidas[#_Traspasos] | — | Válida |
| 58182ea5861697c42b7e | Segmentación: Departamento (LinkTable[Departamento Final]) | Values | LinkTable[Departamento Final] | — | Válida |
| 714b9243e1a58a15037c | Combustible Líder | Values | _Medidas[#_TopCombustibleParticipación] | — | Válida |
| 714b9243e1a58a15037c | Combustible Líder | Formato/propiedad | _Medidas[#_TopCombustible] | — | Válida |
| 8cd42538520bee5b268b | Traspasos por Tecnología y Combustible | Category | LinkTable[Tecnología] | — | Válida |
| 8cd42538520bee5b268b | Traspasos por Tecnología y Combustible | Category | LinkTable[Combustible Final] | — | Válida |
| 8cd42538520bee5b268b | Traspasos por Tecnología y Combustible | Tooltips | Expresión «%TG #_Traspasos» | Cálculo visual | Válida |
| 8cd42538520bee5b268b | Traspasos por Tecnología y Combustible | Y | _Medidas[#_Traspasos] | — | Válida |
| 8fd92463528becc328b1 | Departamento Líder | Values | _Medidas[#_TopDepartamentoParticipación] | — | Válida |
| 8fd92463528becc328b1 | Departamento Líder | Formato/propiedad | _Medidas[#_TopDepartamento] | — | Válida |
| a51859edec42086053e5 | Marca Líder | Values | _Medidas[#_TopMarcaParticipación] | — | Válida |
| a51859edec42086053e5 | Marca Líder | Formato/propiedad | _Medidas[#_TopMarca] | — | Válida |
| ad189ae90e0047ed42d8 | Segmentación: LinkTable[Segmento] | Values | LinkTable[Segmento] | — | Válida |
| b5428fe188a770087824 | Segmentación: Línea (LinkTable[Gama]) | Values | LinkTable[Gama] | — | Válida |
| cc9c228c3e8429505588 | Segmento Líder | Values | _Medidas[#_TopSegmentoParticipación] | — | Válida |
| cc9c228c3e8429505588 | Segmento Líder | Formato/propiedad | _Medidas[#_TopSegmento] | — | Válida |
| dbb610e2dcc2449909a7 | Variación Año | Values | _Medidas[#_TraspasosAñoVS] | — | Válida |
| dbb610e2dcc2449909a7 | Variación Año | Formato/propiedad | _Medidas[#_TraspasosTituloAñoAnteriorVSAñoActual] | — | Válida |
| e739e7021b46012ae126 | Traspasos por Marca y Línea | Category | LinkTable[Marca] | — | Válida |
| e739e7021b46012ae126 | Traspasos por Marca y Línea | Category | LinkTable[Gama] | — | Válida |
| e739e7021b46012ae126 | Traspasos por Marca y Línea | Tooltips | Expresión «%TG #_Traspasos» | Cálculo visual | Válida |
| e739e7021b46012ae126 | Traspasos por Marca y Línea | Y | _Medidas[#_Traspasos] | — | Válida |
| e742d4a3a0e8a0183697 | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[Año] | — | Válida |
| e742d4a3a0e8a0183697 | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[Mes nombre] | — | Válida |
| e742d4a3a0e8a0183697 | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[# Día - Día Semana] | — | Válida |
| e965e27feb00c0188c89 | Última Actualización: | Values | FECHA ACTUALIZACIÓN[Fecha] | Min | Válida |
| ebd80e4d522550d8ba03 | Segmentación: LinkTable[Combustible] | Values | LinkTable[Combustible] | — | Válida |
| ecd998631b1105d1508a | Entregas Traspasos y Matrículas por Centro y Marca | Rows | LinkTable[Departamento Final] | — | Válida |
| ecd998631b1105d1508a | Entregas Traspasos y Matrículas por Centro y Marca | Rows | LinkTable[Segmento] | — | Válida |
| ecd998631b1105d1508a | Entregas Traspasos y Matrículas por Centro y Marca | Values | _Medidas[#_Traspasos] | — | Válida |
| ecd998631b1105d1508a | Entregas Traspasos y Matrículas por Centro y Marca | Values | Expresión «% Traspasos» | Cálculo visual | Válida |
| ee5d1940c00630013de7 | Traspasos por Día de la Semana | Category | Calendario[Día Semana] | — | Válida |
| ee5d1940c00630013de7 | Traspasos por Día de la Semana | Y | _Medidas[#_Traspasos] | — | Válida |

## 9.3 Entregas/Inventario B (`7d10678b1286f2e06dcc`) — 29 visuales

| visual_id | Nombre | Tipo | Oculto | x | y | Ancho | Alto | z | Grupo | Clase | Formato huérfano | Estado de uso |
|---|---|---|---|---:|---:|---:|---:|---:|---|---|---|---|
| 04ccf95101643f187326 | Imagen: Logo-Nebula_(1)5102427375064219.png | image | No | 1164 | 16 | 88 | 45 | 4000 | — | Decorativo | No | En uso |
| 105f4e647ce563c3528e | Tendencia de Entregas e Inventario | lineClusteredColumnComboChart | No | 591 | 242 | 700 | 275 | 21000 | — | Con binding válido | No | En uso |
| 2c21009eb2e10e860ed7 | Inventario Total | card | No | 414 | 164 | 155 | 71 | 7000 | — | Con binding válido | No | En uso |
| 3bc15328374521721448 | Entregas por Marca y Línea | pivotTable | No | 797 | 817 | 496 | 299 | 30000 | — | Con binding válido | No | En uso |
| 3d77e2df17c5c68b7d14 | Facturados No Entregados | card | No | 155 | 164 | 240 | 71 | 6000 | — | Con binding válido | No | En uso |
| 3ee20dd43f7454cc2165 | Traspasos por Tecnología y Combustible | clusteredColumnChart | No | 11 | 817 | 777 | 299 | 32000 | — | Con binding válido | No | En uso |
| 41007a3bb3dbf72c9b2e | Mes Inventario por debajo de 1              Mes Inventario E [texto recortado] | textbox | No | 179 | 1467 | 1013 | 32 | 27000 | — | Decorativo | No | En uso |
| 427762fa2eb0cbedaff2 | Segmentación: LinkTable[Combustible] | slicer | No | 847 | 80 | 151 | 71 | 13000 | — | Con binding válido | No | En uso |
| 4401819402a2af950ac2 | Sugerido Ventas | card | No | 861 | 164 | 166 | 71 | 19000 | — | Con binding válido | No | En uso |
| 50af45b0f7930b58e3a6 | Forma sin título | shape | No | 986 | 1472 | 21 | 21 | 25000 | — | Decorativo | No | En uso |
| 5371e15a1141aa0c4fdc | Segmentación: Línea (LinkTable[Gama]) | slicer | No | 267 | 80 | 105 | 71 | 9000 | — | Con binding válido | No | En uso |
| 5b1501500f54776309e1 | Segmentación: Departamento (LinkTable[Departamento Final]) | slicer | No | 376 | 80 | 151 | 71 | 12000 | — | Con binding válido | No | En uso |
| 6b6a7243c8be494f54b0 | Pedido mínimo: (Total de entregas * 1- Inventario total) " | textbox | No | 290 | 1424 | 718 | 38 | 26000 | — | Decorativo | No | En uso |
| 6d7b63417e1945151b62 | Inventario / Entregas Totales | card | No | 588 | 164 | 254 | 71 | 18000 | — | Con binding válido | No | En uso |
| 706c76ae00e32f267edd | Forma sin título | shape | No | 586 | 1472 | 19 | 19 | 23000 | — | Decorativo | No | En uso |
| 7071fdb23cbed57b0202 | Días (prom) en Inventario | card | No | 1046 | 164 | 229 | 71 | 17000 | — | Con binding válido | No | En uso |
| 8728edaa932e6470b252 | Forma sin título | shape | No | 791 | 1472 | 20 | 21 | 24000 | — | Decorativo | No | En uso |
| 93c070190aad4c0483cd | Inventario por Centro | pivotTable | No | 9 | 1119 | 1282 | 306 | 22000 | — | Con binding válido | No | En uso |
| a2146c3f07c79e7d03bf | Segmentación: LinkTable[Marca] | slicer | No | 161 | 80 | 99 | 71 | 10000 | — | Con binding válido | No | En uso |
| b28bdd81d8fe002331dc | Top 5 Gamas por Centro | pivotTable | No | 8 | 524 | 1284 | 284 | 28000 | — | Con binding válido | No | En uso |
| bfa930f2e408615a1689 | Forma sin título | shape | No | 0 | 0 | 1299 | 157 | 0 | — | Decorativo | No | En uso |
| c00395ecc8848cba94c6 | Días (prom) en Inventario | clusteredBarChart | No | 8 | 242 | 574 | 275 | 20000 | — | Con binding válido | No | En uso |
| c5cd8041fcb59ac3696c | Entregas | card | No | 20 | 164 | 116 | 71 | 5000 | — | Con binding válido | No | En uso |
| ccf1af0ddf32e6dd3fc3 | Segmentación: LinkTable[Tecnología] | slicer | No | 706 | 80 | 136 | 70 | 11000 | — | Con binding válido | No | En uso |
| e2c888732bfd6b0a0080 | Forma sin título | shape | No | 307 | 20 | 16 | 42 | 2000 | — | Decorativo | No | En uso |
| e4e196f875df3b333faa | Inventario | textbox | No | 10 | 8 | 303 | 59 | 1000 | — | Decorativo | No | En uso |
| f075175d7ddc68ca326d | Última Actualización: | card | No | 323 | 17 | 214 | 52 | 3000 | — | Con binding válido | No | En uso |
| f4bda9ed08eeb012f292 | Segmentación: Fecha (Calendario[Año]) | slicer | No | 8 | 80 | 148 | 71 | 8000 | — | Con binding válido | No | En uso |
| fafa0e92d18d55c37c9d | Segmentación: LinkTable[Centro] | slicer | No | 531 | 80 | 169 | 71 | 14000 | — | Con binding válido | No | En uso |

Bindings de Entregas/Inventario B (56):

| visual_id | Visual | Rol | Campo | Agregación | Referencia |
|---|---|---|---|---|---|
| 105f4e647ce563c3528e | Tendencia de Entregas e Inventario | Category | Calendario[Año] | — | Válida |
| 105f4e647ce563c3528e | Tendencia de Entregas e Inventario | Category | Calendario[Mes nombre] | — | Válida |
| 105f4e647ce563c3528e | Tendencia de Entregas e Inventario | Y | _Medidas[#_Entregas] | — | Válida |
| 105f4e647ce563c3528e | Tendencia de Entregas e Inventario | Y | _Medidas[#_InventarioTotal] | — | Válida |
| 105f4e647ce563c3528e | Tendencia de Entregas e Inventario | Y2 | _Medidas[#_InventarioMes] | — | Válida |
| 2c21009eb2e10e860ed7 | Inventario Total | Values | _Medidas[#_InventarioTotal] | — | Válida |
| 3bc15328374521721448 | Entregas por Marca y Línea | Rows | LinkTable[Marca] | — | Válida |
| 3bc15328374521721448 | Entregas por Marca y Línea | Rows | LinkTable[Gama] | — | Válida |
| 3bc15328374521721448 | Entregas por Marca y Línea | Values | _Medidas[#_Entregas] | — | Válida |
| 3bc15328374521721448 | Entregas por Marca y Línea | Values | _Medidas[#_EntregasMesActual] | — | Válida |
| 3bc15328374521721448 | Entregas por Marca y Línea | Values | _Medidas[#_EntregasMesAnterior] | — | Válida |
| 3bc15328374521721448 | Entregas por Marca y Línea | Values | _Medidas[#_EntregasMesActVSMesAnt] | — | Válida |
| 3d77e2df17c5c68b7d14 | Facturados No Entregados | Values | _Medidas[#_FacturadosNoEntregados] | — | Válida |
| 3ee20dd43f7454cc2165 | Traspasos por Tecnología y Combustible | Category | LinkTable[Tecnología] | — | Válida |
| 3ee20dd43f7454cc2165 | Traspasos por Tecnología y Combustible | Category | LinkTable[Combustible Final] | — | Válida |
| 3ee20dd43f7454cc2165 | Traspasos por Tecnología y Combustible | Tooltips | Expresión «%TG #_Traspasos» | Cálculo visual | Válida |
| 3ee20dd43f7454cc2165 | Traspasos por Tecnología y Combustible | Y | _Medidas[#_Entregas] | — | Válida |
| 427762fa2eb0cbedaff2 | Segmentación: LinkTable[Combustible] | Values | LinkTable[Combustible] | — | Válida |
| 4401819402a2af950ac2 | Sugerido Ventas | Values | _Medidas[#_SugeridoVentas] | — | Válida |
| 5371e15a1141aa0c4fdc | Segmentación: Línea (LinkTable[Gama]) | Values | LinkTable[Gama] | — | Válida |
| 5b1501500f54776309e1 | Segmentación: Departamento (LinkTable[Departamento Final]) | Values | LinkTable[Departamento Final] | — | Válida |
| 6d7b63417e1945151b62 | Inventario / Entregas Totales | Values | _Medidas[#_InventarioMes] | — | Válida |
| 7071fdb23cbed57b0202 | Días (prom) en Inventario | Values | _Medidas[#_InventarioDías] | — | Válida |
| 93c070190aad4c0483cd | Inventario por Centro | Rows | LinkTable[Centro] | — | Válida |
| 93c070190aad4c0483cd | Inventario por Centro | Rows | LinkTable[Marca] | — | Válida |
| 93c070190aad4c0483cd | Inventario por Centro | Rows | LinkTable[Gama] | — | Válida |
| 93c070190aad4c0483cd | Inventario por Centro | Values | _Medidas[#_Entregas] | — | Válida |
| 93c070190aad4c0483cd | Inventario por Centro | Values | _Medidas[#_FacturadosNoEntregados] | — | Válida |
| 93c070190aad4c0483cd | Inventario por Centro | Values | _Medidas[#_Entregas + #_FacturadosNoEntregados] | — | Válida |
| 93c070190aad4c0483cd | Inventario por Centro | Values | _Medidas[#_InventarioMes] | — | Válida |
| 93c070190aad4c0483cd | Inventario por Centro | Values | _Medidas[#_InventarioDisponible] | — | Válida |
| 93c070190aad4c0483cd | Inventario por Centro | Values | _Medidas[#_InventarioReserva] | — | Válida |
| 93c070190aad4c0483cd | Inventario por Centro | Values | _Medidas[#_InventarioCustodioCompras] | — | Válida |
| 93c070190aad4c0483cd | Inventario por Centro | Values | _Medidas[#_InventarioPacto] | — | Válida |
| 93c070190aad4c0483cd | Inventario por Centro | Values | _Medidas[#_InventarioTotal] | — | Válida |
| 93c070190aad4c0483cd | Inventario por Centro | Values | _Medidas[#_SugeridoVentas] | — | Válida |
| 93c070190aad4c0483cd | Inventario por Centro | Values | _Medidas[#_InventarioDías] | — | Válida |
| 93c070190aad4c0483cd | Inventario por Centro | Formato/propiedad | _Medidas[#_InventarioMes Color] | — | Válida |
| 93c070190aad4c0483cd | Inventario por Centro | Formato/propiedad | _Medidas[#_SugeridoVentas Medida Color] | — | Válida |
| a2146c3f07c79e7d03bf | Segmentación: LinkTable[Marca] | Values | LinkTable[Marca] | — | Válida |
| b28bdd81d8fe002331dc | Top 5 Gamas por Centro | Rows | LinkTable[Centro] | — | Válida |
| b28bdd81d8fe002331dc | Top 5 Gamas por Centro | Values | _Medidas[#_TopMarcaGamaEntregas1] | — | Válida |
| b28bdd81d8fe002331dc | Top 5 Gamas por Centro | Values | _Medidas[#_TopMarcaGamaEntregas2] | — | Válida |
| b28bdd81d8fe002331dc | Top 5 Gamas por Centro | Values | _Medidas[#_TopMarcaGamaEntregas3] | — | Válida |
| b28bdd81d8fe002331dc | Top 5 Gamas por Centro | Values | _Medidas[#_TopMarcaGamaEntregas4] | — | Válida |
| b28bdd81d8fe002331dc | Top 5 Gamas por Centro | Values | _Medidas[#_TopMarcaGamaEntregas5] | — | Válida |
| c00395ecc8848cba94c6 | Días (prom) en Inventario | Category | LinkTable[Marca Final] | — | Válida |
| c00395ecc8848cba94c6 | Días (prom) en Inventario | Category | LinkTable[Gama] | — | Válida |
| c00395ecc8848cba94c6 | Días (prom) en Inventario | Y | _Medidas[#_InventarioDías] | — | Válida |
| c5cd8041fcb59ac3696c | Entregas | Values | _Medidas[#_Entregas] | — | Válida |
| ccf1af0ddf32e6dd3fc3 | Segmentación: LinkTable[Tecnología] | Values | LinkTable[Tecnología] | — | Válida |
| f075175d7ddc68ca326d | Última Actualización: | Values | FECHA ACTUALIZACIÓN[Fecha] | Min | Válida |
| f4bda9ed08eeb012f292 | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[Año] | — | Válida |
| f4bda9ed08eeb012f292 | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[Mes nombre] | — | Válida |
| f4bda9ed08eeb012f292 | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[# Día - Día Semana] | — | Válida |
| fafa0e92d18d55c37c9d | Segmentación: LinkTable[Centro] | Values | LinkTable[Centro] | — | Válida |

## 9.4 Entregas/Inventario (`dce4b60237b79978e8a5`) — 32 visuales

| visual_id | Nombre | Tipo | Oculto | x | y | Ancho | Alto | z | Grupo | Clase | Formato huérfano | Estado de uso |
|---|---|---|---|---:|---:|---:|---:|---:|---|---|---|---|
| 1af9c93197804603d096 | Forma sin título | shape | Sí | 738 | 694 | 19 | 19 | 23000 | — | Decorativo | No | En uso |
| 208e133ac0de56270562 | Segmentación: LinkTable[Combustible] | slicer | No | 847 | 80 | 151 | 71 | 12000 | — | Con binding válido | No | En uso |
| 288f52205686124e0177 | Mes Inventario por debajo de 1              Mes Inventario E [texto recortado] | textbox | Sí | 451 | 687 | 757 | 33 | 27000 | — | Decorativo | No | En uso |
| 28c046920703c4062566 | Inventario por Centro | pivotTable | Sí | 450 | 458 | 822 | 224 | 22000 | — | Con binding válido | No | En uso |
| 2dc8c015e430ae0060d4 | Inventario | textbox | No | 10 | 8 | 303 | 59 | 29000 | — | Decorativo | No | En uso |
| 3626bac7dded423e5eb0 | Última Actualización: | card | No | 323 | 17 | 214 | 52 | 31000 | — | Con binding válido | No | En uso |
| 36a18c0a54a3338750c1 | Segmentación: LinkTable[Centro] | slicer | No | 531 | 80 | 169 | 71 | 13000 | — | Con binding válido | No | En uso |
| 370f159ac1a86097dc9a | Imagen: Logo-Nebula_(1)5102427375064219.png | image | No | 1164 | 16 | 88 | 45 | 2000 | — | Decorativo | No | En uso |
| 402c900158d0c45172d8 | Entregas | card | No | 6 | 165 | 116 | 71 | 4000 | — | Con binding válido | No | En uso |
| 41396ed0484c0273cd0e | Traspasos por Tecnología y Combustible | clusteredColumnChart | No | 8 | 459 | 435 | 254 | 20000 | — | Con binding válido | No | En uso |
| 44a66b55b370abdab879 | Top 5 Gamas por Centro | pivotTable | No | 452 | 460 | 820 | 254 | 19000 | — | Con binding válido | No | En uso |
| 52169e6ab399ea8393da | Pedido mínimo: (Total de entregas * 1- Inventario total) | textbox | Sí | 655 | 459 | 341 | 38 | 26000 | — | Decorativo | No | En uso |
| 575aa8a710aa90e0e175 | Forma sin título | shape | Sí | 943 | 692 | 20 | 21 | 24000 | — | Decorativo | No | En uso |
| 592e747308100dd8113c | Días (prom) en Inventario | card | No | 1032 | 165 | 238 | 71 | 14000 | — | Con binding válido | No | En uso |
| 61e78b375d9ee51d0684 | Inventario | shape | No | 1166 | 465 | 100 | 24 | 32000 | — | Botón/acción | No | En uso |
| 624dc02ea8b5c3c08ed2 | Inventario | shape | No | 1314 | 455 | 100 | 24 | 21000 | — | Botón/acción | No | En uso |
| 6e118ef3aa762239d160 | Días (prom) en Inventario | clusteredBarChart | No | 8 | 242 | 570 | 209 | 17000 | — | Con binding válido | No | En uso |
| 7910cbc0d26a038a5564 | Inventario Total | card | No | 400 | 165 | 155 | 71 | 6000 | — | Con binding válido | No | En uso |
| 82d0f4427e9b3b681154 | Facturados No Entregados | card | No | 141 | 165 | 240 | 71 | 5000 | — | Con binding válido | No | En uso |
| 8ee494b46d9a450bab89 | Tendencia de Entregas e Inventario | lineClusteredColumnComboChart | No | 587 | 242 | 684 | 209 | 18000 | — | Con binding válido | No | En uso |
| 90eb6edb04bd74309e0b | Segmentación: LinkTable[Tecnología] | slicer | No | 706 | 80 | 136 | 70 | 10000 | — | Con binding válido | No | En uso |
| 9c918b1267702569032e | Sugerido Ventas | card | No | 847 | 165 | 166 | 71 | 16000 | — | Con binding válido | No | En uso |
| ac5737288e0023a3b508 | Forma sin título | shape | No | 0 | 0 | 1299 | 157 | 1000 | — | Decorativo | No | En uso |
| adc3d1586cc664704968 | Gamas | shape | Sí | 1156 | 470 | 100 | 24 | 28000 | — | Botón/acción | No | En uso |
| afc63eaf05181031061d | Forma sin título | shape | No | 307 | 20 | 16 | 42 | 30000 | — | Decorativo | No | En uso |
| afffef8b59e49e9c0e6e | Segmentación: Línea (LinkTable[Gama]) | slicer | No | 267 | 80 | 105 | 71 | 8000 | — | Con binding válido | No | En uso |
| b42e81a0aa20d09c09a8 | Segmentación: Departamento (LinkTable[Departamento Final]) | slicer | No | 376 | 80 | 151 | 71 | 11000 | — | Con binding válido | No | En uso |
| d405429a1e8009556337 | Segmentación: LinkTable[Marca] | slicer | No | 161 | 80 | 99 | 71 | 9000 | — | Con binding válido | No | En uso |
| dbd012a5e917a42942d9 | Segmentación: Fecha (Calendario[Año]) | slicer | No | 8 | 80 | 148 | 71 | 7000 | — | Con binding válido | No | En uso |
| e7caab3862020b92c990 | Traspasos por Día de la Semana | clusteredColumnChart | Sí | 8 | 252 | 663 | 229 | 0 | — | Con binding válido | No | Uso desconocido |
| ea05e880a0a6eec623ee | Inventario / Entregas Totales | card | No | 574 | 165 | 254 | 71 | 15000 | — | Con binding válido | No | En uso |
| fe886007489a0c365706 | Forma sin título | shape | Sí | 1138 | 692 | 21 | 21 | 25000 | — | Decorativo | No | En uso |

Bindings de Entregas/Inventario (55):

| visual_id | Visual | Rol | Campo | Agregación | Referencia |
|---|---|---|---|---|---|
| 208e133ac0de56270562 | Segmentación: LinkTable[Combustible] | Values | LinkTable[Combustible] | — | Válida |
| 28c046920703c4062566 | Inventario por Centro | Rows | LinkTable[Centro] | — | Válida |
| 28c046920703c4062566 | Inventario por Centro | Rows | LinkTable[Marca] | — | Válida |
| 28c046920703c4062566 | Inventario por Centro | Rows | LinkTable[Gama] | — | Válida |
| 28c046920703c4062566 | Inventario por Centro | Values | _Medidas[#_Entregas] | — | Válida |
| 28c046920703c4062566 | Inventario por Centro | Values | _Medidas[#_FacturadosNoEntregados] | — | Válida |
| 28c046920703c4062566 | Inventario por Centro | Values | _Medidas[#_Entregas + #_FacturadosNoEntregados] | — | Válida |
| 28c046920703c4062566 | Inventario por Centro | Values | _Medidas[#_InventarioMes] | — | Válida |
| 28c046920703c4062566 | Inventario por Centro | Values | _Medidas[#_InventarioDisponible] | — | Válida |
| 28c046920703c4062566 | Inventario por Centro | Values | _Medidas[#_InventarioReserva] | — | Válida |
| 28c046920703c4062566 | Inventario por Centro | Values | _Medidas[#_InventarioCustodioCompras] | — | Válida |
| 28c046920703c4062566 | Inventario por Centro | Values | _Medidas[#_InventarioPacto] | — | Válida |
| 28c046920703c4062566 | Inventario por Centro | Values | _Medidas[#_InventarioTotal] | — | Válida |
| 28c046920703c4062566 | Inventario por Centro | Values | _Medidas[#_SugeridoVentas] | — | Válida |
| 28c046920703c4062566 | Inventario por Centro | Values | _Medidas[#_InventarioDías] | — | Válida |
| 28c046920703c4062566 | Inventario por Centro | Values | _Medidas[#_EntregasMesActual] | — | Válida |
| 28c046920703c4062566 | Inventario por Centro | Values | _Medidas[#_EntregasMesAnterior] | — | Válida |
| 28c046920703c4062566 | Inventario por Centro | Values | _Medidas[#_EntregasMesActVSMesAnt] | — | Válida |
| 28c046920703c4062566 | Inventario por Centro | Formato/propiedad | _Medidas[#_InventarioMes Color] | — | Válida |
| 28c046920703c4062566 | Inventario por Centro | Formato/propiedad | _Medidas[#_SugeridoVentas Medida Color] | — | Válida |
| 3626bac7dded423e5eb0 | Última Actualización: | Values | FECHA ACTUALIZACIÓN[Fecha] | Min | Válida |
| 36a18c0a54a3338750c1 | Segmentación: LinkTable[Centro] | Values | LinkTable[Centro] | — | Válida |
| 402c900158d0c45172d8 | Entregas | Values | _Medidas[#_Entregas] | — | Válida |
| 41396ed0484c0273cd0e | Traspasos por Tecnología y Combustible | Category | LinkTable[Tecnología] | — | Válida |
| 41396ed0484c0273cd0e | Traspasos por Tecnología y Combustible | Category | LinkTable[Combustible Final] | — | Válida |
| 41396ed0484c0273cd0e | Traspasos por Tecnología y Combustible | Tooltips | Expresión «%TG #_Traspasos» | Cálculo visual | Válida |
| 41396ed0484c0273cd0e | Traspasos por Tecnología y Combustible | Y | _Medidas[#_Entregas] | — | Válida |
| 44a66b55b370abdab879 | Top 5 Gamas por Centro | Rows | LinkTable[Centro] | — | Válida |
| 44a66b55b370abdab879 | Top 5 Gamas por Centro | Values | _Medidas[#_TopMarcaGamaEntregas1] | — | Válida |
| 44a66b55b370abdab879 | Top 5 Gamas por Centro | Values | _Medidas[#_TopMarcaGamaEntregas2] | — | Válida |
| 44a66b55b370abdab879 | Top 5 Gamas por Centro | Values | _Medidas[#_TopMarcaGamaEntregas3] | — | Válida |
| 44a66b55b370abdab879 | Top 5 Gamas por Centro | Values | _Medidas[#_TopMarcaGamaEntregas4] | — | Válida |
| 44a66b55b370abdab879 | Top 5 Gamas por Centro | Values | _Medidas[#_TopMarcaGamaEntregas5] | — | Válida |
| 592e747308100dd8113c | Días (prom) en Inventario | Values | _Medidas[#_InventarioDías] | — | Válida |
| 6e118ef3aa762239d160 | Días (prom) en Inventario | Category | LinkTable[Marca Final] | — | Válida |
| 6e118ef3aa762239d160 | Días (prom) en Inventario | Category | LinkTable[Gama] | — | Válida |
| 6e118ef3aa762239d160 | Días (prom) en Inventario | Y | _Medidas[#_InventarioDías] | — | Válida |
| 7910cbc0d26a038a5564 | Inventario Total | Values | _Medidas[#_InventarioTotal] | — | Válida |
| 82d0f4427e9b3b681154 | Facturados No Entregados | Values | _Medidas[#_FacturadosNoEntregados] | — | Válida |
| 8ee494b46d9a450bab89 | Tendencia de Entregas e Inventario | Category | Calendario[Año] | — | Válida |
| 8ee494b46d9a450bab89 | Tendencia de Entregas e Inventario | Category | Calendario[Mes nombre] | — | Válida |
| 8ee494b46d9a450bab89 | Tendencia de Entregas e Inventario | Y | _Medidas[#_Entregas] | — | Válida |
| 8ee494b46d9a450bab89 | Tendencia de Entregas e Inventario | Y | _Medidas[#_InventarioTotal] | — | Válida |
| 8ee494b46d9a450bab89 | Tendencia de Entregas e Inventario | Y2 | _Medidas[#_InventarioMes] | — | Válida |
| 90eb6edb04bd74309e0b | Segmentación: LinkTable[Tecnología] | Values | LinkTable[Tecnología] | — | Válida |
| 9c918b1267702569032e | Sugerido Ventas | Values | _Medidas[#_SugeridoVentas] | — | Válida |
| afffef8b59e49e9c0e6e | Segmentación: Línea (LinkTable[Gama]) | Values | LinkTable[Gama] | — | Válida |
| b42e81a0aa20d09c09a8 | Segmentación: Departamento (LinkTable[Departamento Final]) | Values | LinkTable[Departamento Final] | — | Válida |
| d405429a1e8009556337 | Segmentación: LinkTable[Marca] | Values | LinkTable[Marca] | — | Válida |
| dbd012a5e917a42942d9 | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[Año] | — | Válida |
| dbd012a5e917a42942d9 | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[Mes nombre] | — | Válida |
| dbd012a5e917a42942d9 | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[# Día - Día Semana] | — | Válida |
| e7caab3862020b92c990 | Traspasos por Día de la Semana | Category | Calendario[Día Semana] | — | Válida |
| e7caab3862020b92c990 | Traspasos por Día de la Semana | Y | _Medidas[#_Traspasos] | — | Válida |
| ea05e880a0a6eec623ee | Inventario / Entregas Totales | Values | _Medidas[#_InventarioMes] | — | Válida |

## 9.5 Clientes C  (`0fb25469bde0887f2205`) — 26 visuales

| visual_id | Nombre | Tipo | Oculto | x | y | Ancho | Alto | z | Grupo | Clase | Formato huérfano | Estado de uso |
|---|---|---|---|---:|---:|---:|---:|---:|---|---|---|---|
| 0c794a8782a4e57d32bd | Clientes | textbox | No | 10 | 8 | 303 | 59 | 1000 | — | Decorativo | No | En uso |
| 375858f287e6c11cb354 | Segmentación: LinkTable[Centro] | slicer | No | 531 | 80 | 161 | 71 | 13000 | — | Con binding válido | No | En uso |
| 39e8ab2b7706e3130274 | Segmentación: Fecha (Calendario[Año]) | slicer | No | 8 | 80 | 140 | 71 | 7000 | — | Con binding válido | No | En uso |
| 3e9ac422aef864db6798 | Segmentación: Línea (LinkTable[Gama]) | slicer | No | 267 | 80 | 105 | 71 | 8000 | — | Con binding válido | No | En uso |
| 3fce01caf1df118bb191 | Clientes | card | No | 187 | 164 | 155 | 71 | 6000 | — | Con binding válido | No | En uso |
| 4787e4c47e1307b17303 | Forma sin título | shape | No | 307 | 20 | 16 | 42 | 2000 | — | Decorativo | No | En uso |
| 61ad1ffaf3cff08bbae0 | Segmentación: Tercero[Recurrencia] | slicer | No | 1003 | 81 | 154 | 70 | 14000 | — | Con binding válido | No | En uso |
| 62872e88ad78ce9451e0 | Segmentación: LinkTable[Marca] | slicer | No | 158 | 81 | 101 | 70 | 9000 | — | Con binding válido | No | En uso |
| 6d631fbe5f10b68bb65c | Segmentación: LinkTable[Combustible] | slicer | No | 847 | 80 | 147 | 70 | 12000 | — | Con binding válido | No | En uso |
| 6d68030204ba3d5200e4 | Entregas por Género | pieChart | No | 7 | 243 | 376 | 232 | 19000 | — | Con binding válido | No | En uso |
| 71ee488f00c358c3a1dc | Imagen: Logo-Nebula_(1)5102427375064219.png | image | No | 1164 | 16 | 88 | 45 | 4000 | — | Decorativo | No | En uso |
| 748584183cb632c6fa29 | Meses (prom) desde Última Entrega a Hoy | card | No | 898 | 165 | 391 | 70 | 16000 | — | Con binding válido | No | En uso |
| 759768999c875223c1f4 | Inventario por Centro | pivotTable | No | 8 | 778 | 721 | 407 | 21000 | — | Con binding válido | No | En uso |
| 778f30ffa7277e03da0a | Tendencia de Entregas y Clientes | lineClusteredColumnComboChart | No | 392 | 243 | 613 | 232 | 20000 | — | Con binding válido | No | En uso |
| 7fd93ec895d08067da73 | Entregas por Tipo de Compra | pieChart | No | 1014 | 243 | 277 | 232 | 25000 | — | Con binding válido | No | En uso |
| 874ba802e22b0b77d0fa | Forma sin título | shape | No | 0 | 0 | 1299 | 157 | 0 | — | Decorativo | No | En uso |
| 8a68655984e50dbc74b3 | Días (prom) entre Entregas | card | No | 634 | 164 | 243 | 70 | 18000 | — | Con binding válido | No | En uso |
| 9e1400f7bc15b231a9de | Entregas por Cliente | clusteredBarChart | No | 736 | 778 | 554 | 414 | 24000 | — | Con binding válido | No | En uso |
| b74c3436047f10cafef0 | Segmentación: LinkTable[Tecnología] | slicer | No | 701 | 80 | 136 | 70 | 10000 | — | Con binding válido | No | En uso |
| d63e6b7e93fee89323fd | Segmentación: Tipo/Genero (Tercero[Tipo Tercero]) | slicer | No | 1164 | 80 | 125 | 71 | 15000 | — | Con binding válido | No | En uso |
| db7b095a670fdc216724 | Última Actualización: | card | No | 323 | 17 | 214 | 52 | 3000 | — | Con binding válido | No | En uso |
| dc95de2e02498dea440d | Recurrencia de Clientes | clusteredColumnChart | No | 8 | 482 | 574 | 286 | 23000 | — | Con binding válido | No | En uso |
| e76808b235cc6c287076 | Entregas | card | No | 50 | 164 | 116 | 71 | 5000 | — | Con binding válido | No | En uso |
| e9e341c33b92e6532aab | Entregas (prom) por Cliente | card | No | 363 | 164 | 254 | 71 | 17000 | — | Con binding válido | No | En uso |
| f0c8ba897a0f3c137551 | Segmentación: Departamento (LinkTable[Departamento Final]) | slicer | No | 376 | 80 | 151 | 71 | 11000 | — | Con binding válido | No | En uso |
| f4874cc538a881174378 | Clientes por Marca y Línea | clusteredBarChart | No | 593 | 482 | 696 | 286 | 22000 | — | Con binding válido | No | En uso |

Bindings de Clientes C  (43):

| visual_id | Visual | Rol | Campo | Agregación | Referencia |
|---|---|---|---|---|---|
| 375858f287e6c11cb354 | Segmentación: LinkTable[Centro] | Values | LinkTable[Centro] | — | Válida |
| 39e8ab2b7706e3130274 | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[Año] | — | Válida |
| 39e8ab2b7706e3130274 | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[Mes nombre] | — | Válida |
| 39e8ab2b7706e3130274 | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[# Día - Día Semana] | — | Válida |
| 3e9ac422aef864db6798 | Segmentación: Línea (LinkTable[Gama]) | Values | LinkTable[Gama] | — | Válida |
| 3fce01caf1df118bb191 | Clientes | Values | _Medidas[#_Clientes] | — | Válida |
| 61ad1ffaf3cff08bbae0 | Segmentación: Tercero[Recurrencia] | Values | Tercero[Recurrencia] | — | Válida |
| 62872e88ad78ce9451e0 | Segmentación: LinkTable[Marca] | Values | LinkTable[Marca] | — | Válida |
| 6d631fbe5f10b68bb65c | Segmentación: LinkTable[Combustible] | Values | LinkTable[Combustible] | — | Válida |
| 6d68030204ba3d5200e4 | Entregas por Género | Category | Tercero[Genero] | — | Válida |
| 6d68030204ba3d5200e4 | Entregas por Género | Y | _Medidas[#_Entregas] | — | Válida |
| 748584183cb632c6fa29 | Meses (prom) desde Última Entrega a Hoy | Values | _Medidas[#_MesVisitaHoy] | — | Válida |
| 759768999c875223c1f4 | Inventario por Centro | Rows | LinkTable[Centro] | — | Válida |
| 759768999c875223c1f4 | Inventario por Centro | Rows | LinkTable[Marca] | — | Válida |
| 759768999c875223c1f4 | Inventario por Centro | Rows | LinkTable[Gama] | — | Válida |
| 759768999c875223c1f4 | Inventario por Centro | Rows | Tercero[Tercero] | — | Válida |
| 759768999c875223c1f4 | Inventario por Centro | Values | _Medidas[#_Entregas] | — | Válida |
| 759768999c875223c1f4 | Inventario por Centro | Values | _Medidas[#_Clientes] | — | Válida |
| 759768999c875223c1f4 | Inventario por Centro | Values | Tercero[Visitas] | Sum | Válida |
| 759768999c875223c1f4 | Inventario por Centro | Values | _Medidas[#_RecurrenciaDías] | — | Válida |
| 759768999c875223c1f4 | Inventario por Centro | Values | _Medidas[#_MesVisitaHoy] | — | Válida |
| 778f30ffa7277e03da0a | Tendencia de Entregas y Clientes | Category | Calendario[Año] | — | Válida |
| 778f30ffa7277e03da0a | Tendencia de Entregas y Clientes | Category | Calendario[Mes nombre] | — | Válida |
| 778f30ffa7277e03da0a | Tendencia de Entregas y Clientes | Y | _Medidas[#_Clientes] | — | Válida |
| 778f30ffa7277e03da0a | Tendencia de Entregas y Clientes | Y2 | _Medidas[#_Entregas] | — | Válida |
| 7fd93ec895d08067da73 | Entregas por Tipo de Compra | Category | entregas_totales[Tipo_de_Compra] | — | Válida |
| 7fd93ec895d08067da73 | Entregas por Tipo de Compra | Y | _Medidas[#_Entregas] | — | Válida |
| 7fd93ec895d08067da73 | Entregas por Tipo de Compra | Formato/propiedad | Tercero[Genero] | — | Válida |
| 8a68655984e50dbc74b3 | Días (prom) entre Entregas | Values | _Medidas[#_RecurrenciaDías] | — | Válida |
| 9e1400f7bc15b231a9de | Entregas por Cliente | Category | Tercero[Tercero] | — | Válida |
| 9e1400f7bc15b231a9de | Entregas por Cliente | Y | _Medidas[#_Entregas] | — | Válida |
| b74c3436047f10cafef0 | Segmentación: LinkTable[Tecnología] | Values | LinkTable[Tecnología] | — | Válida |
| d63e6b7e93fee89323fd | Segmentación: Tipo/Genero (Tercero[Tipo Tercero]) | Values | Tercero[Tipo Tercero] | — | Válida |
| d63e6b7e93fee89323fd | Segmentación: Tipo/Genero (Tercero[Tipo Tercero]) | Values | Tercero[Genero] | — | Válida |
| db7b095a670fdc216724 | Última Actualización: | Values | FECHA ACTUALIZACIÓN[Fecha] | Min | Válida |
| dc95de2e02498dea440d | Recurrencia de Clientes | Category | Tercero[Recurrencia] | — | Válida |
| dc95de2e02498dea440d | Recurrencia de Clientes | Y | _Medidas[#_Clientes] | — | Válida |
| e76808b235cc6c287076 | Entregas | Values | _Medidas[#_Entregas] | — | Válida |
| e9e341c33b92e6532aab | Entregas (prom) por Cliente | Values | _Medidas[#_Recurrencia] | — | Válida |
| f0c8ba897a0f3c137551 | Segmentación: Departamento (LinkTable[Departamento Final]) | Values | LinkTable[Departamento Final] | — | Válida |
| f4874cc538a881174378 | Clientes por Marca y Línea | Category | LinkTable[Marca] | — | Válida |
| f4874cc538a881174378 | Clientes por Marca y Línea | Category | LinkTable[Gama] | — | Válida |
| f4874cc538a881174378 | Clientes por Marca y Línea | Y | _Medidas[#_Clientes] | — | Válida |

## 9.6 Clientes (`3095349bcb0e2043a100`) — 37 visuales

| visual_id | Nombre | Tipo | Oculto | x | y | Ancho | Alto | z | Grupo | Clase | Formato huérfano | Estado de uso |
|---|---|---|---|---:|---:|---:|---:|---:|---|---|---|---|
| 0bb02c26bb560d80a903 | Clientes | textbox | No | 10 | 8 | 303 | 59 | 10000 | — | Decorativo | No | En uso |
| 1871b0b6a115270d185a | Imagen: Logo-Nebula_(1)5102427375064219.png | image | No | 1164 | 16 | 88 | 45 | 13000 | — | Decorativo | No | En uso |
| 1becd2e0890dad89301e | Segmentación: Tercero[Recurrencia] | slicer | No | 1006 | 81 | 135 | 69 | 23000 | — | Con binding válido | No | En uso |
| 2c392576e4c6283300b5 | Entregas por Género | pieChart | No | 8 | 241 | 376 | 214 | 28000 | — | Con binding válido | No | En uso |
| 38d24eb802586581bd1e | Entregas (prom) por Cliente | card | No | 244 | 164 | 254 | 71 | 26000 | — | Con binding válido | No | En uso |
| 3a4066b27ab2907580a5 | Segmentación: LinkTable[Marca] | slicer | No | 158 | 81 | 101 | 70 | 18000 | — | Con binding válido | No | En uso |
| 3a5a1e695409a5ad8162 | Segmentación: LinkTable[Combustible] | slicer | No | 852 | 80 | 147 | 70 | 21000 | — | Con binding válido | No | En uso |
| 3b8e47223c907629b807 | Detalle | shape | No | 1174 | 209 | 100 | 24 | 34000 | — | Botón/acción | No | En uso |
| 4d52bd3235a8633079ee | Entregas | card | No | 14 | 163 | 99 | 71 | 14000 | — | Con binding válido | No | En uso |
| 51c8956d90e79c705758 | Detalle por Centro, Marca, Línea y Cliente | pivotTable | Sí | 8 | 242 | 1263 | 470 | 36000 | — | Con binding válido | No | En uso |
| 54f5398f1bd0910527ea | Segmentación: Tipo/Genero (Tercero[Tipo Tercero]) | slicer | No | 1149 | 81 | 125 | 71 | 24000 | — | Con binding válido | No | En uso |
| 5b95f1f686e1a0c1420a | Meses (prom) desde Última Entrega a Hoy | card | No | 773 | 164 | 386 | 71 | 25000 | — | Con binding válido | No | En uso |
| 65111746580a853ed972 | Clientes por Marca y Línea | clusteredBarChart | No | 8 | 463 | 439 | 247 | 30000 | — | Con binding válido | No | En uso |
| 706891135278b085b0b9 | Segmentación: Departamento (LinkTable[Departamento Final]) | slicer | No | 380 | 80 | 151 | 71 | 20000 | — | Con binding válido | No | En uso |
| 70818cd693ed639551dd | Entregas por Cliente | clusteredBarChart | No | 896 | 464 | 376 | 247 | 33000 | — | Con binding válido | No | En uso |
| 755ada1a1a05b0a47030 | Segmentación: LinkTable[Centro] | slicer | No | 537 | 81 | 161 | 71 | 22000 | — | Con binding válido | No | En uso |
| 7bf7d3b5b05a550ce3a4 | Inventario | shape | No | 1314 | 455 | 100 | 24 | 2000 | — | Botón/acción | No | En uso |
| 7e984df61598b839e0b1 | Días (prom) entre Entregas | card | No | 514 | 164 | 243 | 70 | 27000 | — | Con binding válido | No | En uso |
| 85865030b7c81132ad03 | Traspasos por Día de la Semana | clusteredColumnChart | Sí | 8 | 252 | 663 | 229 | 0 | — | Con binding válido | No | Uso desconocido |
| 9df745a2547e6bd90996 | Forma sin título | shape | Sí | 943 | 692 | 20 | 21 | 5000 | — | Decorativo | No | Uso desconocido |
| 9f797abb53906b421242 | Última Actualización: | card | No | 323 | 17 | 214 | 52 | 12000 | — | Con binding válido | No | En uso |
| a6e54c22066704660280 | Mes Inventario por debajo de 1              Mes Inventario E [texto recortado] | textbox | Sí | 451 | 687 | 757 | 33 | 8000 | — | Decorativo | No | Uso desconocido |
| a7c952e6466707be250e | Segmentación: LinkTable[Tecnología] | slicer | No | 707 | 80 | 136 | 70 | 19000 | — | Con binding válido | No | En uso |
| b0ab326766b14c79844b | Gamas | shape | Sí | 1156 | 470 | 100 | 24 | 9000 | — | Botón/acción | No | Uso desconocido |
| b1ef52654ec5303d6e37 | Recurrencia de Clientes | clusteredColumnChart | No | 455 | 464 | 432 | 247 | 31000 | — | Con binding válido | No | En uso |
| c262e6731a295a288890 | Segmentación: Fecha (Calendario[Año]) | slicer | No | 8 | 80 | 140 | 71 | 16000 | — | Con binding válido | No | En uso |
| c629c831d3de974b26d5 | Tendencia de Entregas y Clientes | lineClusteredColumnComboChart | No | 393 | 241 | 602 | 214 | 29000 | — | Con binding válido | No | En uso |
| cd7838c059089c9badd0 | Inventario por Centro | pivotTable | Sí | 450 | 458 | 822 | 224 | 3000 | — | Con binding válido | No | Uso desconocido |
| ceccde20951276a15a81 | Entregas por Tipo de Compra | pieChart | No | 1003 | 241 | 269 | 214 | 32000 | — | Con binding válido | No | En uso |
| d6bc6282776644c4417d | Forma sin título | shape | No | 0 | 0 | 1299 | 157 | 1000 | — | Decorativo | No | En uso |
| e22a8995060e6ce1ab79 | Pedido mínimo: (Total de entregas * 1- Inventario total) " | textbox | Sí | 655 | 459 | 341 | 38 | 7000 | — | Decorativo | No | Uso desconocido |
| e583e8de50183546d0dd | Forma sin título | shape | Sí | 1138 | 692 | 21 | 21 | 6000 | — | Decorativo | No | Uso desconocido |
| ec26cae3d30608145ac8 | Clientes | card | No | 138 | 164 | 91 | 71 | 15000 | — | Con binding válido | No | En uso |
| f2c25df69690dd78dd13 | Forma sin título | shape | Sí | 738 | 694 | 19 | 19 | 4000 | — | Decorativo | No | Uso desconocido |
| f5ecf56f97a068555988 | General | shape | Sí | 1171 | 209 | 100 | 24 | 35000 | — | Botón/acción | No | En uso |
| f86df0070ed95480cdd5 | Segmentación: Línea (LinkTable[Gama]) | slicer | No | 267 | 80 | 105 | 71 | 17000 | — | Con binding válido | No | En uso |
| fc2da6abe0e9ed16007d | Forma sin título | shape | No | 307 | 20 | 16 | 42 | 11000 | — | Decorativo | No | En uso |

Bindings de Clientes (61):

| visual_id | Visual | Rol | Campo | Agregación | Referencia |
|---|---|---|---|---|---|
| 1becd2e0890dad89301e | Segmentación: Tercero[Recurrencia] | Values | Tercero[Recurrencia] | — | Válida |
| 2c392576e4c6283300b5 | Entregas por Género | Category | Tercero[Genero] | — | Válida |
| 2c392576e4c6283300b5 | Entregas por Género | Y | _Medidas[#_Entregas] | — | Válida |
| 38d24eb802586581bd1e | Entregas (prom) por Cliente | Values | _Medidas[#_Recurrencia] | — | Válida |
| 3a4066b27ab2907580a5 | Segmentación: LinkTable[Marca] | Values | LinkTable[Marca] | — | Válida |
| 3a5a1e695409a5ad8162 | Segmentación: LinkTable[Combustible] | Values | LinkTable[Combustible] | — | Válida |
| 4d52bd3235a8633079ee | Entregas | Values | _Medidas[#_Entregas] | — | Válida |
| 51c8956d90e79c705758 | Detalle por Centro, Marca, Línea y Cliente | Rows | LinkTable[Centro] | — | Válida |
| 51c8956d90e79c705758 | Detalle por Centro, Marca, Línea y Cliente | Rows | LinkTable[Marca] | — | Válida |
| 51c8956d90e79c705758 | Detalle por Centro, Marca, Línea y Cliente | Rows | LinkTable[Gama] | — | Válida |
| 51c8956d90e79c705758 | Detalle por Centro, Marca, Línea y Cliente | Rows | Tercero[Tercero] | — | Válida |
| 51c8956d90e79c705758 | Detalle por Centro, Marca, Línea y Cliente | Values | _Medidas[#_Entregas] | — | Válida |
| 51c8956d90e79c705758 | Detalle por Centro, Marca, Línea y Cliente | Values | _Medidas[#_Clientes] | — | Válida |
| 51c8956d90e79c705758 | Detalle por Centro, Marca, Línea y Cliente | Values | Tercero[Visitas] | Sum | Válida |
| 51c8956d90e79c705758 | Detalle por Centro, Marca, Línea y Cliente | Values | _Medidas[#_RecurrenciaDías] | — | Válida |
| 51c8956d90e79c705758 | Detalle por Centro, Marca, Línea y Cliente | Values | _Medidas[#_MesVisitaHoy] | — | Válida |
| 54f5398f1bd0910527ea | Segmentación: Tipo/Genero (Tercero[Tipo Tercero]) | Values | Tercero[Tipo Tercero] | — | Válida |
| 54f5398f1bd0910527ea | Segmentación: Tipo/Genero (Tercero[Tipo Tercero]) | Values | Tercero[Genero] | — | Válida |
| 5b95f1f686e1a0c1420a | Meses (prom) desde Última Entrega a Hoy | Values | _Medidas[#_MesVisitaHoy] | — | Válida |
| 65111746580a853ed972 | Clientes por Marca y Línea | Category | LinkTable[Marca] | — | Válida |
| 65111746580a853ed972 | Clientes por Marca y Línea | Category | LinkTable[Gama] | — | Válida |
| 65111746580a853ed972 | Clientes por Marca y Línea | Y | _Medidas[#_Clientes] | — | Válida |
| 706891135278b085b0b9 | Segmentación: Departamento (LinkTable[Departamento Final]) | Values | LinkTable[Departamento Final] | — | Válida |
| 70818cd693ed639551dd | Entregas por Cliente | Category | Tercero[Tercero] | — | Válida |
| 70818cd693ed639551dd | Entregas por Cliente | Y | _Medidas[#_Entregas] | — | Válida |
| 755ada1a1a05b0a47030 | Segmentación: LinkTable[Centro] | Values | LinkTable[Centro] | — | Válida |
| 7e984df61598b839e0b1 | Días (prom) entre Entregas | Values | _Medidas[#_RecurrenciaDías] | — | Válida |
| 85865030b7c81132ad03 | Traspasos por Día de la Semana | Category | Calendario[Día Semana] | — | Válida |
| 85865030b7c81132ad03 | Traspasos por Día de la Semana | Y | _Medidas[#_Traspasos] | — | Válida |
| 9f797abb53906b421242 | Última Actualización: | Values | FECHA ACTUALIZACIÓN[Fecha] | Min | Válida |
| a7c952e6466707be250e | Segmentación: LinkTable[Tecnología] | Values | LinkTable[Tecnología] | — | Válida |
| b1ef52654ec5303d6e37 | Recurrencia de Clientes | Category | Tercero[Recurrencia] | — | Válida |
| b1ef52654ec5303d6e37 | Recurrencia de Clientes | Y | _Medidas[#_Clientes] | — | Válida |
| c262e6731a295a288890 | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[Año] | — | Válida |
| c262e6731a295a288890 | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[Mes nombre] | — | Válida |
| c262e6731a295a288890 | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[# Día - Día Semana] | — | Válida |
| c629c831d3de974b26d5 | Tendencia de Entregas y Clientes | Category | Calendario[Año] | — | Válida |
| c629c831d3de974b26d5 | Tendencia de Entregas y Clientes | Category | Calendario[Mes nombre] | — | Válida |
| c629c831d3de974b26d5 | Tendencia de Entregas y Clientes | Y | _Medidas[#_Clientes] | — | Válida |
| c629c831d3de974b26d5 | Tendencia de Entregas y Clientes | Y2 | _Medidas[#_Entregas] | — | Válida |
| cd7838c059089c9badd0 | Inventario por Centro | Rows | LinkTable[Centro] | — | Válida |
| cd7838c059089c9badd0 | Inventario por Centro | Rows | LinkTable[Marca] | — | Válida |
| cd7838c059089c9badd0 | Inventario por Centro | Rows | LinkTable[Gama] | — | Válida |
| cd7838c059089c9badd0 | Inventario por Centro | Values | _Medidas[#_Entregas] | — | Válida |
| cd7838c059089c9badd0 | Inventario por Centro | Values | _Medidas[#_FacturadosNoEntregados] | — | Válida |
| cd7838c059089c9badd0 | Inventario por Centro | Values | _Medidas[#_Entregas + #_FacturadosNoEntregados] | — | Válida |
| cd7838c059089c9badd0 | Inventario por Centro | Values | _Medidas[#_InventarioMes] | — | Válida |
| cd7838c059089c9badd0 | Inventario por Centro | Values | _Medidas[#_InventarioDisponible] | — | Válida |
| cd7838c059089c9badd0 | Inventario por Centro | Values | _Medidas[#_InventarioReserva] | — | Válida |
| cd7838c059089c9badd0 | Inventario por Centro | Values | _Medidas[#_InventarioCustodioCompras] | — | Válida |
| cd7838c059089c9badd0 | Inventario por Centro | Values | _Medidas[#_InventarioPacto] | — | Válida |
| cd7838c059089c9badd0 | Inventario por Centro | Values | _Medidas[#_InventarioTotal] | — | Válida |
| cd7838c059089c9badd0 | Inventario por Centro | Values | _Medidas[#_SugeridoVentas] | — | Válida |
| cd7838c059089c9badd0 | Inventario por Centro | Values | _Medidas[#_InventarioDías] | — | Válida |
| cd7838c059089c9badd0 | Inventario por Centro | Formato/propiedad | _Medidas[#_InventarioMes Color] | — | Válida |
| cd7838c059089c9badd0 | Inventario por Centro | Formato/propiedad | _Medidas[#_SugeridoVentas Medida Color] | — | Válida |
| ceccde20951276a15a81 | Entregas por Tipo de Compra | Category | entregas_totales[Tipo_de_Compra] | — | Válida |
| ceccde20951276a15a81 | Entregas por Tipo de Compra | Y | _Medidas[#_Entregas] | — | Válida |
| ceccde20951276a15a81 | Entregas por Tipo de Compra | Formato/propiedad | Tercero[Genero] | — | Válida |
| ec26cae3d30608145ac8 | Clientes | Values | _Medidas[#_Clientes] | — | Válida |
| f86df0070ed95480cdd5 | Segmentación: Línea (LinkTable[Gama]) | Values | LinkTable[Gama] | — | Válida |

## 9.7 Comparativa D (`4e9f4a91a6156f3ae9cb`) — 29 visuales

| visual_id | Nombre | Tipo | Oculto | x | y | Ancho | Alto | z | Grupo | Clase | Formato huérfano | Estado de uso |
|---|---|---|---|---:|---:|---:|---:|---:|---|---|---|---|
| 09f2e23e825c2697154f | Segmentación: Línea (LinkTable[Gama]) | slicer | No | 267 | 80 | 105 | 71 | 7000 | — | Con binding válido | No | En uso |
| 0d16339da7a6d6c47f39 | Usados | card | No | 212 | 166 | 116 | 71 | 14000 | — | Con binding válido | No | En uso |
| 212c0526bc99a6493e30 | Participación Mercado Nacional | azureMap | No | 8 | 544 | 293 | 318 | 12000 | — | Con binding válido | No | En uso |
| 21f954c710a9d2fee3ec | Traspasos Finandina | card | No | 549 | 165 | 197 | 70 | 4000 | — | Con binding válido | No | En uso |
| 2f4264bbfb61e18ab188 | Segmentación: LinkTable[Tecnología] | slicer | No | 532 | 80 | 136 | 70 | 9000 | — | Con binding válido | No | En uso |
| 36f07fec2e8a57e2d792 | Participación Mercado Nacional | card | No | 775 | 241 | 449 | 71 | 16000 | — | Con binding válido | No | En uso |
| 3c76b53aa4d7d0ae4431 | Segmentación: Rango (entregas_totales[Rango Valor #]) | slicer | No | 987 | 80 | 213 | 70 | 30000 | — | Con binding válido | No | En uso |
| 3e7ec8b23f1fd3d0c54e | Segmentación: Departamento (LinkTable[Departamento Final]) | slicer | No | 376 | 80 | 151 | 71 | 10000 | — | Con binding válido | No | En uso |
| 4837f824708567cc4a1c | Participación Usados | card | No | 1011 | 166 | 215 | 70 | 23000 | — | Con binding válido | No | En uso |
| 4a242325339b6133d24c | Última Actualización: | card | No | 517 | 16 | 214 | 52 | 3000 | — | Con binding válido | No | En uso |
| 55abaaa77e5290face96 | Segmentación: LinkTable[Combustible] | slicer | No | 673 | 80 | 151 | 71 | 11000 | — | Con binding válido | No | En uso |
| 5d439b21207eb9385b8f | Imagen: Logo-Nebula_(1)5102427375064219.png | image | No | 1164 | 16 | 88 | 45 | 5000 | — | Decorativo | No | En uso |
| 61b96812fb8e0bf3380f | Análisis de Mercado - Finandina | textbox | No | 10 | 9 | 499 | 58 | 1000 | — | Decorativo | No | En uso |
| 6736ca53593863f1fb06 | Forma sin título | shape | No | 500 | 16 | 16 | 42 | 2000 | — | Decorativo | No | En uso |
| 8819bdb06ef3ce573185 | Entregas Traspasos y Matrículas por Centro y Marca | pivotTable | No | 301 | 544 | 486 | 318 | 13000 | — | Con binding válido | No | En uso |
| 8f2c9ac33265f938a863 | Tendencia Tecnología y Combustible | lineClusteredColumnComboChart | No | 796 | 544 | 497 | 318 | 17000 | — | Con binding válido | No | En uso |
| a8b3b0a75e044a34cfe9 | Tendencia de Entregas vs Traspasos y Matrículas | lineClusteredColumnComboChart | No | 624 | 319 | 668 | 218 | 24000 | — | Con binding válido | No | En uso |
| ac023611ed758fcf2dff | Segmentación: LinkTable[Tipo] | slicer | No | 829 | 80 | 151 | 71 | 18000 | — | Con binding válido | No | En uso |
| ad7a30ce7541d1c8675b | Entregas por Día de la Semana | clusteredColumnChart | No | 9 | 319 | 606 | 216 | 27000 | — | Con binding válido | No | En uso |
| bca0ee0ea5b15511653b | Segmentación: LinkTable[Marca] | slicer | No | 161 | 80 | 99 | 71 | 8000 | — | Con binding válido | No | En uso |
| c0b505e2b4ffa356f12b | Segmentación: Fecha (Calendario[Año]) | slicer | No | 8 | 80 | 148 | 71 | 6000 | — | Con binding válido | No | En uso |
| c0c66cbf96aeb9934ef7 | Total Entregas | card | No | 79 | 241 | 249 | 71 | 20000 | — | Con binding válido | No | En uso |
| c36567964a798dd900f5 | Nuevos | card | No | 79 | 165 | 116 | 71 | 19000 | — | Con binding válido | No | En uso |
| cad46274a8c3b7d14fb5 | Entregas por Precio de venta Vehículos | lineChart | No | 8 | 1184 | 1285 | 307 | 29000 | — | Con binding válido | No | En uso |
| d6d5ddf82cb799ae1656 | Participación Nuevos | card | No | 775 | 166 | 206 | 70 | 22000 | — | Con binding válido | No | En uso |
| d70a41a1a25ab3cb6f7d | Forma sin título | shape | No | 0 | 0 | 1299 | 157 | 0 | — | Decorativo | No | En uso |
| dd362712fb7dadba912d | Tendencia Tecnología y Combustible | lineClusteredColumnComboChart | No | 8 | 869 | 1284 | 307 | 25000 | — | Con binding válido | No | En uso |
| eeb446978198217e9ff0 | Mercado Nacional | card | No | 357 | 241 | 388 | 71 | 21000 | — | Con binding válido | No | En uso |
| f6fb8eb73c00697a6496 | Matrículas RUNT | card | No | 358 | 166 | 172 | 71 | 15000 | — | Con binding válido | No | En uso |

Bindings de Comparativa D (46):

| visual_id | Visual | Rol | Campo | Agregación | Referencia |
|---|---|---|---|---|---|
| 09f2e23e825c2697154f | Segmentación: Línea (LinkTable[Gama]) | Values | LinkTable[Gama] | — | Válida |
| 0d16339da7a6d6c47f39 | Usados | Values | _Medidas[#_Entregas] | — | Válida |
| 212c0526bc99a6493e30 | Participación Mercado Nacional | Category | LinkTable[País] | — | Válida |
| 212c0526bc99a6493e30 | Participación Mercado Nacional | Size | _Medidas[%_ Mercado Nacional] | — | Válida |
| 21f954c710a9d2fee3ec | Traspasos Finandina | Values | _Medidas[#_Traspasos] | — | Válida |
| 2f4264bbfb61e18ab188 | Segmentación: LinkTable[Tecnología] | Values | LinkTable[Tecnología] | — | Válida |
| 36f07fec2e8a57e2d792 | Participación Mercado Nacional | Values | _Medidas[%_ Mercado Nacional] | — | Válida |
| 3c76b53aa4d7d0ae4431 | Segmentación: Rango (entregas_totales[Rango Valor #]) | Values | entregas_totales[Rango Valor #] | — | Válida |
| 3e7ec8b23f1fd3d0c54e | Segmentación: Departamento (LinkTable[Departamento Final]) | Values | LinkTable[Departamento Final] | — | Válida |
| 4837f824708567cc4a1c | Participación Usados | Values | _Medidas[%_ Mercado Nacional] | — | Válida |
| 4a242325339b6133d24c | Última Actualización: | Values | FECHA ACTUALIZACIÓN[Fecha] | Min | Válida |
| 55abaaa77e5290face96 | Segmentación: LinkTable[Combustible] | Values | LinkTable[Combustible] | — | Válida |
| 8819bdb06ef3ce573185 | Entregas Traspasos y Matrículas por Centro y Marca | Rows | LinkTable[Departamento Final] | — | Válida |
| 8819bdb06ef3ce573185 | Entregas Traspasos y Matrículas por Centro y Marca | Values | _Medidas[#_Entregas] | — | Válida |
| 8819bdb06ef3ce573185 | Entregas Traspasos y Matrículas por Centro y Marca | Values | _Medidas[#_ Mercado Nacional] | — | Válida |
| 8819bdb06ef3ce573185 | Entregas Traspasos y Matrículas por Centro y Marca | Values | _Medidas[%_ Mercado Nacional] | — | Válida |
| 8f2c9ac33265f938a863 | Tendencia Tecnología y Combustible | Category | LinkTable[Tecnología] | — | Válida |
| 8f2c9ac33265f938a863 | Tendencia Tecnología y Combustible | Category | LinkTable[Combustible Final] | — | Válida |
| 8f2c9ac33265f938a863 | Tendencia Tecnología y Combustible | Y | _Medidas[#_Entregas] | — | Válida |
| 8f2c9ac33265f938a863 | Tendencia Tecnología y Combustible | Y2 | _Medidas[#_ Mercado Nacional] | — | Válida |
| a8b3b0a75e044a34cfe9 | Tendencia de Entregas vs Traspasos y Matrículas | Category | Calendario[Año] | — | Válida |
| a8b3b0a75e044a34cfe9 | Tendencia de Entregas vs Traspasos y Matrículas | Category | Calendario[Mes nombre] | — | Válida |
| a8b3b0a75e044a34cfe9 | Tendencia de Entregas vs Traspasos y Matrículas | Series | LinkTable[Tipo] | — | Válida |
| a8b3b0a75e044a34cfe9 | Tendencia de Entregas vs Traspasos y Matrículas | Y | _Medidas[#_Entregas] | — | Válida |
| a8b3b0a75e044a34cfe9 | Tendencia de Entregas vs Traspasos y Matrículas | Y2 | _Medidas[#_Matrículas] | — | Válida |
| a8b3b0a75e044a34cfe9 | Tendencia de Entregas vs Traspasos y Matrículas | Y2 | _Medidas[#_Traspasos] | — | Válida |
| ac023611ed758fcf2dff | Segmentación: LinkTable[Tipo] | Values | LinkTable[Tipo] | — | Válida |
| ad7a30ce7541d1c8675b | Entregas por Día de la Semana | Category | Calendario[Día Semana] | — | Válida |
| ad7a30ce7541d1c8675b | Entregas por Día de la Semana | Y | _Medidas[#_Entregas] | — | Válida |
| bca0ee0ea5b15511653b | Segmentación: LinkTable[Marca] | Values | LinkTable[Marca] | — | Válida |
| c0b505e2b4ffa356f12b | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[Año] | — | Válida |
| c0b505e2b4ffa356f12b | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[Mes nombre] | — | Válida |
| c0b505e2b4ffa356f12b | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[# Día - Día Semana] | — | Válida |
| c0c66cbf96aeb9934ef7 | Total Entregas | Values | _Medidas[#_Entregas] | — | Válida |
| c36567964a798dd900f5 | Nuevos | Values | _Medidas[#_Entregas] | — | Válida |
| cad46274a8c3b7d14fb5 | Entregas por Precio de venta Vehículos | Category | Calendario[Año] | — | Válida |
| cad46274a8c3b7d14fb5 | Entregas por Precio de venta Vehículos | Category | Calendario[Mes nombre] | — | Válida |
| cad46274a8c3b7d14fb5 | Entregas por Precio de venta Vehículos | Series | entregas_totales[Rango Valor #] | — | Válida |
| cad46274a8c3b7d14fb5 | Entregas por Precio de venta Vehículos | Y | _Medidas[#_Entregas] | — | Válida |
| d6d5ddf82cb799ae1656 | Participación Nuevos | Values | _Medidas[%_ Mercado Nacional] | — | Válida |
| dd362712fb7dadba912d | Tendencia Tecnología y Combustible | Category | LinkTable[Marca Final] | — | Válida |
| dd362712fb7dadba912d | Tendencia Tecnología y Combustible | Category | LinkTable[Gama Final] | — | Válida |
| dd362712fb7dadba912d | Tendencia Tecnología y Combustible | Y | _Medidas[#_Entregas] | — | Válida |
| dd362712fb7dadba912d | Tendencia Tecnología y Combustible | Y2 | _Medidas[#_ Mercado Nacional] | — | Válida |
| eeb446978198217e9ff0 | Mercado Nacional | Values | _Medidas[#_ Mercado Nacional] | — | Válida |
| f6fb8eb73c00697a6496 | Matrículas RUNT | Values | _Medidas[#_Matrículas] | — | Válida |

## 9.8 Comparativa  (`142283710a501749aa2c`) — 44 visuales

| visual_id | Nombre | Tipo | Oculto | x | y | Ancho | Alto | z | Grupo | Clase | Formato huérfano | Estado de uso |
|---|---|---|---|---:|---:|---:|---:|---:|---|---|---|---|
| 0644c980d2e91c737989 | Participación Mercado Nacional | azureMap | No | 657 | 289 | 199 | 235 | 25000 | — | Con binding válido | No | En uso |
| 0f7f36803710b4151c10 | Segmentación: LinkTable[Tipo] | slicer | No | 829 | 80 | 151 | 71 | 31000 | — | Con binding válido | No | En uso |
| 102134738a5d4eb1bb27 | Última Actualización: | card | No | 517 | 16 | 214 | 52 | 16000 | — | Con binding válido | No | En uso |
| 1201f429a9137b5820ea | Segmentación: LinkTable[Marca] | slicer | No | 161 | 80 | 99 | 71 | 21000 | — | Con binding válido | No | En uso |
| 1224463e9e8b8ec49540 | Segmentación: Fecha (Calendario[Año]) | slicer | No | 8 | 80 | 148 | 71 | 19000 | — | Con binding válido | No | En uso |
| 152b9377511603bc0044 | Matrículas RUNT | card | No | 360 | 165 | 172 | 55 | 28000 | — | Con binding válido | No | En uso |
| 1e9e85cf7da9ba043425 | Traspasos por Día de la Semana | clusteredColumnChart | Sí | 8 | 252 | 663 | 229 | 2000 | — | Con binding válido | No | Uso desconocido |
| 21a5817b31ddd96ceec2 | Inventario por Centro | pivotTable | Sí | 450 | 458 | 822 | 224 | 5000 | — | Con binding válido | No | Uso desconocido |
| 241d1d3300139153c0ad | Tendencia Tecnología y Combustible | lineClusteredColumnComboChart | No | 804 | 530 | 468 | 180 | 30000 | — | Con binding válido | No | En uso |
| 3cb9cebd7034286e9985 | Precio | shape | No | 690 | 536 | 100 | 24 | 42000 | — | Botón/acción | No | En uso |
| 43f074d8496e010ad9c6 | Inventario | shape | No | 1314 | 455 | 100 | 24 | 4000 | — | Botón/acción | No | En uso |
| 52fd7f0146d2aeb29915 | Mes Inventario por debajo de 1              Mes Inventario E [texto recortado] | textbox | Sí | 451 | 687 | 757 | 33 | 10000 | — | Decorativo | No | Uso desconocido |
| 53b8efb0ec6bcb976b06 | Días | shape | No | 544 | 293 | 100 | 24 | 40000 | — | Botón/acción | No | En uso |
| 549b99a006c8d600990e | Entregas por Día de la Semana | clusteredColumnChart | Sí | 8 | 287 | 640 | 236 | 1000 | — | Con binding válido | No | En uso |
| 560f835f2483c7899586 | Traspasos Finandina | card | No | 547 | 165 | 197 | 55 | 17000 | — | Con binding válido | No | En uso |
| 5838991d23d5049dd5ae | Tendencia de Entregas vs Traspasos y Matrículas | lineClusteredColumnComboChart | No | 8 | 289 | 641 | 235 | 37000 | — | Con binding válido | No | En uso |
| 583de363d770d8933026 | Mercado Nacional | card | No | 359 | 224 | 385 | 55 | 34000 | — | Con binding válido | No | En uso |
| 694ee495cee0300a1d79 | General | shape | Sí | 1171 | 209 | 100 | 24 | 12000 | — | Botón/acción | No | Uso desconocido |
| 6c331eeb20ce7db15b92 | Participación Mercado Nacional | card | No | 763 | 224 | 437 | 55 | 29000 | — | Con binding válido | No | En uso |
| 74ef8931a8c661b10741 | Entregas Traspasos y Matrículas por Centro y Marca | pivotTable | No | 857 | 289 | 415 | 235 | 26000 | — | Con binding válido | No | En uso |
| 803375eac6d9cbc36548 | Forma sin título | shape | Sí | 1138 | 692 | 21 | 21 | 8000 | — | Decorativo | No | Uso desconocido |
| 8f582ff710e6d7013894 | Forma sin título | shape | Sí | 738 | 694 | 19 | 19 | 6000 | — | Decorativo | No | Uso desconocido |
| 91dda6bbe903370bb935 | Segmentación: Departamento (LinkTable[Departamento Final]) | slicer | No | 376 | 80 | 151 | 71 | 23000 | — | Con binding válido | No | En uso |
| 956ca954e20120da09d0 | Total Entregas | card | No | 93 | 224 | 247 | 55 | 33000 | — | Con binding válido | No | En uso |
| 9941bfc3470c625a70a0 | Participación Usados | card | No | 985 | 164 | 215 | 55 | 36000 | — | Con binding válido | No | En uso |
| 9d81f1453b09e08c0366 | Marca | shape | Sí | 690 | 535 | 100 | 24 | 43000 | — | Botón/acción | No | En uso |
| a684e420892540aeb3eb | Segmentación: LinkTable[Tecnología] | slicer | No | 532 | 80 | 136 | 70 | 22000 | — | Con binding válido | No | En uso |
| ae08ae899e48114d00ed | Segmentación: Línea (LinkTable[Gama]) | slicer | No | 267 | 80 | 105 | 71 | 20000 | — | Con binding válido | No | En uso |
| ae77a43bca80cc69d09a | Entregas por Precio de venta Vehículos | lineChart | Sí | 8 | 530 | 787 | 180 | 0 | — | Con binding válido | No | En uso |
| af1cb26a0883a69d077e | Pedido mínimo: (Total de entregas * 1- Inventario total) " | textbox | Sí | 655 | 459 | 341 | 38 | 9000 | — | Decorativo | No | Uso desconocido |
| afd7d198c22496003b02 | Participación Nuevos | card | No | 764 | 165 | 206 | 55 | 35000 | — | Con binding válido | No | En uso |
| b049fdf8508d1d0017b8 | Forma sin título | shape | No | 0 | 0 | 1299 | 157 | 3000 | — | Decorativo | No | En uso |
| b7a6f1056080759d4969 | Forma sin título | shape | Sí | 943 | 692 | 20 | 21 | 7000 | — | Decorativo | No | Uso desconocido |
| c1b0877ab65e7e67a74e | Segmentación: LinkTable[Combustible] | slicer | No | 673 | 80 | 151 | 71 | 24000 | — | Con binding válido | No | En uso |
| cb128d2d3709aa26b4db | Usados | card | No | 225 | 165 | 116 | 55 | 27000 | — | Con binding válido | No | En uso |
| d067df201c574797ab24 | Detalle por Centro Marca Línea y Tercero | pivotTable | Sí | 8 | 242 | 1263 | 470 | 13000 | — | Con binding válido | No | Uso desconocido |
| de2cd2c02dd905ee9ab7 | Tendencia Marcas | lineClusteredColumnComboChart | No | 8 | 531 | 787 | 181 | 39000 | — | Con binding válido | No | En uso |
| e6b49b4d682045e004d2 | Imagen: Logo-Nebula_(1)5102427375064219.png | image | No | 1164 | 16 | 88 | 45 | 18000 | — | Decorativo | No | En uso |
| eac651da13ae507b8926 | Tendencia | shape | Sí | 544 | 293 | 100 | 24 | 41000 | — | Botón/acción | No | En uso |
| edb31d10a466876d0e03 | Nuevos | card | No | 93 | 165 | 116 | 55 | 32000 | — | Con binding válido | No | En uso |
| f3c35864cdd0d3d84a08 | Segmentación: Rango (entregas_totales[Rango Valor #]) | slicer | No | 987 | 80 | 213 | 70 | 38000 | — | Con binding válido | No | En uso |
| faa1b561ba04c785cdcb | Análisis de Mercado - Finandina | textbox | No | 10 | 9 | 499 | 58 | 14000 | — | Decorativo | No | En uso |
| fc8b02598702219318e0 | Forma sin título | shape | No | 500 | 16 | 16 | 42 | 15000 | — | Decorativo | No | En uso |
| fd54952bc00d075de45e | Gamas | shape | Sí | 1156 | 470 | 100 | 24 | 11000 | — | Botón/acción | No | Uso desconocido |

Bindings de Comparativa  (73):

| visual_id | Visual | Rol | Campo | Agregación | Referencia |
|---|---|---|---|---|---|
| 0644c980d2e91c737989 | Participación Mercado Nacional | Category | LinkTable[País] | — | Válida |
| 0644c980d2e91c737989 | Participación Mercado Nacional | Size | _Medidas[%_ Mercado Nacional] | — | Válida |
| 0f7f36803710b4151c10 | Segmentación: LinkTable[Tipo] | Values | LinkTable[Tipo] | — | Válida |
| 102134738a5d4eb1bb27 | Última Actualización: | Values | FECHA ACTUALIZACIÓN[Fecha] | Min | Válida |
| 1201f429a9137b5820ea | Segmentación: LinkTable[Marca] | Values | LinkTable[Marca] | — | Válida |
| 1224463e9e8b8ec49540 | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[Año] | — | Válida |
| 1224463e9e8b8ec49540 | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[Mes nombre] | — | Válida |
| 1224463e9e8b8ec49540 | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[# Día - Día Semana] | — | Válida |
| 152b9377511603bc0044 | Matrículas RUNT | Values | _Medidas[#_Matrículas] | — | Válida |
| 1e9e85cf7da9ba043425 | Traspasos por Día de la Semana | Category | Calendario[Día Semana] | — | Válida |
| 1e9e85cf7da9ba043425 | Traspasos por Día de la Semana | Y | _Medidas[#_Traspasos] | — | Válida |
| 21a5817b31ddd96ceec2 | Inventario por Centro | Rows | LinkTable[Centro] | — | Válida |
| 21a5817b31ddd96ceec2 | Inventario por Centro | Rows | LinkTable[Marca] | — | Válida |
| 21a5817b31ddd96ceec2 | Inventario por Centro | Rows | LinkTable[Gama] | — | Válida |
| 21a5817b31ddd96ceec2 | Inventario por Centro | Values | _Medidas[#_Entregas] | — | Válida |
| 21a5817b31ddd96ceec2 | Inventario por Centro | Values | _Medidas[#_FacturadosNoEntregados] | — | Válida |
| 21a5817b31ddd96ceec2 | Inventario por Centro | Values | _Medidas[#_Entregas + #_FacturadosNoEntregados] | — | Válida |
| 21a5817b31ddd96ceec2 | Inventario por Centro | Values | _Medidas[#_InventarioMes] | — | Válida |
| 21a5817b31ddd96ceec2 | Inventario por Centro | Values | _Medidas[#_InventarioDisponible] | — | Válida |
| 21a5817b31ddd96ceec2 | Inventario por Centro | Values | _Medidas[#_InventarioReserva] | — | Válida |
| 21a5817b31ddd96ceec2 | Inventario por Centro | Values | _Medidas[#_InventarioCustodioCompras] | — | Válida |
| 21a5817b31ddd96ceec2 | Inventario por Centro | Values | _Medidas[#_InventarioPacto] | — | Válida |
| 21a5817b31ddd96ceec2 | Inventario por Centro | Values | _Medidas[#_InventarioTotal] | — | Válida |
| 21a5817b31ddd96ceec2 | Inventario por Centro | Values | _Medidas[#_SugeridoVentas] | — | Válida |
| 21a5817b31ddd96ceec2 | Inventario por Centro | Values | _Medidas[#_InventarioDías] | — | Válida |
| 21a5817b31ddd96ceec2 | Inventario por Centro | Formato/propiedad | _Medidas[#_InventarioMes Color] | — | Válida |
| 21a5817b31ddd96ceec2 | Inventario por Centro | Formato/propiedad | _Medidas[#_SugeridoVentas Medida Color] | — | Válida |
| 241d1d3300139153c0ad | Tendencia Tecnología y Combustible | Category | LinkTable[Tecnología] | — | Válida |
| 241d1d3300139153c0ad | Tendencia Tecnología y Combustible | Category | LinkTable[Combustible Final] | — | Válida |
| 241d1d3300139153c0ad | Tendencia Tecnología y Combustible | Y | _Medidas[#_Entregas] | — | Válida |
| 241d1d3300139153c0ad | Tendencia Tecnología y Combustible | Y2 | _Medidas[#_ Mercado Nacional] | — | Válida |
| 549b99a006c8d600990e | Entregas por Día de la Semana | Category | Calendario[Día Semana] | — | Válida |
| 549b99a006c8d600990e | Entregas por Día de la Semana | Y | _Medidas[#_Entregas] | — | Válida |
| 560f835f2483c7899586 | Traspasos Finandina | Values | _Medidas[#_Traspasos] | — | Válida |
| 5838991d23d5049dd5ae | Tendencia de Entregas vs Traspasos y Matrículas | Category | Calendario[Año] | — | Válida |
| 5838991d23d5049dd5ae | Tendencia de Entregas vs Traspasos y Matrículas | Category | Calendario[Mes nombre] | — | Válida |
| 5838991d23d5049dd5ae | Tendencia de Entregas vs Traspasos y Matrículas | Series | LinkTable[Tipo] | — | Válida |
| 5838991d23d5049dd5ae | Tendencia de Entregas vs Traspasos y Matrículas | Y | _Medidas[#_Entregas] | — | Válida |
| 5838991d23d5049dd5ae | Tendencia de Entregas vs Traspasos y Matrículas | Y2 | _Medidas[#_Matrículas] | — | Válida |
| 5838991d23d5049dd5ae | Tendencia de Entregas vs Traspasos y Matrículas | Y2 | _Medidas[#_Traspasos] | — | Válida |
| 583de363d770d8933026 | Mercado Nacional | Values | _Medidas[#_ Mercado Nacional] | — | Válida |
| 6c331eeb20ce7db15b92 | Participación Mercado Nacional | Values | _Medidas[%_ Mercado Nacional] | — | Válida |
| 74ef8931a8c661b10741 | Entregas Traspasos y Matrículas por Centro y Marca | Rows | LinkTable[Departamento Final] | — | Válida |
| 74ef8931a8c661b10741 | Entregas Traspasos y Matrículas por Centro y Marca | Values | _Medidas[#_Entregas] | — | Válida |
| 74ef8931a8c661b10741 | Entregas Traspasos y Matrículas por Centro y Marca | Values | _Medidas[#_ Mercado Nacional] | — | Válida |
| 74ef8931a8c661b10741 | Entregas Traspasos y Matrículas por Centro y Marca | Values | _Medidas[%_ Mercado Nacional] | — | Válida |
| 91dda6bbe903370bb935 | Segmentación: Departamento (LinkTable[Departamento Final]) | Values | LinkTable[Departamento Final] | — | Válida |
| 956ca954e20120da09d0 | Total Entregas | Values | _Medidas[#_Entregas] | — | Válida |
| 9941bfc3470c625a70a0 | Participación Usados | Values | _Medidas[%_ Mercado Nacional] | — | Válida |
| a684e420892540aeb3eb | Segmentación: LinkTable[Tecnología] | Values | LinkTable[Tecnología] | — | Válida |
| ae08ae899e48114d00ed | Segmentación: Línea (LinkTable[Gama]) | Values | LinkTable[Gama] | — | Válida |
| ae77a43bca80cc69d09a | Entregas por Precio de venta Vehículos | Category | Calendario[Año] | — | Válida |
| ae77a43bca80cc69d09a | Entregas por Precio de venta Vehículos | Category | Calendario[Mes nombre] | — | Válida |
| ae77a43bca80cc69d09a | Entregas por Precio de venta Vehículos | Series | entregas_totales[Rango Valor #] | — | Válida |
| ae77a43bca80cc69d09a | Entregas por Precio de venta Vehículos | Y | _Medidas[#_Entregas] | — | Válida |
| afd7d198c22496003b02 | Participación Nuevos | Values | _Medidas[%_ Mercado Nacional] | — | Válida |
| c1b0877ab65e7e67a74e | Segmentación: LinkTable[Combustible] | Values | LinkTable[Combustible] | — | Válida |
| cb128d2d3709aa26b4db | Usados | Values | _Medidas[#_Entregas] | — | Válida |
| d067df201c574797ab24 | Detalle por Centro Marca Línea y Tercero | Rows | LinkTable[Centro] | — | Válida |
| d067df201c574797ab24 | Detalle por Centro Marca Línea y Tercero | Rows | LinkTable[Marca] | — | Válida |
| d067df201c574797ab24 | Detalle por Centro Marca Línea y Tercero | Rows | LinkTable[Gama] | — | Válida |
| d067df201c574797ab24 | Detalle por Centro Marca Línea y Tercero | Rows | Tercero[Tercero] | — | Válida |
| d067df201c574797ab24 | Detalle por Centro Marca Línea y Tercero | Values | _Medidas[#_Entregas] | — | Válida |
| d067df201c574797ab24 | Detalle por Centro Marca Línea y Tercero | Values | _Medidas[#_Clientes] | — | Válida |
| d067df201c574797ab24 | Detalle por Centro Marca Línea y Tercero | Values | Tercero[Visitas] | Sum | Válida |
| d067df201c574797ab24 | Detalle por Centro Marca Línea y Tercero | Values | _Medidas[#_RecurrenciaDías] | — | Válida |
| d067df201c574797ab24 | Detalle por Centro Marca Línea y Tercero | Values | _Medidas[#_MesVisitaHoy] | — | Válida |
| de2cd2c02dd905ee9ab7 | Tendencia Marcas | Category | LinkTable[Marca Final] | — | Válida |
| de2cd2c02dd905ee9ab7 | Tendencia Marcas | Category | LinkTable[Gama Final] | — | Válida |
| de2cd2c02dd905ee9ab7 | Tendencia Marcas | Y | _Medidas[#_Entregas] | — | Válida |
| de2cd2c02dd905ee9ab7 | Tendencia Marcas | Y2 | _Medidas[#_ Mercado Nacional] | — | Válida |
| edb31d10a466876d0e03 | Nuevos | Values | _Medidas[#_Entregas] | — | Válida |
| f3c35864cdd0d3d84a08 | Segmentación: Rango (entregas_totales[Rango Valor #]) | Values | entregas_totales[Rango Valor #] | — | Válida |

## 9.9 General - Finandina (`bfa9c0bd4af4d1694b26`) — 19 visuales

| visual_id | Nombre | Tipo | Oculto | x | y | Ancho | Alto | z | Grupo | Clase | Formato huérfano | Estado de uso |
|---|---|---|---|---:|---:|---:|---:|---:|---|---|---|---|
| 0e269e0fc9a0c6d59d58 | Variación Año | card | No | 787 | 164 | 210 | 80 | 18000 | — | Con binding válido | No | En uso |
| 1b674926a6b20176f44e | Segmentación: LinkTable[Combustible] | slicer | No | 847 | 80 | 151 | 71 | 11000 | — | Con binding válido | No | En uso |
| 2cbe7529395b46478835 | Segmentación: Departamento (LinkTable[Departamento Final]) | slicer | No | 376 | 80 | 151 | 71 | 10000 | — | Con binding válido | No | En uso |
| 2d05b439247efeeaffed | Segmentación: LinkTable[Tecnología] | slicer | No | 706 | 80 | 136 | 70 | 9000 | — | Con binding válido | No | En uso |
| 3bfa2bf3fcced143b413 | Imagen: Logo-Nebula_(1)5102427375064219.png | image | No | 1164 | 16 | 88 | 45 | 4000 | — | Decorativo | No | En uso |
| 682fa502f114877f4474 | Variación Periodo | card | No | 156 | 164 | 231 | 80 | 15000 | — | Con binding válido | No | En uso |
| 6d21414b82feef926b2e | Variación Año | card | No | 407 | 164 | 136 | 80 | 16000 | — | Con binding válido | No | En uso |
| 6d8c410a762a74a3ab8c | Forma sin título | shape | No | 0 | 0 | 1299 | 157 | 0 | — | Decorativo | No | En uso |
| 72ab2bdd5447f768feb8 | Segmentación: Línea (LinkTable[Gama]) | slicer | No | 267 | 80 | 105 | 71 | 7000 | — | Con binding válido | No | En uso |
| 894c23b771c478dd7d54 | Traspasos | card | No | 31 | 164 | 105 | 80 | 14000 | — | Con binding válido | No | En uso |
| 8b29a3466158c85516d8 | Segmentación: LinkTable[Marca] | slicer | No | 161 | 80 | 99 | 71 | 8000 | — | Con binding válido | No | En uso |
| 8d2cff97d0478b315ba1 | Entregas Traspasos y Matrículas por Centro y Marca | pivotTable | No | 8 | 252 | 1264 | 237 | 13000 | — | Con binding válido | No | En uso |
| 94e564a58a51f976250a | Segmentación: Fecha (Calendario[Año]) | slicer | No | 8 | 80 | 148 | 71 | 5000 | — | Con binding válido | No | En uso |
| b1db20943b48f94f6ba1 | Forma sin título | shape | No | 500 | 16 | 16 | 42 | 2000 | — | Decorativo | No | En uso |
| b5eb3b25e037fbd26509 | Segmentación: LinkTable[Segmento] | slicer | No | 532 | 80 | 169 | 71 | 6000 | — | Con binding válido | No | En uso |
| e0a0099f6a2383b92f66 | Última Actualización: | card | No | 517 | 16 | 214 | 52 | 3000 | — | Con binding válido | No | En uso |
| e56504a5c691bba823dd | Tendencia de Traspasos | lineClusteredColumnComboChart | No | 8 | 498 | 1264 | 215 | 12000 | — | Con binding válido | No | En uso |
| f8004eab1e29be560cfd | Análisis de Mercado - Finandina | textbox | No | 10 | 9 | 499 | 58 | 1000 | — | Decorativo | No | En uso |
| f923058cc2de5189398a | Variación Año | card | No | 564 | 165 | 210 | 81 | 17000 | — | Con binding válido | No | En uso |

Bindings de General - Finandina (25):

| visual_id | Visual | Rol | Campo | Agregación | Referencia |
|---|---|---|---|---|---|
| 0e269e0fc9a0c6d59d58 | Variación Año | Values | _Medidas[#_TraspasosMesActualVSMesAñoAnterior] | — | Válida |
| 0e269e0fc9a0c6d59d58 | Variación Año | Formato/propiedad | _Medidas[#_TraspasosTituloMesActVSAñoAnt] | — | Válida |
| 1b674926a6b20176f44e | Segmentación: LinkTable[Combustible] | Values | LinkTable[Combustible] | — | Válida |
| 2cbe7529395b46478835 | Segmentación: Departamento (LinkTable[Departamento Final]) | Values | LinkTable[Departamento Final] | — | Válida |
| 2d05b439247efeeaffed | Segmentación: LinkTable[Tecnología] | Values | LinkTable[Tecnología] | — | Válida |
| 682fa502f114877f4474 | Variación Periodo | Values | _Medidas[#_TraspasosPeriodoActVSPeriodoAnt] | — | Válida |
| 682fa502f114877f4474 | Variación Periodo | Formato/propiedad | _Medidas[#_TraspasosTituloMesAnteriorVSMesActual] | — | Válida |
| 6d21414b82feef926b2e | Variación Año | Values | _Medidas[#_TraspasosAñoVS] | — | Válida |
| 6d21414b82feef926b2e | Variación Año | Formato/propiedad | _Medidas[#_TraspasosTituloAñoAnteriorVSAñoActual] | — | Válida |
| 72ab2bdd5447f768feb8 | Segmentación: Línea (LinkTable[Gama]) | Values | LinkTable[Gama] | — | Válida |
| 894c23b771c478dd7d54 | Traspasos | Values | _Medidas[#_Traspasos] | — | Válida |
| 8b29a3466158c85516d8 | Segmentación: LinkTable[Marca] | Values | LinkTable[Marca] | — | Válida |
| 8d2cff97d0478b315ba1 | Entregas Traspasos y Matrículas por Centro y Marca | Columns | Calendario[Mes nombre] | — | Válida |
| 8d2cff97d0478b315ba1 | Entregas Traspasos y Matrículas por Centro y Marca | Rows | Calendario[Año] | — | Válida |
| 8d2cff97d0478b315ba1 | Entregas Traspasos y Matrículas por Centro y Marca | Values | _Medidas[#_Traspasos] | — | Válida |
| 94e564a58a51f976250a | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[Año] | — | Válida |
| 94e564a58a51f976250a | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[Mes nombre] | — | Válida |
| 94e564a58a51f976250a | Segmentación: Fecha (Calendario[Año]) | Values | Calendario[# Día - Día Semana] | — | Válida |
| b5eb3b25e037fbd26509 | Segmentación: LinkTable[Segmento] | Values | LinkTable[Segmento] | — | Válida |
| e0a0099f6a2383b92f66 | Última Actualización: | Values | FECHA ACTUALIZACIÓN[Fecha] | Min | Válida |
| e56504a5c691bba823dd | Tendencia de Traspasos | Category | Calendario[Mes nombre] | — | Válida |
| e56504a5c691bba823dd | Tendencia de Traspasos | Series | Calendario[Año] | — | Válida |
| e56504a5c691bba823dd | Tendencia de Traspasos | Y2 | _Medidas[#_Traspasos] | — | Válida |
| f923058cc2de5189398a | Variación Año | Values | _Medidas[#_TraspasosMesActualVSMesAñoAnterior] | — | Válida |
| f923058cc2de5189398a | Variación Año | Formato/propiedad | _Medidas[#_TraspasosTituloMesActVSAñoAnt] | — | Válida |

## 9.10 Conciliación por página

| page_id | Página | visual.json en PBIP | Fichas | Con binding válido | Decorativos | Botones/acciones | Con referencia rota | Suma | Con formato huérfano (informativo) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0ccb8fde81311cc47ce7 | Análisis de Mercado - Finandina A | 27 | 27 | 22 | 5 | 0 | 0 | 27 | 0 |
| 7969fdead720b5ad9044 | Análisis de Mercado - Finandina | 28 | 28 | 22 | 4 | 2 | 0 | 28 | 0 |
| 7d10678b1286f2e06dcc | Entregas/Inventario B | 29 | 29 | 20 | 9 | 0 | 0 | 29 | 0 |
| dce4b60237b79978e8a5 | Entregas/Inventario | 32 | 32 | 20 | 9 | 3 | 0 | 32 | 0 |
| 0fb25469bde0887f2205 | Clientes C | 26 | 26 | 22 | 4 | 0 | 0 | 26 | 0 |
| 3095349bcb0e2043a100 | Clientes | 37 | 37 | 24 | 9 | 4 | 0 | 37 | 0 |
| 4e9f4a91a6156f3ae9cb | Comparativa D | 29 | 29 | 25 | 4 | 0 | 0 | 29 | 0 |
| 142283710a501749aa2c | Comparativa | 44 | 44 | 28 | 9 | 7 | 0 | 44 | 0 |
| bfa9c0bd4af4d1694b26 | General - Finandina | 19 | 19 | 15 | 4 | 0 | 0 | 19 | 0 |
| Total | — | 271 | 271 | 198 | 57 | 16 | 0 | 271 | 0 |

La columna «Suma» debe ser igual a «visual.json en PBIP». «Con formato huérfano» no suma: esos visuales ya están contados en su clase.

# 10. KPIs

Se listan los visuales de tipo tarjeta o indicador con lo que calculan realmente. En «Calcula», `Count` es el recuento de valores distintos (opción «Recuento (distintivo)» de Power BI) y `CountNonNull`, el recuento de valores no vacíos (opción «Recuento»: cuenta filas, con repetidos). Las tarjetas cuyo título promete un promedio, valores distintos o una vigencia que el cálculo no hace tienen su fila al inicio de la sección 16 (R65).

| Página | visual_id | Título | Calcula | Oculto | Interpretación funcional |
|---|---|---|---|---|---|
| Análisis de Mercado - Finandina A | 05a17232d0a200b1337a | Traspasos | [#_Traspasos] | No | Cuenta las filas de la tabla `VO` (traspasos de los archivos de Finandina, hojas BD2 y BD3). El cálculo está encontrado; qué es un traspaso para el negocio es Inferido. |
| Análisis de Mercado - Finandina A | 463f57c6d417beee4353 | Departamento Líder | [#_TopDepartamentoParticipación] | No | Participación (%) del departamento con más traspasos dentro de los traspasos del filtro actual; el nombre del departamento lo calcula `[#_TopDepartamento]`, que ignora «N/A» y vacíos. |
| Análisis de Mercado - Finandina A | 4cb77852ef595fda2b68 | Última Actualización: | Min(FECHA ACTUALIZACIÓN[Fecha]) | No | Fecha y hora de la última actualización del modelo: la consulta `FECHA ACTUALIZACIÓN` toma el momento en que se actualiza (F06, 3.1). |
| Análisis de Mercado - Finandina A | 60d770ac960d867e3d51 | Segmento Líder | [#_TopSegmentoParticipación] | No | Participación (%) del segmento con más traspasos dentro de los traspasos del filtro actual; el nombre lo calcula `[#_TopSegmento]`, que ignora «N/A» y vacíos. |
| Análisis de Mercado - Finandina A | 86ccd82629ea16ba1c88 | Combustible Líder | [#_TopCombustibleParticipación] | No | Participación (%) del combustible con más traspasos dentro de los traspasos del filtro actual; el nombre lo calcula `[#_TopCombustible]`, que ignora «N/A» y vacíos. |
| Análisis de Mercado - Finandina A | 9a980073797450f114a7 | Variación Año | [#_TraspasosAñoVS] | No | Variación (%) entre `[#_TraspasosAñoActual]` y `[#_TraspasosAñoAnterior]`. La primera suma los traspasos de todos los años hasta el de la fecha más reciente; la segunda, solo el año anterior (H01). |
| Análisis de Mercado - Finandina A | ca932e74a9d76b8146be | Marca Líder | [#_TopMarcaParticipación] | No | Participación (%) de la marca con más traspasos dentro de los traspasos del filtro actual; el nombre lo calcula `[#_TopMarca]`, que ignora «N/A» y vacíos. |
| Análisis de Mercado - Finandina A | ffd6eeb2a215e1830695 | Variación Periodo | [#_TraspasosPeriodoActVSPeriodoAnt] | No | Variación (%) de los traspasos del mes de la fecha más reciente frente al mes anterior. |
| Clientes C | 3fce01caf1df118bb191 | Clientes | [#_Clientes] | No | Cuenta clientes distintos: valores distintos de `entregas_totales[Llave Tercero]` (NIT y nombre). No incluye clientes de los facturados no entregados (cálculo comentado en la medida). |
| Clientes C | 748584183cb632c6fa29 | Meses (prom) desde Última Entrega a Hoy | [#_MesVisitaHoy] | No | Promedio de los meses transcurridos desde la última entrega de cada cliente hasta hoy (`Tercero[Última Visita a Hoy]`, que usa la fecha actual). |
| Clientes C | 8a68655984e50dbc74b3 | Días (prom) entre Entregas | [#_RecurrenciaDías] | No | Promedio de `Tercero[Promedio Días]`: días entre la primera y la última entrega de cada cliente, divididos por sus visitas; queda vacío para clientes con una sola entrega. |
| Clientes C | db7b095a670fdc216724 | Última Actualización: | Min(FECHA ACTUALIZACIÓN[Fecha]) | No | Fecha y hora de la última actualización del modelo: la consulta `FECHA ACTUALIZACIÓN` toma el momento en que se actualiza (F06, 3.1). |
| Clientes C | e76808b235cc6c287076 | Entregas | [#_Entregas] | No | Suma de `entregas_totales[Cantidad]`. Si la tarjeta se llama «Usados» o «Nuevos», el tipo lo fija el filtro de la propia tarjeta (11.1); «Total Entregas» no lleva filtro de tipo. |
| Clientes C | e9e341c33b92e6532aab | Entregas (prom) por Cliente | [#_Recurrencia] | No | Entregas dividido entre clientes: promedio de entregas por cliente. |
| Comparativa | 102134738a5d4eb1bb27 | Última Actualización: | Min(FECHA ACTUALIZACIÓN[Fecha]) | No | Fecha y hora de la última actualización del modelo: la consulta `FECHA ACTUALIZACIÓN` toma el momento en que se actualiza (F06, 3.1). |
| Comparativa | 152b9377511603bc0044 | Matrículas RUNT | [#_Matrículas] | No | Suma de `runt_final[Cantidad]` (matrículas del RUNT). La llave de `runt_final` marca estas filas como «Nuevos» (RN108). |
| Comparativa | 560f835f2483c7899586 | Traspasos Finandina | [#_Traspasos] | No | Cuenta las filas de la tabla `VO` (traspasos de los archivos de Finandina, hojas BD2 y BD3). El cálculo está encontrado; qué es un traspaso para el negocio es Inferido. |
| Comparativa | 583de363d770d8933026 | Mercado Nacional | [#_ Mercado Nacional] | No | `[#_Traspasos]` más `[#_Matrículas]`: traspasos de Finandina más matrículas del RUNT. |
| Comparativa | 6c331eeb20ce7db15b92 | Participación Mercado Nacional | [%_ Mercado Nacional] | No | `[#_Entregas]` dividido entre `[#_Traspasos]` más `[#_Matrículas]`. El resultado depende del tipo que fije el filtro de cada tarjeta (H02). |
| Comparativa | 956ca954e20120da09d0 | Total Entregas | [#_Entregas] | No | Suma de `entregas_totales[Cantidad]`. Si la tarjeta se llama «Usados» o «Nuevos», el tipo lo fija el filtro de la propia tarjeta (11.1); «Total Entregas» no lleva filtro de tipo. |
| Comparativa | 9941bfc3470c625a70a0 | Participación Usados | [%_ Mercado Nacional] | No | `[#_Entregas]` dividido entre `[#_Traspasos]` más `[#_Matrículas]`. El resultado depende del tipo que fije el filtro de cada tarjeta (H02). |
| Comparativa | afd7d198c22496003b02 | Participación Nuevos | [%_ Mercado Nacional] | No | `[#_Entregas]` dividido entre `[#_Traspasos]` más `[#_Matrículas]`. El resultado depende del tipo que fije el filtro de cada tarjeta (H02). |
| Comparativa | cb128d2d3709aa26b4db | Usados | [#_Entregas] | No | Suma de `entregas_totales[Cantidad]`. Si la tarjeta se llama «Usados» o «Nuevos», el tipo lo fija el filtro de la propia tarjeta (11.1); «Total Entregas» no lleva filtro de tipo. |
| Comparativa | edb31d10a466876d0e03 | Nuevos | [#_Entregas] | No | Suma de `entregas_totales[Cantidad]`. Si la tarjeta se llama «Usados» o «Nuevos», el tipo lo fija el filtro de la propia tarjeta (11.1); «Total Entregas» no lleva filtro de tipo. |
| Clientes | 38d24eb802586581bd1e | Entregas (prom) por Cliente | [#_Recurrencia] | No | Entregas dividido entre clientes: promedio de entregas por cliente. |
| Clientes | 4d52bd3235a8633079ee | Entregas | [#_Entregas] | No | Suma de `entregas_totales[Cantidad]`. Si la tarjeta se llama «Usados» o «Nuevos», el tipo lo fija el filtro de la propia tarjeta (11.1); «Total Entregas» no lleva filtro de tipo. |
| Clientes | 5b95f1f686e1a0c1420a | Meses (prom) desde Última Entrega a Hoy | [#_MesVisitaHoy] | No | Promedio de los meses transcurridos desde la última entrega de cada cliente hasta hoy (`Tercero[Última Visita a Hoy]`, que usa la fecha actual). |
| Clientes | 7e984df61598b839e0b1 | Días (prom) entre Entregas | [#_RecurrenciaDías] | No | Promedio de `Tercero[Promedio Días]`: días entre la primera y la última entrega de cada cliente, divididos por sus visitas; queda vacío para clientes con una sola entrega. |
| Clientes | 9f797abb53906b421242 | Última Actualización: | Min(FECHA ACTUALIZACIÓN[Fecha]) | No | Fecha y hora de la última actualización del modelo: la consulta `FECHA ACTUALIZACIÓN` toma el momento en que se actualiza (F06, 3.1). |
| Clientes | ec26cae3d30608145ac8 | Clientes | [#_Clientes] | No | Cuenta clientes distintos: valores distintos de `entregas_totales[Llave Tercero]` (NIT y nombre). No incluye clientes de los facturados no entregados (cálculo comentado en la medida). |
| Comparativa D | 0d16339da7a6d6c47f39 | Usados | [#_Entregas] | No | Suma de `entregas_totales[Cantidad]`. Si la tarjeta se llama «Usados» o «Nuevos», el tipo lo fija el filtro de la propia tarjeta (11.1); «Total Entregas» no lleva filtro de tipo. |
| Comparativa D | 21f954c710a9d2fee3ec | Traspasos Finandina | [#_Traspasos] | No | Cuenta las filas de la tabla `VO` (traspasos de los archivos de Finandina, hojas BD2 y BD3). El cálculo está encontrado; qué es un traspaso para el negocio es Inferido. |
| Comparativa D | 36f07fec2e8a57e2d792 | Participación Mercado Nacional | [%_ Mercado Nacional] | No | `[#_Entregas]` dividido entre `[#_Traspasos]` más `[#_Matrículas]`. El resultado depende del tipo que fije el filtro de cada tarjeta (H02). |
| Comparativa D | 4837f824708567cc4a1c | Participación Usados | [%_ Mercado Nacional] | No | `[#_Entregas]` dividido entre `[#_Traspasos]` más `[#_Matrículas]`. El resultado depende del tipo que fije el filtro de cada tarjeta (H02). |
| Comparativa D | 4a242325339b6133d24c | Última Actualización: | Min(FECHA ACTUALIZACIÓN[Fecha]) | No | Fecha y hora de la última actualización del modelo: la consulta `FECHA ACTUALIZACIÓN` toma el momento en que se actualiza (F06, 3.1). |
| Comparativa D | c0c66cbf96aeb9934ef7 | Total Entregas | [#_Entregas] | No | Suma de `entregas_totales[Cantidad]`. Si la tarjeta se llama «Usados» o «Nuevos», el tipo lo fija el filtro de la propia tarjeta (11.1); «Total Entregas» no lleva filtro de tipo. |
| Comparativa D | c36567964a798dd900f5 | Nuevos | [#_Entregas] | No | Suma de `entregas_totales[Cantidad]`. Si la tarjeta se llama «Usados» o «Nuevos», el tipo lo fija el filtro de la propia tarjeta (11.1); «Total Entregas» no lleva filtro de tipo. |
| Comparativa D | d6d5ddf82cb799ae1656 | Participación Nuevos | [%_ Mercado Nacional] | No | `[#_Entregas]` dividido entre `[#_Traspasos]` más `[#_Matrículas]`. El resultado depende del tipo que fije el filtro de cada tarjeta (H02). |
| Comparativa D | eeb446978198217e9ff0 | Mercado Nacional | [#_ Mercado Nacional] | No | `[#_Traspasos]` más `[#_Matrículas]`: traspasos de Finandina más matrículas del RUNT. |
| Comparativa D | f6fb8eb73c00697a6496 | Matrículas RUNT | [#_Matrículas] | No | Suma de `runt_final[Cantidad]` (matrículas del RUNT). La llave de `runt_final` marca estas filas como «Nuevos» (RN108). |
| Análisis de Mercado - Finandina | 1b42ab470228027806ec | Variación Periodo | [#_TraspasosPeriodoActVSPeriodoAnt] | No | Variación (%) de los traspasos del mes de la fecha más reciente frente al mes anterior. |
| Análisis de Mercado - Finandina | 3c5e30985ea31ec29c0d | Traspasos | [#_Traspasos] | No | Cuenta las filas de la tabla `VO` (traspasos de los archivos de Finandina, hojas BD2 y BD3). El cálculo está encontrado; qué es un traspaso para el negocio es Inferido. |
| Análisis de Mercado - Finandina | 714b9243e1a58a15037c | Combustible Líder | [#_TopCombustibleParticipación] | No | Participación (%) del combustible con más traspasos dentro de los traspasos del filtro actual; el nombre lo calcula `[#_TopCombustible]`, que ignora «N/A» y vacíos. |
| Análisis de Mercado - Finandina | 8fd92463528becc328b1 | Departamento Líder | [#_TopDepartamentoParticipación] | No | Participación (%) del departamento con más traspasos dentro de los traspasos del filtro actual; el nombre del departamento lo calcula `[#_TopDepartamento]`, que ignora «N/A» y vacíos. |
| Análisis de Mercado - Finandina | a51859edec42086053e5 | Marca Líder | [#_TopMarcaParticipación] | No | Participación (%) de la marca con más traspasos dentro de los traspasos del filtro actual; el nombre lo calcula `[#_TopMarca]`, que ignora «N/A» y vacíos. |
| Análisis de Mercado - Finandina | cc9c228c3e8429505588 | Segmento Líder | [#_TopSegmentoParticipación] | No | Participación (%) del segmento con más traspasos dentro de los traspasos del filtro actual; el nombre lo calcula `[#_TopSegmento]`, que ignora «N/A» y vacíos. |
| Análisis de Mercado - Finandina | dbb610e2dcc2449909a7 | Variación Año | [#_TraspasosAñoVS] | No | Variación (%) entre `[#_TraspasosAñoActual]` y `[#_TraspasosAñoAnterior]`. La primera suma los traspasos de todos los años hasta el de la fecha más reciente; la segunda, solo el año anterior (H01). |
| Análisis de Mercado - Finandina | e965e27feb00c0188c89 | Última Actualización: | Min(FECHA ACTUALIZACIÓN[Fecha]) | No | Fecha y hora de la última actualización del modelo: la consulta `FECHA ACTUALIZACIÓN` toma el momento en que se actualiza (F06, 3.1). |
| Entregas/Inventario B | 2c21009eb2e10e860ed7 | Inventario Total | [#_InventarioTotal] | No | Suma de inventario disponible (Inventario VO, sin «Fuera de Standar» y sin pacto), reservado, custodia o compras distintas de reservado y pactos. La columna `pacto` se suma como número en `[#_InventarioPacto]`. |
| Entregas/Inventario B | 3d77e2df17c5c68b7d14 | Facturados No Entregados | [#_FacturadosNoEntregados] | No | Cuenta los VIN en consignación (valores distintos de `vin Consignación`) más la suma de `FacturadosNoEntregadosVN_VO[Cantidad]`, columna que solo traen las filas anexadas de «Consignados» (H-A28). Ver H-A02. |
| Entregas/Inventario B | 4401819402a2af950ac2 | Sugerido Ventas | [#_SugeridoVentas] | No | Entregas más facturados no entregados menos inventario total, con mínimo 0. Depende de `[#_FacturadosNoEntregados]` (H-A02, H-A28). |
| Entregas/Inventario B | 6d7b63417e1945151b62 | Inventario / Entregas Totales | [#_InventarioMes] | No | Inventario total dividido entre (entregas más facturados no entregados): meses de inventario, con 2 decimales. Su denominador incluye facturados no entregados (H-A02, H-A28). |
| Entregas/Inventario B | 7071fdb23cbed57b0202 | Días (prom) en Inventario | [#_InventarioDías] | No | Suma del promedio de `Inventario VO[Dias2]` y del promedio de `Inventarios_VN[Dias2]`, que son días entre factura y fecha de corte (H03, H04). |
| Entregas/Inventario B | c5cd8041fcb59ac3696c | Entregas | [#_Entregas] | No | Suma de `entregas_totales[Cantidad]`. Si la tarjeta se llama «Usados» o «Nuevos», el tipo lo fija el filtro de la propia tarjeta (11.1); «Total Entregas» no lleva filtro de tipo. |
| Entregas/Inventario B | f075175d7ddc68ca326d | Última Actualización: | Min(FECHA ACTUALIZACIÓN[Fecha]) | No | Fecha y hora de la última actualización del modelo: la consulta `FECHA ACTUALIZACIÓN` toma el momento en que se actualiza (F06, 3.1). |
| General - Finandina | 0e269e0fc9a0c6d59d58 | Variación Año | [#_TraspasosMesActualVSMesAñoAnterior] | No | Variación (%) de los traspasos del mes de la fecha más reciente frente al mismo mes del año anterior. Comparte el título «Variación Año» con otra tarjeta que calcula otra cosa (H01). |
| General - Finandina | 682fa502f114877f4474 | Variación Periodo | [#_TraspasosPeriodoActVSPeriodoAnt] | No | Variación (%) de los traspasos del mes de la fecha más reciente frente al mes anterior. |
| General - Finandina | 6d21414b82feef926b2e | Variación Año | [#_TraspasosAñoVS] | No | Variación (%) entre `[#_TraspasosAñoActual]` y `[#_TraspasosAñoAnterior]`. La primera suma los traspasos de todos los años hasta el de la fecha más reciente; la segunda, solo el año anterior (H01). |
| General - Finandina | 894c23b771c478dd7d54 | Traspasos | [#_Traspasos] | No | Cuenta las filas de la tabla `VO` (traspasos de los archivos de Finandina, hojas BD2 y BD3). El cálculo está encontrado; qué es un traspaso para el negocio es Inferido. |
| General - Finandina | e0a0099f6a2383b92f66 | Última Actualización: | Min(FECHA ACTUALIZACIÓN[Fecha]) | No | Fecha y hora de la última actualización del modelo: la consulta `FECHA ACTUALIZACIÓN` toma el momento en que se actualiza (F06, 3.1). |
| General - Finandina | f923058cc2de5189398a | Variación Año | [#_TraspasosMesActualVSMesAñoAnterior] | No | Variación (%) de los traspasos del mes de la fecha más reciente frente al mismo mes del año anterior. Comparte el título «Variación Año» con otra tarjeta que calcula otra cosa (H01). |
| Entregas/Inventario | 3626bac7dded423e5eb0 | Última Actualización: | Min(FECHA ACTUALIZACIÓN[Fecha]) | No | Fecha y hora de la última actualización del modelo: la consulta `FECHA ACTUALIZACIÓN` toma el momento en que se actualiza (F06, 3.1). |
| Entregas/Inventario | 402c900158d0c45172d8 | Entregas | [#_Entregas] | No | Suma de `entregas_totales[Cantidad]`. Si la tarjeta se llama «Usados» o «Nuevos», el tipo lo fija el filtro de la propia tarjeta (11.1); «Total Entregas» no lleva filtro de tipo. |
| Entregas/Inventario | 592e747308100dd8113c | Días (prom) en Inventario | [#_InventarioDías] | No | Suma del promedio de `Inventario VO[Dias2]` y del promedio de `Inventarios_VN[Dias2]`, que son días entre factura y fecha de corte (H03, H04). |
| Entregas/Inventario | 7910cbc0d26a038a5564 | Inventario Total | [#_InventarioTotal] | No | Suma de inventario disponible (Inventario VO, sin «Fuera de Standar» y sin pacto), reservado, custodia o compras distintas de reservado y pactos. La columna `pacto` se suma como número en `[#_InventarioPacto]`. |
| Entregas/Inventario | 82d0f4427e9b3b681154 | Facturados No Entregados | [#_FacturadosNoEntregados] | No | Cuenta los VIN en consignación (valores distintos de `vin Consignación`) más la suma de `FacturadosNoEntregadosVN_VO[Cantidad]`, columna que solo traen las filas anexadas de «Consignados» (H-A28). Ver H-A02. |
| Entregas/Inventario | 9c918b1267702569032e | Sugerido Ventas | [#_SugeridoVentas] | No | Entregas más facturados no entregados menos inventario total, con mínimo 0. Depende de `[#_FacturadosNoEntregados]` (H-A02, H-A28). |
| Entregas/Inventario | ea05e880a0a6eec623ee | Inventario / Entregas Totales | [#_InventarioMes] | No | Inventario total dividido entre (entregas más facturados no entregados): meses de inventario, con 2 decimales. Su denominador incluye facturados no entregados (H-A02, H-A28). |

# 11. Filtros, segmentaciones e interacciones

## 11.1 Filtros (90)

Evidencia: `filterConfig` de `report.json` (Informe), `page.json` (Página) y `visual.json` (Visual).

| filter_id | Ámbito | Página | Visual | Campo | Tipo | Condición | Oculto | Bloqueado | Invertido |
|---|---|---|---|---|---|---|---|---|---|
| 4c90bfe505948091e7c1 | Informe | — | — | Calendario[Año] | Advanced | Sin condición guardada | No | No | No |
| e195f6c2ddc5f4bdf064 | Informe | — | — | LinkTable[Región] | Categorical | Sin condición guardada | No | No | true |
| 27b4a276de5d81a7b29a | Página | 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | — | LinkTable[Tipo] | Categorical | IN (Usados) | No | No | No |
| 23a4102294344c8633fc | Visual | 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | 38200ed46968c9ce2b50 · Segmentación: LinkTable[Marca] | LinkTable[Marca] | Categorical | Sin condición guardada | No | No | true |
| d282b3445f1cbfeedbf6 | Visual | 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | 4c6b29931b0e92f77ce8 · Segmentación: LinkTable[Segmento] | LinkTable[Segmento] | Categorical | NOT IN (N/A) | No | No | true |
| 2743b965835f8d2b4782 | Visual | 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | 4f4f63238b41fbc65585 · Segmentación: Línea (LinkTable[Gama]) | LinkTable[Gama] | Categorical | NOT IN (N/A) | No | No | true |
| 7b5756beea83c71a01dc | Visual | 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | 873fcd954a78b6337d3d · Segmentación: LinkTable[Combustible] | LinkTable[Combustible] | Categorical | NOT IN (N/A) | No | No | true |
| 0ed5267376bb896245b8 | Visual | 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | c209f1c668541a331e47 · Segmentación: Departamento (LinkTable[Departamento Final]) | LinkTable[Tipo] | Categorical | IN (Usados) | No | No | No |
| b3bda0eb15fd06407a76 | Visual | 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | f038f8ee777d5cfb3e10 · Segmentación: Fecha (Calendario[Año]) | Calendario[Año] | Categorical | NOT IN (null) | No | No | true |
| 140a088fd7120de3871c | Visual | 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | f038f8ee777d5cfb3e10 · Segmentación: Fecha (Calendario[Año]) | Calendario[Año] | Advanced | >= 2025 | No | No | No |
| 37415640117c56a324aa | Página | 0fb25469bde0887f2205 · Clientes C | — | LinkTable[Tipo] | Categorical | IN (Usados) | No | No | No |
| b3bda0eb15fd06407a76 | Visual | 0fb25469bde0887f2205 · Clientes C | 39e8ab2b7706e3130274 · Segmentación: Fecha (Calendario[Año]) | Calendario[Año] | Categorical | NOT IN (null) | No | No | true |
| 140a088fd7120de3871c | Visual | 0fb25469bde0887f2205 · Clientes C | 39e8ab2b7706e3130274 · Segmentación: Fecha (Calendario[Año]) | Calendario[Año] | Advanced | >= 2025 | No | No | No |
| 2743b965835f8d2b4782 | Visual | 0fb25469bde0887f2205 · Clientes C | 3e9ac422aef864db6798 · Segmentación: Línea (LinkTable[Gama]) | LinkTable[Gama] | Categorical | NOT IN (N/A) | No | No | true |
| 99837d19a5783fd23c58 | Visual | 0fb25469bde0887f2205 · Clientes C | 61ad1ffaf3cff08bbae0 · Segmentación: Tercero[Recurrencia] | Tercero[Recurrencia] | Categorical | NOT IN (null) | No | No | true |
| 23a4102294344c8633fc | Visual | 0fb25469bde0887f2205 · Clientes C | 62872e88ad78ce9451e0 · Segmentación: LinkTable[Marca] | LinkTable[Marca] | Categorical | Sin condición guardada | No | No | true |
| 7b5756beea83c71a01dc | Visual | 0fb25469bde0887f2205 · Clientes C | 6d631fbe5f10b68bb65c · Segmentación: LinkTable[Combustible] | LinkTable[Combustible] | Categorical | NOT IN (N/A) | No | No | true |
| bad3c8befdc975b20f9a | Visual | 0fb25469bde0887f2205 · Clientes C | 6d68030204ba3d5200e4 · Entregas por Género | Tercero[Tipo Tercero] | Categorical | Sin condición guardada | No | No | No |
| bad3c8befdc975b20f9a | Visual | 0fb25469bde0887f2205 · Clientes C | 7fd93ec895d08067da73 · Entregas por Tipo de Compra | Tercero[Tipo Tercero] | Categorical | Sin condición guardada | No | No | No |
| a79eefbe208bdd2f8675 | Visual | 0fb25469bde0887f2205 · Clientes C | d63e6b7e93fee89323fd · Segmentación: Tipo/Genero (Tercero[Tipo Tercero]) | Tercero[Genero] | Categorical | NOT IN (null) | No | No | true |
| 0ed5267376bb896245b8 | Visual | 0fb25469bde0887f2205 · Clientes C | f0c8ba897a0f3c137551 · Segmentación: Departamento (LinkTable[Departamento Final]) | LinkTable[Tipo] | Categorical | IN (Usados) | No | No | No |
| 27b4a276de5d81a7b29a | Página | 142283710a501749aa2c · Comparativa | — | LinkTable[Tipo] | Categorical | Sin condición guardada | No | No | No |
| 23a4102294344c8633fc | Visual | 142283710a501749aa2c · Comparativa | 1201f429a9137b5820ea · Segmentación: LinkTable[Marca] | LinkTable[Marca] | Categorical | Sin condición guardada | No | No | true |
| b3bda0eb15fd06407a76 | Visual | 142283710a501749aa2c · Comparativa | 1224463e9e8b8ec49540 · Segmentación: Fecha (Calendario[Año]) | Calendario[Año] | Categorical | NOT IN (null) | No | No | true |
| 140a088fd7120de3871c | Visual | 142283710a501749aa2c · Comparativa | 1224463e9e8b8ec49540 · Segmentación: Fecha (Calendario[Año]) | Calendario[Año] | Advanced | >= 2025 | No | No | No |
| 0ed5267376bb896245b8 | Visual | 142283710a501749aa2c · Comparativa | 91dda6bbe903370bb935 · Segmentación: Departamento (LinkTable[Departamento Final]) | LinkTable[Tipo] | Categorical | IN (Usados) | No | No | No |
| 3e06d9a96ca9fd9e1756 | Visual | 142283710a501749aa2c · Comparativa | 9941bfc3470c625a70a0 · Participación Usados | LinkTable[Tipo] | Categorical | IN (Usados) | No | No | No |
| 2743b965835f8d2b4782 | Visual | 142283710a501749aa2c · Comparativa | ae08ae899e48114d00ed · Segmentación: Línea (LinkTable[Gama]) | LinkTable[Gama] | Categorical | NOT IN (N/A) | No | No | true |
| 310336d941dab76f23c8 | Visual | 142283710a501749aa2c · Comparativa | ae77a43bca80cc69d09a · Entregas por Precio de venta Vehículos | entregas_totales[Rango Valor #] | Categorical | NOT IN (N/A) | No | No | true |
| 29356f8a279cb2757caf | Visual | 142283710a501749aa2c · Comparativa | afd7d198c22496003b02 · Participación Nuevos | LinkTable[Tipo] | Categorical | IN (Nuevos) | No | No | No |
| 7b5756beea83c71a01dc | Visual | 142283710a501749aa2c · Comparativa | c1b0877ab65e7e67a74e · Segmentación: LinkTable[Combustible] | LinkTable[Combustible] | Categorical | NOT IN (N/A) | No | No | true |
| a5d27e3f2043776cac34 | Visual | 142283710a501749aa2c · Comparativa | cb128d2d3709aa26b4db · Usados | LinkTable[Tipo] | Categorical | IN (Usados) | No | No | No |
| dc7d286e2fe6fc96632e | Visual | 142283710a501749aa2c · Comparativa | edb31d10a466876d0e03 · Nuevos | LinkTable[Tipo] | Categorical | IN (Nuevos) | No | No | No |
| 27b4a276de5d81a7b29a | Página | 3095349bcb0e2043a100 · Clientes | — | LinkTable[Tipo] | Categorical | IN (Usados) | No | No | No |
| 99837d19a5783fd23c58 | Visual | 3095349bcb0e2043a100 · Clientes | 1becd2e0890dad89301e · Segmentación: Tercero[Recurrencia] | Tercero[Recurrencia] | Categorical | NOT IN (null) | No | No | true |
| bad3c8befdc975b20f9a | Visual | 3095349bcb0e2043a100 · Clientes | 2c392576e4c6283300b5 · Entregas por Género | Tercero[Tipo Tercero] | Categorical | Sin condición guardada | No | No | No |
| 23a4102294344c8633fc | Visual | 3095349bcb0e2043a100 · Clientes | 3a4066b27ab2907580a5 · Segmentación: LinkTable[Marca] | LinkTable[Marca] | Categorical | Sin condición guardada | No | No | true |
| 7b5756beea83c71a01dc | Visual | 3095349bcb0e2043a100 · Clientes | 3a5a1e695409a5ad8162 · Segmentación: LinkTable[Combustible] | LinkTable[Combustible] | Categorical | NOT IN (N/A) | No | No | true |
| a79eefbe208bdd2f8675 | Visual | 3095349bcb0e2043a100 · Clientes | 54f5398f1bd0910527ea · Segmentación: Tipo/Genero (Tercero[Tipo Tercero]) | Tercero[Genero] | Categorical | NOT IN (null) | No | No | true |
| 0ed5267376bb896245b8 | Visual | 3095349bcb0e2043a100 · Clientes | 706891135278b085b0b9 · Segmentación: Departamento (LinkTable[Departamento Final]) | LinkTable[Tipo] | Categorical | IN (Usados) | No | No | No |
| b3bda0eb15fd06407a76 | Visual | 3095349bcb0e2043a100 · Clientes | c262e6731a295a288890 · Segmentación: Fecha (Calendario[Año]) | Calendario[Año] | Categorical | NOT IN (null) | No | No | true |
| 140a088fd7120de3871c | Visual | 3095349bcb0e2043a100 · Clientes | c262e6731a295a288890 · Segmentación: Fecha (Calendario[Año]) | Calendario[Año] | Advanced | >= 2025 | No | No | No |
| bad3c8befdc975b20f9a | Visual | 3095349bcb0e2043a100 · Clientes | ceccde20951276a15a81 · Entregas por Tipo de Compra | Tercero[Tipo Tercero] | Categorical | Sin condición guardada | No | No | No |
| 2743b965835f8d2b4782 | Visual | 3095349bcb0e2043a100 · Clientes | f86df0070ed95480cdd5 · Segmentación: Línea (LinkTable[Gama]) | LinkTable[Gama] | Categorical | NOT IN (N/A) | No | No | true |
| 27b4a276de5d81a7b29a | Página | 4e9f4a91a6156f3ae9cb · Comparativa D | — | LinkTable[Tipo] | Categorical | Sin condición guardada | No | No | No |
| 2743b965835f8d2b4782 | Visual | 4e9f4a91a6156f3ae9cb · Comparativa D | 09f2e23e825c2697154f · Segmentación: Línea (LinkTable[Gama]) | LinkTable[Gama] | Categorical | NOT IN (N/A) | No | No | true |
| a5d27e3f2043776cac34 | Visual | 4e9f4a91a6156f3ae9cb · Comparativa D | 0d16339da7a6d6c47f39 · Usados | LinkTable[Tipo] | Categorical | IN (Usados) | No | No | No |
| 0ed5267376bb896245b8 | Visual | 4e9f4a91a6156f3ae9cb · Comparativa D | 3e7ec8b23f1fd3d0c54e · Segmentación: Departamento (LinkTable[Departamento Final]) | LinkTable[Tipo] | Categorical | IN (Usados) | No | No | No |
| 3e06d9a96ca9fd9e1756 | Visual | 4e9f4a91a6156f3ae9cb · Comparativa D | 4837f824708567cc4a1c · Participación Usados | LinkTable[Tipo] | Categorical | IN (Usados) | No | No | No |
| 7b5756beea83c71a01dc | Visual | 4e9f4a91a6156f3ae9cb · Comparativa D | 55abaaa77e5290face96 · Segmentación: LinkTable[Combustible] | LinkTable[Combustible] | Categorical | NOT IN (N/A) | No | No | true |
| 23a4102294344c8633fc | Visual | 4e9f4a91a6156f3ae9cb · Comparativa D | bca0ee0ea5b15511653b · Segmentación: LinkTable[Marca] | LinkTable[Marca] | Categorical | Sin condición guardada | No | No | true |
| b3bda0eb15fd06407a76 | Visual | 4e9f4a91a6156f3ae9cb · Comparativa D | c0b505e2b4ffa356f12b · Segmentación: Fecha (Calendario[Año]) | Calendario[Año] | Categorical | NOT IN (null) | No | No | true |
| 140a088fd7120de3871c | Visual | 4e9f4a91a6156f3ae9cb · Comparativa D | c0b505e2b4ffa356f12b · Segmentación: Fecha (Calendario[Año]) | Calendario[Año] | Advanced | >= 2025 | No | No | No |
| dc7d286e2fe6fc96632e | Visual | 4e9f4a91a6156f3ae9cb · Comparativa D | c36567964a798dd900f5 · Nuevos | LinkTable[Tipo] | Categorical | IN (Nuevos) | No | No | No |
| 310336d941dab76f23c8 | Visual | 4e9f4a91a6156f3ae9cb · Comparativa D | cad46274a8c3b7d14fb5 · Entregas por Precio de venta Vehículos | entregas_totales[Rango Valor #] | Categorical | NOT IN (N/A) | No | No | true |
| 29356f8a279cb2757caf | Visual | 4e9f4a91a6156f3ae9cb · Comparativa D | d6d5ddf82cb799ae1656 · Participación Nuevos | LinkTable[Tipo] | Categorical | IN (Nuevos) | No | No | No |
| 27b4a276de5d81a7b29a | Página | 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | — | LinkTable[Tipo] | Categorical | IN (Usados) | No | No | No |
| 23a4102294344c8633fc | Visual | 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | 0220d6a089a8cb92560d · Segmentación: LinkTable[Marca] | LinkTable[Marca] | Categorical | Sin condición guardada | No | No | true |
| 0ed5267376bb896245b8 | Visual | 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | 58182ea5861697c42b7e · Segmentación: Departamento (LinkTable[Departamento Final]) | LinkTable[Tipo] | Categorical | IN (Usados) | No | No | No |
| d282b3445f1cbfeedbf6 | Visual | 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | ad189ae90e0047ed42d8 · Segmentación: LinkTable[Segmento] | LinkTable[Segmento] | Categorical | NOT IN (N/A) | No | No | true |
| 2743b965835f8d2b4782 | Visual | 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | b5428fe188a770087824 · Segmentación: Línea (LinkTable[Gama]) | LinkTable[Gama] | Categorical | NOT IN (N/A) | No | No | true |
| b3bda0eb15fd06407a76 | Visual | 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | e742d4a3a0e8a0183697 · Segmentación: Fecha (Calendario[Año]) | Calendario[Año] | Categorical | NOT IN (null) | No | No | true |
| 140a088fd7120de3871c | Visual | 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | e742d4a3a0e8a0183697 · Segmentación: Fecha (Calendario[Año]) | Calendario[Año] | Advanced | >= 2025 | No | No | No |
| 7b5756beea83c71a01dc | Visual | 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | ebd80e4d522550d8ba03 · Segmentación: LinkTable[Combustible] | LinkTable[Combustible] | Categorical | NOT IN (N/A) | No | No | true |
| 37415640117c56a324aa | Página | 7d10678b1286f2e06dcc · Entregas/Inventario B | — | LinkTable[Tipo] | Categorical | IN (Usados) | No | No | No |
| 7b5756beea83c71a01dc | Visual | 7d10678b1286f2e06dcc · Entregas/Inventario B | 427762fa2eb0cbedaff2 · Segmentación: LinkTable[Combustible] | LinkTable[Combustible] | Categorical | NOT IN (N/A) | No | No | true |
| 2743b965835f8d2b4782 | Visual | 7d10678b1286f2e06dcc · Entregas/Inventario B | 5371e15a1141aa0c4fdc · Segmentación: Línea (LinkTable[Gama]) | LinkTable[Gama] | Categorical | NOT IN (N/A) | No | No | true |
| 0ed5267376bb896245b8 | Visual | 7d10678b1286f2e06dcc · Entregas/Inventario B | 5b1501500f54776309e1 · Segmentación: Departamento (LinkTable[Departamento Final]) | LinkTable[Tipo] | Categorical | IN (Usados) | No | No | No |
| 23a4102294344c8633fc | Visual | 7d10678b1286f2e06dcc · Entregas/Inventario B | a2146c3f07c79e7d03bf · Segmentación: LinkTable[Marca] | LinkTable[Marca] | Categorical | Sin condición guardada | No | No | true |
| 0068f7292e6abd290aac | Visual | 7d10678b1286f2e06dcc · Entregas/Inventario B | b28bdd81d8fe002331dc · Top 5 Gamas por Centro | LinkTable[Centro] | Categorical | NOT IN (N/A) | No | No | true |
| b3bda0eb15fd06407a76 | Visual | 7d10678b1286f2e06dcc · Entregas/Inventario B | f4bda9ed08eeb012f292 · Segmentación: Fecha (Calendario[Año]) | Calendario[Año] | Categorical | NOT IN (null) | No | No | true |
| 140a088fd7120de3871c | Visual | 7d10678b1286f2e06dcc · Entregas/Inventario B | f4bda9ed08eeb012f292 · Segmentación: Fecha (Calendario[Año]) | Calendario[Año] | Advanced | >= 2025 | No | No | No |
| 46ff84f34508140e8092 | Visual | 7d10678b1286f2e06dcc · Entregas/Inventario B | fafa0e92d18d55c37c9d · Segmentación: LinkTable[Centro] | LinkTable[Centro] | Categorical | NOT IN (N/A) | No | No | true |
| 27b4a276de5d81a7b29a | Página | bfa9c0bd4af4d1694b26 · General - Finandina | — | LinkTable[Tipo] | Categorical | IN (Usados) | No | No | No |
| 7b5756beea83c71a01dc | Visual | bfa9c0bd4af4d1694b26 · General - Finandina | 1b674926a6b20176f44e · Segmentación: LinkTable[Combustible] | LinkTable[Combustible] | Categorical | NOT IN (N/A) | No | No | true |
| 0ed5267376bb896245b8 | Visual | bfa9c0bd4af4d1694b26 · General - Finandina | 2cbe7529395b46478835 · Segmentación: Departamento (LinkTable[Departamento Final]) | LinkTable[Tipo] | Categorical | IN (Usados) | No | No | No |
| 2743b965835f8d2b4782 | Visual | bfa9c0bd4af4d1694b26 · General - Finandina | 72ab2bdd5447f768feb8 · Segmentación: Línea (LinkTable[Gama]) | LinkTable[Gama] | Categorical | NOT IN (N/A) | No | No | true |
| 23a4102294344c8633fc | Visual | bfa9c0bd4af4d1694b26 · General - Finandina | 8b29a3466158c85516d8 · Segmentación: LinkTable[Marca] | LinkTable[Marca] | Categorical | Sin condición guardada | No | No | true |
| b3bda0eb15fd06407a76 | Visual | bfa9c0bd4af4d1694b26 · General - Finandina | 94e564a58a51f976250a · Segmentación: Fecha (Calendario[Año]) | Calendario[Año] | Categorical | NOT IN (null) | No | No | true |
| 140a088fd7120de3871c | Visual | bfa9c0bd4af4d1694b26 · General - Finandina | 94e564a58a51f976250a · Segmentación: Fecha (Calendario[Año]) | Calendario[Año] | Advanced | >= 2025 | No | No | No |
| d282b3445f1cbfeedbf6 | Visual | bfa9c0bd4af4d1694b26 · General - Finandina | b5eb3b25e037fbd26509 · Segmentación: LinkTable[Segmento] | LinkTable[Segmento] | Categorical | NOT IN (N/A) | No | No | true |
| 27b4a276de5d81a7b29a | Página | dce4b60237b79978e8a5 · Entregas/Inventario | — | LinkTable[Tipo] | Categorical | IN (Usados) | No | No | No |
| 7b5756beea83c71a01dc | Visual | dce4b60237b79978e8a5 · Entregas/Inventario | 208e133ac0de56270562 · Segmentación: LinkTable[Combustible] | LinkTable[Combustible] | Categorical | NOT IN (N/A) | No | No | true |
| 46ff84f34508140e8092 | Visual | dce4b60237b79978e8a5 · Entregas/Inventario | 36a18c0a54a3338750c1 · Segmentación: LinkTable[Centro] | LinkTable[Centro] | Categorical | NOT IN (N/A) | No | No | true |
| 0068f7292e6abd290aac | Visual | dce4b60237b79978e8a5 · Entregas/Inventario | 44a66b55b370abdab879 · Top 5 Gamas por Centro | LinkTable[Centro] | Categorical | NOT IN (N/A) | No | No | true |
| 2743b965835f8d2b4782 | Visual | dce4b60237b79978e8a5 · Entregas/Inventario | afffef8b59e49e9c0e6e · Segmentación: Línea (LinkTable[Gama]) | LinkTable[Gama] | Categorical | NOT IN (N/A) | No | No | true |
| 0ed5267376bb896245b8 | Visual | dce4b60237b79978e8a5 · Entregas/Inventario | b42e81a0aa20d09c09a8 · Segmentación: Departamento (LinkTable[Departamento Final]) | LinkTable[Tipo] | Categorical | IN (Usados) | No | No | No |
| 23a4102294344c8633fc | Visual | dce4b60237b79978e8a5 · Entregas/Inventario | d405429a1e8009556337 · Segmentación: LinkTable[Marca] | LinkTable[Marca] | Categorical | Sin condición guardada | No | No | true |
| b3bda0eb15fd06407a76 | Visual | dce4b60237b79978e8a5 · Entregas/Inventario | dbd012a5e917a42942d9 · Segmentación: Fecha (Calendario[Año]) | Calendario[Año] | Categorical | NOT IN (null) | No | No | true |
| 140a088fd7120de3871c | Visual | dce4b60237b79978e8a5 · Entregas/Inventario | dbd012a5e917a42942d9 · Segmentación: Fecha (Calendario[Año]) | Calendario[Año] | Advanced | >= 2025 | No | No | No |

## 11.2 Segmentaciones (69)

| visual_id | Segmentación | Página | Modo | Selección única | Grupo de sincronización |
|---|---|---|---|---|---|
| 38200ed46968c9ce2b50 | Segmentación: LinkTable[Marca] | 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | Dropdown | false | Año Fecha_hora |
| 4c6b29931b0e92f77ce8 | Segmentación: LinkTable[Segmento] | 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | Dropdown | false | status_citas |
| 4f4f63238b41fbc65585 | Segmentación: Línea (LinkTable[Gama]) | 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | Dropdown | false | marca |
| 873fcd954a78b6337d3d | Segmentación: LinkTable[Combustible] | 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | Dropdown | false | Combustible |
| bc27a5fa81e01c2487c8 | Segmentación: LinkTable[Tecnología] | 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | Dropdown | false | sub_tipificacion |
| c209f1c668541a331e47 | Segmentación: Departamento (LinkTable[Departamento Final]) | 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | Dropdown | false | usuarioasignado |
| f038f8ee777d5cfb3e10 | Segmentación: Fecha (Calendario[Año]) | 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | Dropdown | false | Mes nombre |
| 375858f287e6c11cb354 | Segmentación: LinkTable[Centro] | 0fb25469bde0887f2205 · Clientes C | Dropdown | false | Centro1 |
| 39e8ab2b7706e3130274 | Segmentación: Fecha (Calendario[Año]) | 0fb25469bde0887f2205 · Clientes C | Dropdown | false | Mes nombre |
| 3e9ac422aef864db6798 | Segmentación: Línea (LinkTable[Gama]) | 0fb25469bde0887f2205 · Clientes C | Dropdown | false | marca |
| 61ad1ffaf3cff08bbae0 | Segmentación: Tercero[Recurrencia] | 0fb25469bde0887f2205 · Clientes C | Dropdown | false | Recurrencia |
| 62872e88ad78ce9451e0 | Segmentación: LinkTable[Marca] | 0fb25469bde0887f2205 · Clientes C | Dropdown | false | Año Fecha_hora |
| 6d631fbe5f10b68bb65c | Segmentación: LinkTable[Combustible] | 0fb25469bde0887f2205 · Clientes C | Dropdown | false | Combustible |
| b74c3436047f10cafef0 | Segmentación: LinkTable[Tecnología] | 0fb25469bde0887f2205 · Clientes C | Dropdown | false | sub_tipificacion |
| d63e6b7e93fee89323fd | Segmentación: Tipo/Genero (Tercero[Tipo Tercero]) | 0fb25469bde0887f2205 · Clientes C | Dropdown | false | Tipo Tercero |
| f0c8ba897a0f3c137551 | Segmentación: Departamento (LinkTable[Departamento Final]) | 0fb25469bde0887f2205 · Clientes C | Dropdown | false | usuarioasignado |
| 0f7f36803710b4151c10 | Segmentación: LinkTable[Tipo] | 142283710a501749aa2c · Comparativa | Dropdown | false | Tipo |
| 1201f429a9137b5820ea | Segmentación: LinkTable[Marca] | 142283710a501749aa2c · Comparativa | Dropdown | false | Año Fecha_hora |
| 1224463e9e8b8ec49540 | Segmentación: Fecha (Calendario[Año]) | 142283710a501749aa2c · Comparativa | Dropdown | false | Mes nombre |
| 91dda6bbe903370bb935 | Segmentación: Departamento (LinkTable[Departamento Final]) | 142283710a501749aa2c · Comparativa | Dropdown | false | usuarioasignado |
| a684e420892540aeb3eb | Segmentación: LinkTable[Tecnología] | 142283710a501749aa2c · Comparativa | Dropdown | false | sub_tipificacion |
| ae08ae899e48114d00ed | Segmentación: Línea (LinkTable[Gama]) | 142283710a501749aa2c · Comparativa | Dropdown | false | marca |
| c1b0877ab65e7e67a74e | Segmentación: LinkTable[Combustible] | 142283710a501749aa2c · Comparativa | Dropdown | false | Combustible |
| f3c35864cdd0d3d84a08 | Segmentación: Rango (entregas_totales[Rango Valor #]) | 142283710a501749aa2c · Comparativa | Dropdown | false | Rango Valor # |
| 1becd2e0890dad89301e | Segmentación: Tercero[Recurrencia] | 3095349bcb0e2043a100 · Clientes | Dropdown | false | Recurrencia |
| 3a4066b27ab2907580a5 | Segmentación: LinkTable[Marca] | 3095349bcb0e2043a100 · Clientes | Dropdown | false | Año Fecha_hora |
| 3a5a1e695409a5ad8162 | Segmentación: LinkTable[Combustible] | 3095349bcb0e2043a100 · Clientes | Dropdown | false | Combustible |
| 54f5398f1bd0910527ea | Segmentación: Tipo/Genero (Tercero[Tipo Tercero]) | 3095349bcb0e2043a100 · Clientes | Dropdown | false | Tipo Tercero |
| 706891135278b085b0b9 | Segmentación: Departamento (LinkTable[Departamento Final]) | 3095349bcb0e2043a100 · Clientes | Dropdown | false | usuarioasignado |
| 755ada1a1a05b0a47030 | Segmentación: LinkTable[Centro] | 3095349bcb0e2043a100 · Clientes | Dropdown | false | Centro1 |
| a7c952e6466707be250e | Segmentación: LinkTable[Tecnología] | 3095349bcb0e2043a100 · Clientes | Dropdown | false | sub_tipificacion |
| c262e6731a295a288890 | Segmentación: Fecha (Calendario[Año]) | 3095349bcb0e2043a100 · Clientes | Dropdown | false | Mes nombre |
| f86df0070ed95480cdd5 | Segmentación: Línea (LinkTable[Gama]) | 3095349bcb0e2043a100 · Clientes | Dropdown | false | marca |
| 09f2e23e825c2697154f | Segmentación: Línea (LinkTable[Gama]) | 4e9f4a91a6156f3ae9cb · Comparativa D | Dropdown | false | marca |
| 2f4264bbfb61e18ab188 | Segmentación: LinkTable[Tecnología] | 4e9f4a91a6156f3ae9cb · Comparativa D | Dropdown | false | sub_tipificacion |
| 3c76b53aa4d7d0ae4431 | Segmentación: Rango (entregas_totales[Rango Valor #]) | 4e9f4a91a6156f3ae9cb · Comparativa D | Dropdown | false | Rango Valor # |
| 3e7ec8b23f1fd3d0c54e | Segmentación: Departamento (LinkTable[Departamento Final]) | 4e9f4a91a6156f3ae9cb · Comparativa D | Dropdown | false | usuarioasignado |
| 55abaaa77e5290face96 | Segmentación: LinkTable[Combustible] | 4e9f4a91a6156f3ae9cb · Comparativa D | Dropdown | false | Combustible |
| ac023611ed758fcf2dff | Segmentación: LinkTable[Tipo] | 4e9f4a91a6156f3ae9cb · Comparativa D | Dropdown | false | Tipo |
| bca0ee0ea5b15511653b | Segmentación: LinkTable[Marca] | 4e9f4a91a6156f3ae9cb · Comparativa D | Dropdown | false | Año Fecha_hora |
| c0b505e2b4ffa356f12b | Segmentación: Fecha (Calendario[Año]) | 4e9f4a91a6156f3ae9cb · Comparativa D | Dropdown | false | Mes nombre |
| 0220d6a089a8cb92560d | Segmentación: LinkTable[Marca] | 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | Dropdown | false | Año Fecha_hora |
| 2cf80ab98068add02471 | Segmentación: LinkTable[Tecnología] | 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | Dropdown | false | sub_tipificacion |
| 58182ea5861697c42b7e | Segmentación: Departamento (LinkTable[Departamento Final]) | 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | Dropdown | false | usuarioasignado |
| ad189ae90e0047ed42d8 | Segmentación: LinkTable[Segmento] | 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | Dropdown | false | status_citas |
| b5428fe188a770087824 | Segmentación: Línea (LinkTable[Gama]) | 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | Dropdown | false | marca |
| e742d4a3a0e8a0183697 | Segmentación: Fecha (Calendario[Año]) | 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | Dropdown | false | Mes nombre |
| ebd80e4d522550d8ba03 | Segmentación: LinkTable[Combustible] | 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | Dropdown | false | Combustible |
| 427762fa2eb0cbedaff2 | Segmentación: LinkTable[Combustible] | 7d10678b1286f2e06dcc · Entregas/Inventario B | Dropdown | false | Combustible |
| 5371e15a1141aa0c4fdc | Segmentación: Línea (LinkTable[Gama]) | 7d10678b1286f2e06dcc · Entregas/Inventario B | Dropdown | false | marca |
| 5b1501500f54776309e1 | Segmentación: Departamento (LinkTable[Departamento Final]) | 7d10678b1286f2e06dcc · Entregas/Inventario B | Dropdown | false | usuarioasignado |
| a2146c3f07c79e7d03bf | Segmentación: LinkTable[Marca] | 7d10678b1286f2e06dcc · Entregas/Inventario B | Dropdown | false | Año Fecha_hora |
| ccf1af0ddf32e6dd3fc3 | Segmentación: LinkTable[Tecnología] | 7d10678b1286f2e06dcc · Entregas/Inventario B | Dropdown | false | sub_tipificacion |
| f4bda9ed08eeb012f292 | Segmentación: Fecha (Calendario[Año]) | 7d10678b1286f2e06dcc · Entregas/Inventario B | Dropdown | false | Mes nombre |
| fafa0e92d18d55c37c9d | Segmentación: LinkTable[Centro] | 7d10678b1286f2e06dcc · Entregas/Inventario B | Dropdown | false | Centro |
| 1b674926a6b20176f44e | Segmentación: LinkTable[Combustible] | bfa9c0bd4af4d1694b26 · General - Finandina | Dropdown | false | Combustible |
| 2cbe7529395b46478835 | Segmentación: Departamento (LinkTable[Departamento Final]) | bfa9c0bd4af4d1694b26 · General - Finandina | Dropdown | false | usuarioasignado |
| 2d05b439247efeeaffed | Segmentación: LinkTable[Tecnología] | bfa9c0bd4af4d1694b26 · General - Finandina | Dropdown | false | sub_tipificacion |
| 72ab2bdd5447f768feb8 | Segmentación: Línea (LinkTable[Gama]) | bfa9c0bd4af4d1694b26 · General - Finandina | Dropdown | false | marca |
| 8b29a3466158c85516d8 | Segmentación: LinkTable[Marca] | bfa9c0bd4af4d1694b26 · General - Finandina | Dropdown | false | Año Fecha_hora |
| 94e564a58a51f976250a | Segmentación: Fecha (Calendario[Año]) | bfa9c0bd4af4d1694b26 · General - Finandina | Dropdown | false | Mes nombre |
| b5eb3b25e037fbd26509 | Segmentación: LinkTable[Segmento] | bfa9c0bd4af4d1694b26 · General - Finandina | Dropdown | false | status_citas |
| 208e133ac0de56270562 | Segmentación: LinkTable[Combustible] | dce4b60237b79978e8a5 · Entregas/Inventario | Dropdown | false | Combustible |
| 36a18c0a54a3338750c1 | Segmentación: LinkTable[Centro] | dce4b60237b79978e8a5 · Entregas/Inventario | Dropdown | false | Centro |
| 90eb6edb04bd74309e0b | Segmentación: LinkTable[Tecnología] | dce4b60237b79978e8a5 · Entregas/Inventario | Dropdown | false | sub_tipificacion |
| afffef8b59e49e9c0e6e | Segmentación: Línea (LinkTable[Gama]) | dce4b60237b79978e8a5 · Entregas/Inventario | Dropdown | false | marca |
| b42e81a0aa20d09c09a8 | Segmentación: Departamento (LinkTable[Departamento Final]) | dce4b60237b79978e8a5 · Entregas/Inventario | Dropdown | false | usuarioasignado |
| d405429a1e8009556337 | Segmentación: LinkTable[Marca] | dce4b60237b79978e8a5 · Entregas/Inventario | Dropdown | false | Año Fecha_hora |
| dbd012a5e917a42942d9 | Segmentación: Fecha (Calendario[Año]) | dce4b60237b79978e8a5 · Entregas/Inventario | Dropdown | false | Mes nombre |

## 11.3 Interacciones (82)

Evidencia: `visualInteractions` de cada `page.json`.

| Página | Visual origen | Visual destino | Tipo |
|---|---|---|---|
| 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | 613665f3cc26fe25f601 · Traspasos por Día de la Semana | e052eee231e0ef2820d9 · Tendencia de Traspasos | DataFilter |
| 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | 613665f3cc26fe25f601 · Traspasos por Día de la Semana | 445ddb3149f7a21a790b · Traspasos por Marca y Línea | DataFilter |
| 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | 613665f3cc26fe25f601 · Traspasos por Día de la Semana | b2582d517cda79ef43f3 · Traspasos por Tecnología y Combustible | DataFilter |
| 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | 613665f3cc26fe25f601 · Traspasos por Día de la Semana | 191c2a35324a817aacfd · Traspasos por Segmento | DataFilter |
| 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | e052eee231e0ef2820d9 · Tendencia de Traspasos | 613665f3cc26fe25f601 · Traspasos por Día de la Semana | DataFilter |
| 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | e052eee231e0ef2820d9 · Tendencia de Traspasos | b2582d517cda79ef43f3 · Traspasos por Tecnología y Combustible | DataFilter |
| 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | e052eee231e0ef2820d9 · Tendencia de Traspasos | 191c2a35324a817aacfd · Traspasos por Segmento | DataFilter |
| 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | 445ddb3149f7a21a790b · Traspasos por Marca y Línea | 191c2a35324a817aacfd · Traspasos por Segmento | DataFilter |
| 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | 445ddb3149f7a21a790b · Traspasos por Marca y Línea | 613665f3cc26fe25f601 · Traspasos por Día de la Semana | DataFilter |
| 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | 445ddb3149f7a21a790b · Traspasos por Marca y Línea | e052eee231e0ef2820d9 · Tendencia de Traspasos | DataFilter |
| 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | d694802594a5a09b14b3 · Entregas Traspasos y Matrículas por Centro y Marca | b2582d517cda79ef43f3 · Traspasos por Tecnología y Combustible | DataFilter |
| 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | d694802594a5a09b14b3 · Entregas Traspasos y Matrículas por Centro y Marca | 445ddb3149f7a21a790b · Traspasos por Marca y Línea | DataFilter |
| 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | d694802594a5a09b14b3 · Entregas Traspasos y Matrículas por Centro y Marca | e052eee231e0ef2820d9 · Tendencia de Traspasos | DataFilter |
| 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | d694802594a5a09b14b3 · Entregas Traspasos y Matrículas por Centro y Marca | 613665f3cc26fe25f601 · Traspasos por Día de la Semana | DataFilter |
| 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | 191c2a35324a817aacfd · Traspasos por Segmento | b2582d517cda79ef43f3 · Traspasos por Tecnología y Combustible | DataFilter |
| 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | 191c2a35324a817aacfd · Traspasos por Segmento | 445ddb3149f7a21a790b · Traspasos por Marca y Línea | DataFilter |
| 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | 191c2a35324a817aacfd · Traspasos por Segmento | 613665f3cc26fe25f601 · Traspasos por Día de la Semana | DataFilter |
| 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | 191c2a35324a817aacfd · Traspasos por Segmento | e052eee231e0ef2820d9 · Tendencia de Traspasos | DataFilter |
| 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | b2582d517cda79ef43f3 · Traspasos por Tecnología y Combustible | 191c2a35324a817aacfd · Traspasos por Segmento | DataFilter |
| 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | b2582d517cda79ef43f3 · Traspasos por Tecnología y Combustible | 445ddb3149f7a21a790b · Traspasos por Marca y Línea | DataFilter |
| 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | b2582d517cda79ef43f3 · Traspasos por Tecnología y Combustible | e052eee231e0ef2820d9 · Tendencia de Traspasos | DataFilter |
| 0ccb8fde81311cc47ce7 · Análisis de Mercado - Finandina A | b2582d517cda79ef43f3 · Traspasos por Tecnología y Combustible | 613665f3cc26fe25f601 · Traspasos por Día de la Semana | DataFilter |
| 0fb25469bde0887f2205 · Clientes C | 778f30ffa7277e03da0a · Tendencia de Entregas y Clientes | 6d68030204ba3d5200e4 · Entregas por Género | DataFilter |
| 0fb25469bde0887f2205 · Clientes C | dc95de2e02498dea440d · Recurrencia de Clientes | f4874cc538a881174378 · Clientes por Marca y Línea | DataFilter |
| 0fb25469bde0887f2205 · Clientes C | dc95de2e02498dea440d · Recurrencia de Clientes | 778f30ffa7277e03da0a · Tendencia de Entregas y Clientes | DataFilter |
| 0fb25469bde0887f2205 · Clientes C | dc95de2e02498dea440d · Recurrencia de Clientes | 6d68030204ba3d5200e4 · Entregas por Género | DataFilter |
| 0fb25469bde0887f2205 · Clientes C | dc95de2e02498dea440d · Recurrencia de Clientes | 9e1400f7bc15b231a9de · Entregas por Cliente | DataFilter |
| 0fb25469bde0887f2205 · Clientes C | f4874cc538a881174378 · Clientes por Marca y Línea | 778f30ffa7277e03da0a · Tendencia de Entregas y Clientes | DataFilter |
| 0fb25469bde0887f2205 · Clientes C | f4874cc538a881174378 · Clientes por Marca y Línea | 6d68030204ba3d5200e4 · Entregas por Género | DataFilter |
| 0fb25469bde0887f2205 · Clientes C | f4874cc538a881174378 · Clientes por Marca y Línea | dc95de2e02498dea440d · Recurrencia de Clientes | DataFilter |
| 0fb25469bde0887f2205 · Clientes C | 6d68030204ba3d5200e4 · Entregas por Género | 778f30ffa7277e03da0a · Tendencia de Entregas y Clientes | DataFilter |
| 0fb25469bde0887f2205 · Clientes C | 6d68030204ba3d5200e4 · Entregas por Género | f4874cc538a881174378 · Clientes por Marca y Línea | DataFilter |
| 0fb25469bde0887f2205 · Clientes C | 6d68030204ba3d5200e4 · Entregas por Género | dc95de2e02498dea440d · Recurrencia de Clientes | DataFilter |
| 0fb25469bde0887f2205 · Clientes C | 6d68030204ba3d5200e4 · Entregas por Género | 9e1400f7bc15b231a9de · Entregas por Cliente | DataFilter |
| 0fb25469bde0887f2205 · Clientes C | 9e1400f7bc15b231a9de · Entregas por Cliente | f4874cc538a881174378 · Clientes por Marca y Línea | DataFilter |
| 0fb25469bde0887f2205 · Clientes C | 9e1400f7bc15b231a9de · Entregas por Cliente | 778f30ffa7277e03da0a · Tendencia de Entregas y Clientes | DataFilter |
| 0fb25469bde0887f2205 · Clientes C | 9e1400f7bc15b231a9de · Entregas por Cliente | dc95de2e02498dea440d · Recurrencia de Clientes | DataFilter |
| 0fb25469bde0887f2205 · Clientes C | 9e1400f7bc15b231a9de · Entregas por Cliente | 6d68030204ba3d5200e4 · Entregas por Género | DataFilter |
| 4e9f4a91a6156f3ae9cb · Comparativa D | 8819bdb06ef3ce573185 · Entregas Traspasos y Matrículas por Centro y Marca | 8f2c9ac33265f938a863 · Tendencia Tecnología y Combustible | DataFilter |
| 4e9f4a91a6156f3ae9cb · Comparativa D | ad7a30ce7541d1c8675b · Entregas por Día de la Semana | a8b3b0a75e044a34cfe9 · Tendencia de Entregas vs Traspasos y Matrículas | DataFilter |
| 4e9f4a91a6156f3ae9cb · Comparativa D | ad7a30ce7541d1c8675b · Entregas por Día de la Semana | dd362712fb7dadba912d · Tendencia Tecnología y Combustible | DataFilter |
| 4e9f4a91a6156f3ae9cb · Comparativa D | 8f2c9ac33265f938a863 · Tendencia Tecnología y Combustible | a8b3b0a75e044a34cfe9 · Tendencia de Entregas vs Traspasos y Matrículas | DataFilter |
| 4e9f4a91a6156f3ae9cb · Comparativa D | 8f2c9ac33265f938a863 · Tendencia Tecnología y Combustible | ad7a30ce7541d1c8675b · Entregas por Día de la Semana | DataFilter |
| 4e9f4a91a6156f3ae9cb · Comparativa D | dd362712fb7dadba912d · Tendencia Tecnología y Combustible | a8b3b0a75e044a34cfe9 · Tendencia de Entregas vs Traspasos y Matrículas | DataFilter |
| 4e9f4a91a6156f3ae9cb · Comparativa D | dd362712fb7dadba912d · Tendencia Tecnología y Combustible | ad7a30ce7541d1c8675b · Entregas por Día de la Semana | DataFilter |
| 4e9f4a91a6156f3ae9cb · Comparativa D | 8819bdb06ef3ce573185 · Entregas Traspasos y Matrículas por Centro y Marca | a8b3b0a75e044a34cfe9 · Tendencia de Entregas vs Traspasos y Matrículas | DataFilter |
| 4e9f4a91a6156f3ae9cb · Comparativa D | 8819bdb06ef3ce573185 · Entregas Traspasos y Matrículas por Centro y Marca | ad7a30ce7541d1c8675b · Entregas por Día de la Semana | DataFilter |
| 4e9f4a91a6156f3ae9cb · Comparativa D | 8819bdb06ef3ce573185 · Entregas Traspasos y Matrículas por Centro y Marca | dd362712fb7dadba912d · Tendencia Tecnología y Combustible | DataFilter |
| 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | ee5d1940c00630013de7 · Traspasos por Día de la Semana | 5605a6d48d225d1ee00d · Tendencia de Traspasos | DataFilter |
| 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | ee5d1940c00630013de7 · Traspasos por Día de la Semana | e739e7021b46012ae126 · Traspasos por Marca y Línea | DataFilter |
| 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | ee5d1940c00630013de7 · Traspasos por Día de la Semana | 8cd42538520bee5b268b · Traspasos por Tecnología y Combustible | DataFilter |
| 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | ee5d1940c00630013de7 · Traspasos por Día de la Semana | 009581f3cc05a5bca3cd · Traspasos por Segmento | DataFilter |
| 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | 5605a6d48d225d1ee00d · Tendencia de Traspasos | ee5d1940c00630013de7 · Traspasos por Día de la Semana | DataFilter |
| 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | 5605a6d48d225d1ee00d · Tendencia de Traspasos | 8cd42538520bee5b268b · Traspasos por Tecnología y Combustible | DataFilter |
| 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | 5605a6d48d225d1ee00d · Tendencia de Traspasos | 009581f3cc05a5bca3cd · Traspasos por Segmento | DataFilter |
| 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | e739e7021b46012ae126 · Traspasos por Marca y Línea | 009581f3cc05a5bca3cd · Traspasos por Segmento | DataFilter |
| 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | e739e7021b46012ae126 · Traspasos por Marca y Línea | ee5d1940c00630013de7 · Traspasos por Día de la Semana | DataFilter |
| 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | e739e7021b46012ae126 · Traspasos por Marca y Línea | 5605a6d48d225d1ee00d · Tendencia de Traspasos | DataFilter |
| 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | ecd998631b1105d1508a · Entregas Traspasos y Matrículas por Centro y Marca | 8cd42538520bee5b268b · Traspasos por Tecnología y Combustible | DataFilter |
| 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | ecd998631b1105d1508a · Entregas Traspasos y Matrículas por Centro y Marca | e739e7021b46012ae126 · Traspasos por Marca y Línea | DataFilter |
| 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | ecd998631b1105d1508a · Entregas Traspasos y Matrículas por Centro y Marca | 5605a6d48d225d1ee00d · Tendencia de Traspasos | DataFilter |
| 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | ecd998631b1105d1508a · Entregas Traspasos y Matrículas por Centro y Marca | ee5d1940c00630013de7 · Traspasos por Día de la Semana | DataFilter |
| 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | 009581f3cc05a5bca3cd · Traspasos por Segmento | 8cd42538520bee5b268b · Traspasos por Tecnología y Combustible | DataFilter |
| 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | 009581f3cc05a5bca3cd · Traspasos por Segmento | e739e7021b46012ae126 · Traspasos por Marca y Línea | DataFilter |
| 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | 009581f3cc05a5bca3cd · Traspasos por Segmento | ee5d1940c00630013de7 · Traspasos por Día de la Semana | DataFilter |
| 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | 009581f3cc05a5bca3cd · Traspasos por Segmento | 5605a6d48d225d1ee00d · Tendencia de Traspasos | DataFilter |
| 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | 8cd42538520bee5b268b · Traspasos por Tecnología y Combustible | 009581f3cc05a5bca3cd · Traspasos por Segmento | DataFilter |
| 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | 8cd42538520bee5b268b · Traspasos por Tecnología y Combustible | e739e7021b46012ae126 · Traspasos por Marca y Línea | DataFilter |
| 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | 8cd42538520bee5b268b · Traspasos por Tecnología y Combustible | 5605a6d48d225d1ee00d · Tendencia de Traspasos | DataFilter |
| 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | 8cd42538520bee5b268b · Traspasos por Tecnología y Combustible | ee5d1940c00630013de7 · Traspasos por Día de la Semana | DataFilter |
| 7d10678b1286f2e06dcc · Entregas/Inventario B | 105f4e647ce563c3528e · Tendencia de Entregas e Inventario | c00395ecc8848cba94c6 · Días (prom) en Inventario | DataFilter |
| 7d10678b1286f2e06dcc · Entregas/Inventario B | 105f4e647ce563c3528e · Tendencia de Entregas e Inventario | 3ee20dd43f7454cc2165 · Traspasos por Tecnología y Combustible | DataFilter |
| 7d10678b1286f2e06dcc · Entregas/Inventario B | b28bdd81d8fe002331dc · Top 5 Gamas por Centro | c00395ecc8848cba94c6 · Días (prom) en Inventario | DataFilter |
| 7d10678b1286f2e06dcc · Entregas/Inventario B | b28bdd81d8fe002331dc · Top 5 Gamas por Centro | 105f4e647ce563c3528e · Tendencia de Entregas e Inventario | DataFilter |
| 7d10678b1286f2e06dcc · Entregas/Inventario B | 3bc15328374521721448 · Entregas por Marca y Línea | 3ee20dd43f7454cc2165 · Traspasos por Tecnología y Combustible | DataFilter |
| 7d10678b1286f2e06dcc · Entregas/Inventario B | 3bc15328374521721448 · Entregas por Marca y Línea | c00395ecc8848cba94c6 · Días (prom) en Inventario | DataFilter |
| 7d10678b1286f2e06dcc · Entregas/Inventario B | 3bc15328374521721448 · Entregas por Marca y Línea | 105f4e647ce563c3528e · Tendencia de Entregas e Inventario | DataFilter |
| 7d10678b1286f2e06dcc · Entregas/Inventario B | 3ee20dd43f7454cc2165 · Traspasos por Tecnología y Combustible | c00395ecc8848cba94c6 · Días (prom) en Inventario | DataFilter |
| 7d10678b1286f2e06dcc · Entregas/Inventario B | 3ee20dd43f7454cc2165 · Traspasos por Tecnología y Combustible | 105f4e647ce563c3528e · Tendencia de Entregas e Inventario | DataFilter |
| 7d10678b1286f2e06dcc · Entregas/Inventario B | 93c070190aad4c0483cd · Inventario por Centro | 3ee20dd43f7454cc2165 · Traspasos por Tecnología y Combustible | DataFilter |
| 7d10678b1286f2e06dcc · Entregas/Inventario B | 93c070190aad4c0483cd · Inventario por Centro | 105f4e647ce563c3528e · Tendencia de Entregas e Inventario | DataFilter |
| 7d10678b1286f2e06dcc · Entregas/Inventario B | 93c070190aad4c0483cd · Inventario por Centro | c00395ecc8848cba94c6 · Días (prom) en Inventario | DataFilter |

# 12. Bookmarks, botones y navegación

Evidencia: `GC - Usados.Report/definition/bookmarks/<bookmark_id>.bookmark.json`.

## 12.1 Bookmarks (10)

Opciones comunes a la mayoría de los bookmarks: `suppressData=True, preserveNewVisualVisibility=True`. Solo se indican en la tabla las que difieren.

«Targets» son los visuales a los que se aplica el bookmark (`targetVisualNames`). Un target puede **existir** en el PBIP y aun así **no funcionar** (referencia rota de datos). El estado del bookmark considera ambas cosas.

| bookmark_id | Nombre | Página | Opciones distintas | Targets: total / existen / funcionan | Invocado por | Estado de uso | Motivo |
|---|---|---|---|---|---|---|---|
| 144d811ea58423002412 | 4 Precio | 142283710a501749aa2c · Comparativa | — | 0 / 0 / 0 | 3cb9cebd7034286e9985 · Precio | En uso | Lo invoca un botón o navegador |
| 45ea6d648acb2d54db61 | 2 Gamas | dce4b60237b79978e8a5 · Entregas/Inventario | — | 1 / 1 / 1 | 43f074d8496e010ad9c6 · Inventario; fd54952bc00d075de45e · Gamas; 7bf7d3b5b05a550ce3a4 · Inventario; b0ab326766b14c79844b · Gamas; 624dc02ea8b5c3c08ed2 · Inventario; adc3d1586cc664704968 · Gamas | En uso | Lo invoca un botón o navegador |
| 53131a79c4a7b712011e | 3 General | 3095349bcb0e2043a100 · Clientes | — | 0 / 0 / 0 | 694ee495cee0300a1d79 · General; f5ecf56f97a068555988 · General | En uso | Lo invoca un botón o navegador |
| 59de3c14ad0004a64ab1 | 3 Detalle | 3095349bcb0e2043a100 · Clientes | — | 0 / 0 / 0 | 3b8e47223c907629b807 · Detalle | En uso | Lo invoca un botón o navegador |
| 5e0e330a919ea5c48a9b | 1 Tendencia | 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | — | 0 / 0 / 0 | 3c8d2fa392847015338c · Tendencia | En uso | Lo invoca un botón o navegador |
| 7c2b895886a10db7b937 | 4 Marca | 142283710a501749aa2c · Comparativa | — | 0 / 0 / 0 | 9d81f1453b09e08c0366 · Marca | En uso | Lo invoca un botón o navegador |
| 917490ea77ed208ee67d | 1 Días | 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | — | 0 / 0 / 0 | a3cdf1f28a9d62664545 · Días | En uso | Lo invoca un botón o navegador |
| b72f24a1960a8c488121 | 4 Tendencia | 142283710a501749aa2c · Comparativa | — | 0 / 0 / 0 | eac651da13ae507b8926 · Tendencia | En uso | Lo invoca un botón o navegador |
| deba4b1455a6051a7dd8 | 2 Inventario | dce4b60237b79978e8a5 · Entregas/Inventario | — | 0 / 0 / 0 | 61e78b375d9ee51d0684 · Inventario | En uso | Lo invoca un botón o navegador |
| e5682202079bb0233033 | 4 Días | 142283710a501749aa2c · Comparativa | — | 0 / 0 / 0 | 53b8efb0ec6bcb976b06 · Días | En uso | Lo invoca un botón o navegador |

## 12.2 Detalle de cada bookmark

Una fila por bookmark y efecto. «Se aplica» = lo que realmente pasa al activar el bookmark. «Guardado sin efecto» = estados que Power BI guardó al crear el bookmark (foto de toda la página) pero que no se aplican porque el bookmark solo actúa sobre sus targets (`applyOnlyToTargetVisuals`). Cada visual se lista como `visual_id · nombre · funciona/roto`.

| bookmark_id | Bookmark | Página | Efecto | Cantidad | Visuales (visual_id · nombre · estado) |
|---|---|---|---|---:|---|
| 144d811ea58423002412 | 4 Precio | 142283710a501749aa2c · Comparativa | Se aplica (toda la página): muestra | 30 | 43f074d8496e010ad9c6 · Inventario · funciona; b049fdf8508d1d0017b8 · Forma sin título · funciona; ae08ae899e48114d00ed · Segmentación: Línea (LinkTable[Gama]) · funciona; cb128d2d3709aa26b4db · Usados · funciona; 0644c980d2e91c737989 · Participación Mercado Nacional · funciona; 560f835f2483c7899586 · Traspasos Finandina · funciona; a684e420892540aeb3eb · Segmentación: LinkTable[Tecnología] · funciona; 6c331eeb20ce7db15b92 · Participación Mercado Nacional · funciona; f3c35864cdd0d3d84a08 · Segmentación: Rango (entregas_totales[Rango Valor #]) · funciona; 91dda6bbe903370bb935 · Segmentación: Departamento (LinkTable[Departamento Final]) · funciona; 9941bfc3470c625a70a0 · Participación Usados · funciona; 102134738a5d4eb1bb27 · Última Actualización: · funciona; c1b0877ab65e7e67a74e · Segmentación: LinkTable[Combustible] · funciona; e6b49b4d682045e004d2 · Imagen: Logo-Nebula_(1)5102427375064219.png · funciona; faa1b561ba04c785cdcb · Análisis de Mercado - Finandina · funciona; fc8b02598702219318e0 · Forma sin título · funciona; 74ef8931a8c661b10741 · Entregas Traspasos y Matrículas por Centro y Marca · funciona; 241d1d3300139153c0ad · Tendencia Tecnología y Combustible · funciona; 5838991d23d5049dd5ae · Tendencia de Entregas vs Traspasos y Matrículas · funciona; 0f7f36803710b4151c10 · Segmentación: LinkTable[Tipo] · funciona; 1201f429a9137b5820ea · Segmentación: LinkTable[Marca] · funciona; 1224463e9e8b8ec49540 · Segmentación: Fecha (Calendario[Año]) · funciona; 956ca954e20120da09d0 · Total Entregas · funciona; edb31d10a466876d0e03 · Nuevos · funciona; afd7d198c22496003b02 · Participación Nuevos · funciona; 583de363d770d8933026 · Mercado Nacional · funciona; 152b9377511603bc0044 · Matrículas RUNT · funciona; 53b8efb0ec6bcb976b06 · Días · funciona; 9d81f1453b09e08c0366 · Marca · funciona; ae77a43bca80cc69d09a · Entregas por Precio de venta Vehículos · funciona |
| 144d811ea58423002412 | 4 Precio | 142283710a501749aa2c · Comparativa | Se aplica (toda la página): oculta | 14 | d067df201c574797ab24 · Detalle por Centro Marca Línea y Tercero · funciona; 1e9e85cf7da9ba043425 · Traspasos por Día de la Semana · funciona; b7a6f1056080759d4969 · Forma sin título · funciona; 52fd7f0146d2aeb29915 · Mes Inventario por debajo de 1              Mes Inventario E [texto recortado] · funciona; fd54952bc00d075de45e · Gamas · funciona; 21a5817b31ddd96ceec2 · Inventario por Centro · funciona; af1cb26a0883a69d077e · Pedido mínimo: (Total de entregas * 1- Inventario total) " · funciona; 803375eac6d9cbc36548 · Forma sin título · funciona; 8f582ff710e6d7013894 · Forma sin título · funciona; 694ee495cee0300a1d79 · General · funciona; 549b99a006c8d600990e · Entregas por Día de la Semana · funciona; de2cd2c02dd905ee9ab7 · Tendencia Marcas · funciona; eac651da13ae507b8926 · Tendencia · funciona; 3cb9cebd7034286e9985 · Precio · funciona |
| 45ea6d648acb2d54db61 | 2 Gamas | dce4b60237b79978e8a5 · Entregas/Inventario | Se aplica: muestra | 1 | 61e78b375d9ee51d0684 · Inventario · funciona |
| 53131a79c4a7b712011e | 3 General | 3095349bcb0e2043a100 · Clientes | Se aplica (toda la página): muestra | 27 | d6bc6282776644c4417d · Forma sin título · funciona; 7bf7d3b5b05a550ce3a4 · Inventario · funciona; 0bb02c26bb560d80a903 · Clientes · funciona; 755ada1a1a05b0a47030 · Segmentación: LinkTable[Centro] · funciona; c262e6731a295a288890 · Segmentación: Fecha (Calendario[Año]) · funciona; f86df0070ed95480cdd5 · Segmentación: Línea (LinkTable[Gama]) · funciona; ec26cae3d30608145ac8 · Clientes · funciona; fc2da6abe0e9ed16007d · Forma sin título · funciona; 1becd2e0890dad89301e · Segmentación: Tercero[Recurrencia] · funciona; 3a4066b27ab2907580a5 · Segmentación: LinkTable[Marca] · funciona; 3a5a1e695409a5ad8162 · Segmentación: LinkTable[Combustible] · funciona; 2c392576e4c6283300b5 · Entregas por Género · funciona; 1871b0b6a115270d185a · Imagen: Logo-Nebula_(1)5102427375064219.png · funciona; 5b95f1f686e1a0c1420a · Meses (prom) desde Última Entrega a Hoy · funciona; c629c831d3de974b26d5 · Tendencia de Entregas y Clientes · funciona; ceccde20951276a15a81 · Entregas por Tipo de Compra · funciona; 7e984df61598b839e0b1 · Días (prom) entre Entregas · funciona; a7c952e6466707be250e · Segmentación: LinkTable[Tecnología] · funciona; 54f5398f1bd0910527ea · Segmentación: Tipo/Genero (Tercero[Tipo Tercero]) · funciona; 9f797abb53906b421242 · Última Actualización: · funciona; b1ef52654ec5303d6e37 · Recurrencia de Clientes · funciona; 4d52bd3235a8633079ee · Entregas · funciona; 38d24eb802586581bd1e · Entregas (prom) por Cliente · funciona; 706891135278b085b0b9 · Segmentación: Departamento (LinkTable[Departamento Final]) · funciona; 65111746580a853ed972 · Clientes por Marca y Línea · funciona; 70818cd693ed639551dd · Entregas por Cliente · funciona; 3b8e47223c907629b807 · Detalle · funciona |
| 53131a79c4a7b712011e | 3 General | 3095349bcb0e2043a100 · Clientes | Se aplica (toda la página): oculta | 10 | 85865030b7c81132ad03 · Traspasos por Día de la Semana · funciona; a6e54c22066704660280 · Mes Inventario por debajo de 1              Mes Inventario E [texto recortado] · funciona; e583e8de50183546d0dd · Forma sin título · funciona; e22a8995060e6ce1ab79 · Pedido mínimo: (Total de entregas * 1- Inventario total) " · funciona; f2c25df69690dd78dd13 · Forma sin título · funciona; 9df745a2547e6bd90996 · Forma sin título · funciona; cd7838c059089c9badd0 · Inventario por Centro · funciona; b0ab326766b14c79844b · Gamas · funciona; f5ecf56f97a068555988 · General · funciona; 51c8956d90e79c705758 · Detalle por Centro, Marca, Línea y Cliente · funciona |
| 59de3c14ad0004a64ab1 | 3 Detalle | 3095349bcb0e2043a100 · Clientes | Se aplica (toda la página): muestra | 22 | d6bc6282776644c4417d · Forma sin título · funciona; 7bf7d3b5b05a550ce3a4 · Inventario · funciona; 0bb02c26bb560d80a903 · Clientes · funciona; 755ada1a1a05b0a47030 · Segmentación: LinkTable[Centro] · funciona; c262e6731a295a288890 · Segmentación: Fecha (Calendario[Año]) · funciona; f86df0070ed95480cdd5 · Segmentación: Línea (LinkTable[Gama]) · funciona; ec26cae3d30608145ac8 · Clientes · funciona; fc2da6abe0e9ed16007d · Forma sin título · funciona; 1becd2e0890dad89301e · Segmentación: Tercero[Recurrencia] · funciona; 3a4066b27ab2907580a5 · Segmentación: LinkTable[Marca] · funciona; 3a5a1e695409a5ad8162 · Segmentación: LinkTable[Combustible] · funciona; 1871b0b6a115270d185a · Imagen: Logo-Nebula_(1)5102427375064219.png · funciona; 5b95f1f686e1a0c1420a · Meses (prom) desde Última Entrega a Hoy · funciona; 7e984df61598b839e0b1 · Días (prom) entre Entregas · funciona; a7c952e6466707be250e · Segmentación: LinkTable[Tecnología] · funciona; 54f5398f1bd0910527ea · Segmentación: Tipo/Genero (Tercero[Tipo Tercero]) · funciona; 9f797abb53906b421242 · Última Actualización: · funciona; 4d52bd3235a8633079ee · Entregas · funciona; 38d24eb802586581bd1e · Entregas (prom) por Cliente · funciona; 706891135278b085b0b9 · Segmentación: Departamento (LinkTable[Departamento Final]) · funciona; f5ecf56f97a068555988 · General · funciona; 51c8956d90e79c705758 · Detalle por Centro, Marca, Línea y Cliente · funciona |
| 59de3c14ad0004a64ab1 | 3 Detalle | 3095349bcb0e2043a100 · Clientes | Se aplica (toda la página): oculta | 15 | 85865030b7c81132ad03 · Traspasos por Día de la Semana · funciona; a6e54c22066704660280 · Mes Inventario por debajo de 1              Mes Inventario E [texto recortado] · funciona; e583e8de50183546d0dd · Forma sin título · funciona; e22a8995060e6ce1ab79 · Pedido mínimo: (Total de entregas * 1- Inventario total) " · funciona; f2c25df69690dd78dd13 · Forma sin título · funciona; 9df745a2547e6bd90996 · Forma sin título · funciona; cd7838c059089c9badd0 · Inventario por Centro · funciona; b0ab326766b14c79844b · Gamas · funciona; 2c392576e4c6283300b5 · Entregas por Género · funciona; c629c831d3de974b26d5 · Tendencia de Entregas y Clientes · funciona; ceccde20951276a15a81 · Entregas por Tipo de Compra · funciona; b1ef52654ec5303d6e37 · Recurrencia de Clientes · funciona; 65111746580a853ed972 · Clientes por Marca y Línea · funciona; 70818cd693ed639551dd · Entregas por Cliente · funciona; 3b8e47223c907629b807 · Detalle · funciona |
| 5e0e330a919ea5c48a9b | 1 Tendencia | 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | Se aplica (toda la página): muestra | 26 | 009581f3cc05a5bca3cd · Traspasos por Segmento · funciona; 0220d6a089a8cb92560d · Segmentación: LinkTable[Marca] · funciona; 1b42ab470228027806ec · Variación Periodo · funciona; 21f765295cb07ce5b549 · Análisis de Mercado - Finandina · funciona; 2cd7bfe0ae7250625655 · Traspasos por Departamento · funciona; 2cf80ab98068add02471 · Segmentación: LinkTable[Tecnología] · funciona; 3c5e30985ea31ec29c0d · Traspasos · funciona; 5605a6d48d225d1ee00d · Tendencia de Traspasos · funciona; 58182ea5861697c42b7e · Segmentación: Departamento (LinkTable[Departamento Final]) · funciona; 714b9243e1a58a15037c · Combustible Líder · funciona; 7ae376290adccc20772c · Forma sin título · funciona; 8cd42538520bee5b268b · Traspasos por Tecnología y Combustible · funciona; 8fd92463528becc328b1 · Departamento Líder · funciona; 913013115550923c2071 · Forma sin título · funciona; a51859edec42086053e5 · Marca Líder · funciona; ad189ae90e0047ed42d8 · Segmentación: LinkTable[Segmento] · funciona; b5428fe188a770087824 · Segmentación: Línea (LinkTable[Gama]) · funciona; c6f940f6bcea8b0ddb0e · Imagen: Logo-Nebula_(1)5102427375064219.png · funciona; cc9c228c3e8429505588 · Segmento Líder · funciona; dbb610e2dcc2449909a7 · Variación Año · funciona; e739e7021b46012ae126 · Traspasos por Marca y Línea · funciona; e742d4a3a0e8a0183697 · Segmentación: Fecha (Calendario[Año]) · funciona; e965e27feb00c0188c89 · Última Actualización: · funciona; ebd80e4d522550d8ba03 · Segmentación: LinkTable[Combustible] · funciona; ecd998631b1105d1508a · Entregas Traspasos y Matrículas por Centro y Marca · funciona; a3cdf1f28a9d62664545 · Días · funciona |
| 5e0e330a919ea5c48a9b | 1 Tendencia | 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | Se aplica (toda la página): oculta | 2 | ee5d1940c00630013de7 · Traspasos por Día de la Semana · funciona; 3c8d2fa392847015338c · Tendencia · funciona |
| 7c2b895886a10db7b937 | 4 Marca | 142283710a501749aa2c · Comparativa | Se aplica (toda la página): muestra | 30 | 43f074d8496e010ad9c6 · Inventario · funciona; b049fdf8508d1d0017b8 · Forma sin título · funciona; ae08ae899e48114d00ed · Segmentación: Línea (LinkTable[Gama]) · funciona; cb128d2d3709aa26b4db · Usados · funciona; 0644c980d2e91c737989 · Participación Mercado Nacional · funciona; 560f835f2483c7899586 · Traspasos Finandina · funciona; a684e420892540aeb3eb · Segmentación: LinkTable[Tecnología] · funciona; 6c331eeb20ce7db15b92 · Participación Mercado Nacional · funciona; f3c35864cdd0d3d84a08 · Segmentación: Rango (entregas_totales[Rango Valor #]) · funciona; 91dda6bbe903370bb935 · Segmentación: Departamento (LinkTable[Departamento Final]) · funciona; 9941bfc3470c625a70a0 · Participación Usados · funciona; 102134738a5d4eb1bb27 · Última Actualización: · funciona; c1b0877ab65e7e67a74e · Segmentación: LinkTable[Combustible] · funciona; e6b49b4d682045e004d2 · Imagen: Logo-Nebula_(1)5102427375064219.png · funciona; faa1b561ba04c785cdcb · Análisis de Mercado - Finandina · funciona; fc8b02598702219318e0 · Forma sin título · funciona; 74ef8931a8c661b10741 · Entregas Traspasos y Matrículas por Centro y Marca · funciona; 241d1d3300139153c0ad · Tendencia Tecnología y Combustible · funciona; 5838991d23d5049dd5ae · Tendencia de Entregas vs Traspasos y Matrículas · funciona; 0f7f36803710b4151c10 · Segmentación: LinkTable[Tipo] · funciona; 1201f429a9137b5820ea · Segmentación: LinkTable[Marca] · funciona; 1224463e9e8b8ec49540 · Segmentación: Fecha (Calendario[Año]) · funciona; 956ca954e20120da09d0 · Total Entregas · funciona; edb31d10a466876d0e03 · Nuevos · funciona; afd7d198c22496003b02 · Participación Nuevos · funciona; 583de363d770d8933026 · Mercado Nacional · funciona; 152b9377511603bc0044 · Matrículas RUNT · funciona; de2cd2c02dd905ee9ab7 · Tendencia Marcas · funciona; 53b8efb0ec6bcb976b06 · Días · funciona; 3cb9cebd7034286e9985 · Precio · funciona |
| 7c2b895886a10db7b937 | 4 Marca | 142283710a501749aa2c · Comparativa | Se aplica (toda la página): oculta | 14 | d067df201c574797ab24 · Detalle por Centro Marca Línea y Tercero · funciona; 1e9e85cf7da9ba043425 · Traspasos por Día de la Semana · funciona; b7a6f1056080759d4969 · Forma sin título · funciona; 52fd7f0146d2aeb29915 · Mes Inventario por debajo de 1              Mes Inventario E [texto recortado] · funciona; fd54952bc00d075de45e · Gamas · funciona; 21a5817b31ddd96ceec2 · Inventario por Centro · funciona; af1cb26a0883a69d077e · Pedido mínimo: (Total de entregas * 1- Inventario total) " · funciona; 803375eac6d9cbc36548 · Forma sin título · funciona; 8f582ff710e6d7013894 · Forma sin título · funciona; 694ee495cee0300a1d79 · General · funciona; 549b99a006c8d600990e · Entregas por Día de la Semana · funciona; eac651da13ae507b8926 · Tendencia · funciona; 9d81f1453b09e08c0366 · Marca · funciona; ae77a43bca80cc69d09a · Entregas por Precio de venta Vehículos · funciona |
| 917490ea77ed208ee67d | 1 Días | 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | Se aplica (toda la página): muestra | 26 | 009581f3cc05a5bca3cd · Traspasos por Segmento · funciona; 0220d6a089a8cb92560d · Segmentación: LinkTable[Marca] · funciona; 1b42ab470228027806ec · Variación Periodo · funciona; 21f765295cb07ce5b549 · Análisis de Mercado - Finandina · funciona; 2cd7bfe0ae7250625655 · Traspasos por Departamento · funciona; 2cf80ab98068add02471 · Segmentación: LinkTable[Tecnología] · funciona; 3c5e30985ea31ec29c0d · Traspasos · funciona; 58182ea5861697c42b7e · Segmentación: Departamento (LinkTable[Departamento Final]) · funciona; 714b9243e1a58a15037c · Combustible Líder · funciona; 7ae376290adccc20772c · Forma sin título · funciona; 8cd42538520bee5b268b · Traspasos por Tecnología y Combustible · funciona; 8fd92463528becc328b1 · Departamento Líder · funciona; 913013115550923c2071 · Forma sin título · funciona; a51859edec42086053e5 · Marca Líder · funciona; ad189ae90e0047ed42d8 · Segmentación: LinkTable[Segmento] · funciona; b5428fe188a770087824 · Segmentación: Línea (LinkTable[Gama]) · funciona; c6f940f6bcea8b0ddb0e · Imagen: Logo-Nebula_(1)5102427375064219.png · funciona; cc9c228c3e8429505588 · Segmento Líder · funciona; dbb610e2dcc2449909a7 · Variación Año · funciona; e739e7021b46012ae126 · Traspasos por Marca y Línea · funciona; e742d4a3a0e8a0183697 · Segmentación: Fecha (Calendario[Año]) · funciona; e965e27feb00c0188c89 · Última Actualización: · funciona; ebd80e4d522550d8ba03 · Segmentación: LinkTable[Combustible] · funciona; ecd998631b1105d1508a · Entregas Traspasos y Matrículas por Centro y Marca · funciona; ee5d1940c00630013de7 · Traspasos por Día de la Semana · funciona; 3c8d2fa392847015338c · Tendencia · funciona |
| 917490ea77ed208ee67d | 1 Días | 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | Se aplica (toda la página): oculta | 2 | 5605a6d48d225d1ee00d · Tendencia de Traspasos · funciona; a3cdf1f28a9d62664545 · Días · funciona |
| b72f24a1960a8c488121 | 4 Tendencia | 142283710a501749aa2c · Comparativa | Se aplica (toda la página): muestra | 29 | 43f074d8496e010ad9c6 · Inventario · funciona; b049fdf8508d1d0017b8 · Forma sin título · funciona; ae08ae899e48114d00ed · Segmentación: Línea (LinkTable[Gama]) · funciona; cb128d2d3709aa26b4db · Usados · funciona; 0644c980d2e91c737989 · Participación Mercado Nacional · funciona; 560f835f2483c7899586 · Traspasos Finandina · funciona; a684e420892540aeb3eb · Segmentación: LinkTable[Tecnología] · funciona; 6c331eeb20ce7db15b92 · Participación Mercado Nacional · funciona; f3c35864cdd0d3d84a08 · Segmentación: Rango (entregas_totales[Rango Valor #]) · funciona; 91dda6bbe903370bb935 · Segmentación: Departamento (LinkTable[Departamento Final]) · funciona; 9941bfc3470c625a70a0 · Participación Usados · funciona; 102134738a5d4eb1bb27 · Última Actualización: · funciona; c1b0877ab65e7e67a74e · Segmentación: LinkTable[Combustible] · funciona; e6b49b4d682045e004d2 · Imagen: Logo-Nebula_(1)5102427375064219.png · funciona; faa1b561ba04c785cdcb · Análisis de Mercado - Finandina · funciona; fc8b02598702219318e0 · Forma sin título · funciona; 74ef8931a8c661b10741 · Entregas Traspasos y Matrículas por Centro y Marca · funciona; 241d1d3300139153c0ad · Tendencia Tecnología y Combustible · funciona; 5838991d23d5049dd5ae · Tendencia de Entregas vs Traspasos y Matrículas · funciona; 0f7f36803710b4151c10 · Segmentación: LinkTable[Tipo] · funciona; 1201f429a9137b5820ea · Segmentación: LinkTable[Marca] · funciona; 1224463e9e8b8ec49540 · Segmentación: Fecha (Calendario[Año]) · funciona; 956ca954e20120da09d0 · Total Entregas · funciona; edb31d10a466876d0e03 · Nuevos · funciona; afd7d198c22496003b02 · Participación Nuevos · funciona; 583de363d770d8933026 · Mercado Nacional · funciona; 152b9377511603bc0044 · Matrículas RUNT · funciona; de2cd2c02dd905ee9ab7 · Tendencia Marcas · funciona; 53b8efb0ec6bcb976b06 · Días · funciona |
| b72f24a1960a8c488121 | 4 Tendencia | 142283710a501749aa2c · Comparativa | Se aplica (toda la página): oculta | 12 | d067df201c574797ab24 · Detalle por Centro Marca Línea y Tercero · funciona; 1e9e85cf7da9ba043425 · Traspasos por Día de la Semana · funciona; b7a6f1056080759d4969 · Forma sin título · funciona; 52fd7f0146d2aeb29915 · Mes Inventario por debajo de 1              Mes Inventario E [texto recortado] · funciona; fd54952bc00d075de45e · Gamas · funciona; 21a5817b31ddd96ceec2 · Inventario por Centro · funciona; af1cb26a0883a69d077e · Pedido mínimo: (Total de entregas * 1- Inventario total) " · funciona; 803375eac6d9cbc36548 · Forma sin título · funciona; 8f582ff710e6d7013894 · Forma sin título · funciona; 694ee495cee0300a1d79 · General · funciona; 549b99a006c8d600990e · Entregas por Día de la Semana · funciona; eac651da13ae507b8926 · Tendencia · funciona |
| deba4b1455a6051a7dd8 | 2 Inventario | dce4b60237b79978e8a5 · Entregas/Inventario | Se aplica (toda la página): muestra | 30 | ac5737288e0023a3b508 · Forma sin título · funciona; 370f159ac1a86097dc9a · Imagen: Logo-Nebula_(1)5102427375064219.png · funciona; 8ee494b46d9a450bab89 · Tendencia de Entregas e Inventario · funciona; 7910cbc0d26a038a5564 · Inventario Total · funciona; 82d0f4427e9b3b681154 · Facturados No Entregados · funciona; 208e133ac0de56270562 · Segmentación: LinkTable[Combustible] · funciona; 9c918b1267702569032e · Sugerido Ventas · funciona; afffef8b59e49e9c0e6e · Segmentación: Línea (LinkTable[Gama]) · funciona; b42e81a0aa20d09c09a8 · Segmentación: Departamento (LinkTable[Departamento Final]) · funciona; ea05e880a0a6eec623ee · Inventario / Entregas Totales · funciona; 592e747308100dd8113c · Días (prom) en Inventario · funciona; d405429a1e8009556337 · Segmentación: LinkTable[Marca] · funciona; 6e118ef3aa762239d160 · Días (prom) en Inventario · funciona; 402c900158d0c45172d8 · Entregas · funciona; 90eb6edb04bd74309e0b · Segmentación: LinkTable[Tecnología] · funciona; dbd012a5e917a42942d9 · Segmentación: Fecha (Calendario[Año]) · funciona; 36a18c0a54a3338750c1 · Segmentación: LinkTable[Centro] · funciona; 41396ed0484c0273cd0e · Traspasos por Tecnología y Combustible · funciona; 624dc02ea8b5c3c08ed2 · Inventario · funciona; 288f52205686124e0177 · Mes Inventario por debajo de 1              Mes Inventario E [texto recortado] · funciona; fe886007489a0c365706 · Forma sin título · funciona; 52169e6ab399ea8393da · Pedido mínimo: (Total de entregas * 1- Inventario total) · funciona; 1af9c93197804603d096 · Forma sin título · funciona; 575aa8a710aa90e0e175 · Forma sin título · funciona; 28c046920703c4062566 · Inventario por Centro · funciona; adc3d1586cc664704968 · Gamas · funciona; 2dc8c015e430ae0060d4 · Inventario · funciona; 3626bac7dded423e5eb0 · Última Actualización: · funciona; afc63eaf05181031061d · Forma sin título · funciona; 23ad1023ec7833c1c616 · no existe en el PBIP |
| deba4b1455a6051a7dd8 | 2 Inventario | dce4b60237b79978e8a5 · Entregas/Inventario | Se aplica (toda la página): oculta | 3 | e7caab3862020b92c990 · Traspasos por Día de la Semana · funciona; 44a66b55b370abdab879 · Top 5 Gamas por Centro · funciona; 61e78b375d9ee51d0684 · Inventario · funciona |
| e5682202079bb0233033 | 4 Días | 142283710a501749aa2c · Comparativa | Se aplica (toda la página): muestra | 29 | 43f074d8496e010ad9c6 · Inventario · funciona; b049fdf8508d1d0017b8 · Forma sin título · funciona; ae08ae899e48114d00ed · Segmentación: Línea (LinkTable[Gama]) · funciona; cb128d2d3709aa26b4db · Usados · funciona; 0644c980d2e91c737989 · Participación Mercado Nacional · funciona; 560f835f2483c7899586 · Traspasos Finandina · funciona; a684e420892540aeb3eb · Segmentación: LinkTable[Tecnología] · funciona; 6c331eeb20ce7db15b92 · Participación Mercado Nacional · funciona; f3c35864cdd0d3d84a08 · Segmentación: Rango (entregas_totales[Rango Valor #]) · funciona; 91dda6bbe903370bb935 · Segmentación: Departamento (LinkTable[Departamento Final]) · funciona; 9941bfc3470c625a70a0 · Participación Usados · funciona; 102134738a5d4eb1bb27 · Última Actualización: · funciona; c1b0877ab65e7e67a74e · Segmentación: LinkTable[Combustible] · funciona; e6b49b4d682045e004d2 · Imagen: Logo-Nebula_(1)5102427375064219.png · funciona; faa1b561ba04c785cdcb · Análisis de Mercado - Finandina · funciona; fc8b02598702219318e0 · Forma sin título · funciona; 74ef8931a8c661b10741 · Entregas Traspasos y Matrículas por Centro y Marca · funciona; 241d1d3300139153c0ad · Tendencia Tecnología y Combustible · funciona; 0f7f36803710b4151c10 · Segmentación: LinkTable[Tipo] · funciona; 549b99a006c8d600990e · Entregas por Día de la Semana · funciona; 1201f429a9137b5820ea · Segmentación: LinkTable[Marca] · funciona; 1224463e9e8b8ec49540 · Segmentación: Fecha (Calendario[Año]) · funciona; 956ca954e20120da09d0 · Total Entregas · funciona; edb31d10a466876d0e03 · Nuevos · funciona; afd7d198c22496003b02 · Participación Nuevos · funciona; 583de363d770d8933026 · Mercado Nacional · funciona; 152b9377511603bc0044 · Matrículas RUNT · funciona; de2cd2c02dd905ee9ab7 · Tendencia Marcas · funciona; eac651da13ae507b8926 · Tendencia · funciona |
| e5682202079bb0233033 | 4 Días | 142283710a501749aa2c · Comparativa | Se aplica (toda la página): oculta | 12 | d067df201c574797ab24 · Detalle por Centro Marca Línea y Tercero · funciona; 1e9e85cf7da9ba043425 · Traspasos por Día de la Semana · funciona; b7a6f1056080759d4969 · Forma sin título · funciona; 52fd7f0146d2aeb29915 · Mes Inventario por debajo de 1              Mes Inventario E [texto recortado] · funciona; fd54952bc00d075de45e · Gamas · funciona; 21a5817b31ddd96ceec2 · Inventario por Centro · funciona; af1cb26a0883a69d077e · Pedido mínimo: (Total de entregas * 1- Inventario total) " · funciona; 803375eac6d9cbc36548 · Forma sin título · funciona; 8f582ff710e6d7013894 · Forma sin título · funciona; 694ee495cee0300a1d79 · General · funciona; 5838991d23d5049dd5ae · Tendencia de Entregas vs Traspasos y Matrículas · funciona; 53b8efb0ec6bcb976b06 · Días · funciona |

## 12.3 Estados guardados sin efecto

Matriz por página: una fila por visual y una columna por bookmark. `O` = guardado oculto, `V` = guardado visible, `·` = sin estado guardado en ese bookmark. Son estados que Power BI guardó en la foto de la página pero que no se aplican porque el bookmark solo actúa sobre sus targets (12.2). Se mapean para que un cambio futuro sobre el bookmark (por ejemplo, quitar `applyOnlyToTargetVisuals`) conozca su efecto.

Ninguno.

## 12.4 Botones y acciones

| Botón (visual_id · nombre) | Página | Acción | Destino | Bookmark asociado |
|---|---|---|---|---|
| 3cb9cebd7034286e9985 · Precio | 142283710a501749aa2c · Comparativa | Bookmark | 9630eb975328dbb52d75 · no existe en el PBIP | 144d811ea58423002412 · 4 Precio |
| 43f074d8496e010ad9c6 · Inventario | 142283710a501749aa2c · Comparativa | Bookmark | 9630eb975328dbb52d75 · no existe en el PBIP | 45ea6d648acb2d54db61 · 2 Gamas |
| 53b8efb0ec6bcb976b06 · Días | 142283710a501749aa2c · Comparativa | Bookmark | 9630eb975328dbb52d75 · no existe en el PBIP | e5682202079bb0233033 · 4 Días |
| 694ee495cee0300a1d79 · General | 142283710a501749aa2c · Comparativa | Bookmark | 9630eb975328dbb52d75 · no existe en el PBIP | 53131a79c4a7b712011e · 3 General |
| 9d81f1453b09e08c0366 · Marca | 142283710a501749aa2c · Comparativa | Bookmark | 9630eb975328dbb52d75 · no existe en el PBIP | 7c2b895886a10db7b937 · 4 Marca |
| eac651da13ae507b8926 · Tendencia | 142283710a501749aa2c · Comparativa | Bookmark | 9630eb975328dbb52d75 · no existe en el PBIP | b72f24a1960a8c488121 · 4 Tendencia |
| fd54952bc00d075de45e · Gamas | 142283710a501749aa2c · Comparativa | Bookmark | 9630eb975328dbb52d75 · no existe en el PBIP | 45ea6d648acb2d54db61 · 2 Gamas |
| 3b8e47223c907629b807 · Detalle | 3095349bcb0e2043a100 · Clientes | Bookmark | 9630eb975328dbb52d75 · no existe en el PBIP | 59de3c14ad0004a64ab1 · 3 Detalle |
| 7bf7d3b5b05a550ce3a4 · Inventario | 3095349bcb0e2043a100 · Clientes | Bookmark | 9630eb975328dbb52d75 · no existe en el PBIP | 45ea6d648acb2d54db61 · 2 Gamas |
| b0ab326766b14c79844b · Gamas | 3095349bcb0e2043a100 · Clientes | Bookmark | 9630eb975328dbb52d75 · no existe en el PBIP | 45ea6d648acb2d54db61 · 2 Gamas |
| f5ecf56f97a068555988 · General | 3095349bcb0e2043a100 · Clientes | Bookmark | 9630eb975328dbb52d75 · no existe en el PBIP | 53131a79c4a7b712011e · 3 General |
| 3c8d2fa392847015338c · Tendencia | 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | Bookmark | 9630eb975328dbb52d75 · no existe en el PBIP | 5e0e330a919ea5c48a9b · 1 Tendencia |
| a3cdf1f28a9d62664545 · Días | 7969fdead720b5ad9044 · Análisis de Mercado - Finandina | Bookmark | 9630eb975328dbb52d75 · no existe en el PBIP | 917490ea77ed208ee67d · 1 Días |
| 61e78b375d9ee51d0684 · Inventario | dce4b60237b79978e8a5 · Entregas/Inventario | Bookmark | 9630eb975328dbb52d75 · no existe en el PBIP | deba4b1455a6051a7dd8 · 2 Inventario |
| 624dc02ea8b5c3c08ed2 · Inventario | dce4b60237b79978e8a5 · Entregas/Inventario | Bookmark | 9630eb975328dbb52d75 · no existe en el PBIP | 45ea6d648acb2d54db61 · 2 Gamas |
| adc3d1586cc664704968 · Gamas | dce4b60237b79978e8a5 · Entregas/Inventario | Bookmark | 9630eb975328dbb52d75 · no existe en el PBIP | 45ea6d648acb2d54db61 · 2 Gamas |

## 12.5 Tooltips y drillthrough

No encontrado: ninguna página es de tipo Tooltip o Drillthrough.

El efecto real al activar cada bookmark o botón no se ve en los archivos; se declara en 17.1.

# 13. Recursos, tema y presentación

Sección de estética: archivos gráficos, dónde está ubicado cada elemento visual de diseño (banners, logos, formas, textos) y el tema.

## 13.1 Archivos de recursos (3)

Rutas relativas a la carpeta del BI (`C:/dev/MCP_POWERBI/01_bi/01_versiones/00_original/GC - Usados`).

| resource_id | Tipo | Ruta del archivo | Peso (bytes) | Tamaño original (px) | Usos | Estado de uso |
|---|---|---|---:|---|---:|---|
| CY24SU10 | BaseTheme | GC - Usados.Report/StaticResources/SharedResources/BaseThemes/CY24SU10.json | 14168 | — | 0 | Uso técnico |
| Custom4159595302994621.json | CustomTheme | GC - Usados.Report/StaticResources/RegisteredResources/Custom4159595302994621.json | 176 | — | 0 | Uso técnico |
| Logo-Nebula_(1)5102427375064219.png | Image | GC - Usados.Report/StaticResources/RegisteredResources/Logo-Nebula_(1)5102427375064219.png | 1863 | 160×36 | 9 | En uso |

## 13.2 Ubicación de los elementos de diseño por página

Incluye todo lo que está dentro de un banner (también tarjetas y segmentaciones, porque forman parte de su composición) y, fuera del banner, las imágenes, formas, textos y botones. Un banner es una forma que ocupa al menos el 80 % del ancho de la página; pertenecen a él los elementos que quedan dentro de su franja vertical. Tamaño colocado frente al original indica la escala de cada imagen.

### Análisis de Mercado - Finandina A (`0ccb8fde81311cc47ce7`)

| Zona | visual_id | Elemento | Rol en el diseño | x | y | Ancho | Alto | z | Oculto | Imagen (archivo · original → colocado) |
|---|---|---|---|---:|---:|---:|---:|---:|---|---|
| Banner superior | c3e1c43d3ddfccf5b2ce | Forma sin título | Fondo del banner | 0 | 0 | 1299 | 157 | 0 | No | — |
| Banner superior | d1c1ab30f896ab3748e1 | Análisis de Mercado - Finandina | Título / texto | 10 | 9 | 499 | 58 | 1000 | No | — |
| Banner superior | 8601b51fe5a008c28485 | Forma sin título | Separador / forma | 500 | 16 | 16 | 42 | 2000 | No | — |
| Banner superior | 4cb77852ef595fda2b68 | Última Actualización: | Contenido: Tarjeta | 517 | 16 | 214 | 52 | 3000 | No | — |
| Banner superior | b2317257da83b7377c94 | Imagen: Logo-Nebula_(1)5102427375064219.png | Logo / imagen | 1164 | 16 | 88 | 45 | 5000 | No | Logo-Nebula_(1)5102427375064219.png · 160×36 → 88×45 (55 %) · GC - Usados.Report/StaticResources/RegisteredResources/Logo-Nebula_(1)5102427375064219.png |
| Banner superior | f038f8ee777d5cfb3e10 | Segmentación: Fecha (Calendario[Año]) | Contenido: Segmentación | 8 | 80 | 148 | 71 | 6000 | No | — |
| Banner superior | 38200ed46968c9ce2b50 | Segmentación: LinkTable[Marca] | Contenido: Segmentación | 161 | 80 | 99 | 71 | 9000 | No | — |
| Banner superior | 4f4f63238b41fbc65585 | Segmentación: Línea (LinkTable[Gama]) | Contenido: Segmentación | 267 | 80 | 105 | 71 | 8000 | No | — |
| Banner superior | c209f1c668541a331e47 | Segmentación: Departamento (LinkTable[Departamento Final]) | Contenido: Segmentación | 376 | 80 | 151 | 71 | 11000 | No | — |
| Banner superior | 4c6b29931b0e92f77ce8 | Segmentación: LinkTable[Segmento] | Contenido: Segmentación | 532 | 80 | 169 | 71 | 7000 | No | — |
| Banner superior | bc27a5fa81e01c2487c8 | Segmentación: LinkTable[Tecnología] | Contenido: Segmentación | 706 | 80 | 136 | 70 | 10000 | No | — |
| Banner superior | 873fcd954a78b6337d3d | Segmentación: LinkTable[Combustible] | Contenido: Segmentación | 847 | 80 | 151 | 71 | 12000 | No | — |
| Cuerpo de la página | 6c23361dfa022b6eb113 | Notas: / La información corresponde a registros de vehículos [texto recortado] | Título / texto | 0 | 1127 | 1298 | 74 | 26000 | No | — |

### Análisis de Mercado - Finandina (`7969fdead720b5ad9044`)

| Zona | visual_id | Elemento | Rol en el diseño | x | y | Ancho | Alto | z | Oculto | Imagen (archivo · original → colocado) |
|---|---|---|---|---:|---:|---:|---:|---:|---|---|
| Banner superior | 7ae376290adccc20772c | Forma sin título | Fondo del banner | 0 | 0 | 1299 | 157 | 2000 | No | — |
| Banner superior | 21f765295cb07ce5b549 | Análisis de Mercado - Finandina | Título / texto | 10 | 9 | 499 | 58 | 3000 | No | — |
| Banner superior | 913013115550923c2071 | Forma sin título | Separador / forma | 500 | 16 | 16 | 42 | 4000 | No | — |
| Banner superior | e965e27feb00c0188c89 | Última Actualización: | Contenido: Tarjeta | 517 | 16 | 214 | 52 | 5000 | No | — |
| Banner superior | c6f940f6bcea8b0ddb0e | Imagen: Logo-Nebula_(1)5102427375064219.png | Logo / imagen | 1164 | 16 | 88 | 45 | 7000 | No | Logo-Nebula_(1)5102427375064219.png · 160×36 → 88×45 (55 %) · GC - Usados.Report/StaticResources/RegisteredResources/Logo-Nebula_(1)5102427375064219.png |
| Banner superior | e742d4a3a0e8a0183697 | Segmentación: Fecha (Calendario[Año]) | Contenido: Segmentación | 8 | 80 | 148 | 71 | 8000 | No | — |
| Banner superior | 0220d6a089a8cb92560d | Segmentación: LinkTable[Marca] | Contenido: Segmentación | 161 | 80 | 99 | 71 | 11000 | No | — |
| Banner superior | b5428fe188a770087824 | Segmentación: Línea (LinkTable[Gama]) | Contenido: Segmentación | 267 | 80 | 105 | 71 | 10000 | No | — |
| Banner superior | 58182ea5861697c42b7e | Segmentación: Departamento (LinkTable[Departamento Final]) | Contenido: Segmentación | 376 | 80 | 151 | 71 | 13000 | No | — |
| Banner superior | ad189ae90e0047ed42d8 | Segmentación: LinkTable[Segmento] | Contenido: Segmentación | 532 | 80 | 169 | 71 | 9000 | No | — |
| Banner superior | 2cf80ab98068add02471 | Segmentación: LinkTable[Tecnología] | Contenido: Segmentación | 706 | 80 | 136 | 70 | 12000 | No | — |
| Banner superior | ebd80e4d522550d8ba03 | Segmentación: LinkTable[Combustible] | Contenido: Segmentación | 847 | 80 | 151 | 71 | 14000 | No | — |
| Cuerpo de la página | 3c8d2fa392847015338c | Tendencia | Forma / fondo de bloque | 565 | 257 | 100 | 24 | 27000 | Sí | — |
| Cuerpo de la página | a3cdf1f28a9d62664545 | Días | Forma / fondo de bloque | 565 | 257 | 100 | 24 | 26000 | No | — |

### Entregas/Inventario B (`7d10678b1286f2e06dcc`)

| Zona | visual_id | Elemento | Rol en el diseño | x | y | Ancho | Alto | z | Oculto | Imagen (archivo · original → colocado) |
|---|---|---|---|---:|---:|---:|---:|---:|---|---|
| Banner superior | bfa930f2e408615a1689 | Forma sin título | Fondo del banner | 0 | 0 | 1299 | 157 | 0 | No | — |
| Banner superior | e4e196f875df3b333faa | Inventario | Título / texto | 10 | 8 | 303 | 59 | 1000 | No | — |
| Banner superior | 04ccf95101643f187326 | Imagen: Logo-Nebula_(1)5102427375064219.png | Logo / imagen | 1164 | 16 | 88 | 45 | 4000 | No | Logo-Nebula_(1)5102427375064219.png · 160×36 → 88×45 (55 %) · GC - Usados.Report/StaticResources/RegisteredResources/Logo-Nebula_(1)5102427375064219.png |
| Banner superior | f075175d7ddc68ca326d | Última Actualización: | Contenido: Tarjeta | 323 | 17 | 214 | 52 | 3000 | No | — |
| Banner superior | e2c888732bfd6b0a0080 | Forma sin título | Separador / forma | 307 | 20 | 16 | 42 | 2000 | No | — |
| Banner superior | f4bda9ed08eeb012f292 | Segmentación: Fecha (Calendario[Año]) | Contenido: Segmentación | 8 | 80 | 148 | 71 | 8000 | No | — |
| Banner superior | a2146c3f07c79e7d03bf | Segmentación: LinkTable[Marca] | Contenido: Segmentación | 161 | 80 | 99 | 71 | 10000 | No | — |
| Banner superior | 5371e15a1141aa0c4fdc | Segmentación: Línea (LinkTable[Gama]) | Contenido: Segmentación | 267 | 80 | 105 | 71 | 9000 | No | — |
| Banner superior | 5b1501500f54776309e1 | Segmentación: Departamento (LinkTable[Departamento Final]) | Contenido: Segmentación | 376 | 80 | 151 | 71 | 12000 | No | — |
| Banner superior | fafa0e92d18d55c37c9d | Segmentación: LinkTable[Centro] | Contenido: Segmentación | 531 | 80 | 169 | 71 | 14000 | No | — |
| Banner superior | ccf1af0ddf32e6dd3fc3 | Segmentación: LinkTable[Tecnología] | Contenido: Segmentación | 706 | 80 | 136 | 70 | 11000 | No | — |
| Banner superior | 427762fa2eb0cbedaff2 | Segmentación: LinkTable[Combustible] | Contenido: Segmentación | 847 | 80 | 151 | 71 | 13000 | No | — |
| Cuerpo de la página | 6b6a7243c8be494f54b0 | Pedido mínimo: (Total de entregas * 1- Inventario total) " | Título / texto | 290 | 1424 | 718 | 38 | 26000 | No | — |
| Cuerpo de la página | 41007a3bb3dbf72c9b2e | Mes Inventario por debajo de 1              Mes Inventario E [texto recortado] | Título / texto | 179 | 1467 | 1013 | 32 | 27000 | No | — |
| Cuerpo de la página | 706c76ae00e32f267edd | Forma sin título | Separador / forma | 586 | 1472 | 19 | 19 | 23000 | No | — |
| Cuerpo de la página | 8728edaa932e6470b252 | Forma sin título | Separador / forma | 791 | 1472 | 20 | 21 | 24000 | No | — |
| Cuerpo de la página | 50af45b0f7930b58e3a6 | Forma sin título | Forma / fondo de bloque | 986 | 1472 | 21 | 21 | 25000 | No | — |

### Entregas/Inventario (`dce4b60237b79978e8a5`)

| Zona | visual_id | Elemento | Rol en el diseño | x | y | Ancho | Alto | z | Oculto | Imagen (archivo · original → colocado) |
|---|---|---|---|---:|---:|---:|---:|---:|---|---|
| Banner superior | ac5737288e0023a3b508 | Forma sin título | Fondo del banner | 0 | 0 | 1299 | 157 | 1000 | No | — |
| Banner superior | 2dc8c015e430ae0060d4 | Inventario | Título / texto | 10 | 8 | 303 | 59 | 29000 | No | — |
| Banner superior | 370f159ac1a86097dc9a | Imagen: Logo-Nebula_(1)5102427375064219.png | Logo / imagen | 1164 | 16 | 88 | 45 | 2000 | No | Logo-Nebula_(1)5102427375064219.png · 160×36 → 88×45 (55 %) · GC - Usados.Report/StaticResources/RegisteredResources/Logo-Nebula_(1)5102427375064219.png |
| Banner superior | 3626bac7dded423e5eb0 | Última Actualización: | Contenido: Tarjeta | 323 | 17 | 214 | 52 | 31000 | No | — |
| Banner superior | afc63eaf05181031061d | Forma sin título | Separador / forma | 307 | 20 | 16 | 42 | 30000 | No | — |
| Banner superior | dbd012a5e917a42942d9 | Segmentación: Fecha (Calendario[Año]) | Contenido: Segmentación | 8 | 80 | 148 | 71 | 7000 | No | — |
| Banner superior | d405429a1e8009556337 | Segmentación: LinkTable[Marca] | Contenido: Segmentación | 161 | 80 | 99 | 71 | 9000 | No | — |
| Banner superior | afffef8b59e49e9c0e6e | Segmentación: Línea (LinkTable[Gama]) | Contenido: Segmentación | 267 | 80 | 105 | 71 | 8000 | No | — |
| Banner superior | b42e81a0aa20d09c09a8 | Segmentación: Departamento (LinkTable[Departamento Final]) | Contenido: Segmentación | 376 | 80 | 151 | 71 | 11000 | No | — |
| Banner superior | 36a18c0a54a3338750c1 | Segmentación: LinkTable[Centro] | Contenido: Segmentación | 531 | 80 | 169 | 71 | 13000 | No | — |
| Banner superior | 90eb6edb04bd74309e0b | Segmentación: LinkTable[Tecnología] | Contenido: Segmentación | 706 | 80 | 136 | 70 | 10000 | No | — |
| Banner superior | 208e133ac0de56270562 | Segmentación: LinkTable[Combustible] | Contenido: Segmentación | 847 | 80 | 151 | 71 | 12000 | No | — |
| Cuerpo de la página | 624dc02ea8b5c3c08ed2 | Inventario | Forma / fondo de bloque | 1314 | 455 | 100 | 24 | 21000 | No | — |
| Cuerpo de la página | 52169e6ab399ea8393da | Pedido mínimo: (Total de entregas * 1- Inventario total) | Título / texto | 655 | 459 | 341 | 38 | 26000 | Sí | — |
| Cuerpo de la página | 61e78b375d9ee51d0684 | Inventario | Forma / fondo de bloque | 1166 | 465 | 100 | 24 | 32000 | No | — |
| Cuerpo de la página | adc3d1586cc664704968 | Gamas | Forma / fondo de bloque | 1156 | 470 | 100 | 24 | 28000 | Sí | — |
| Cuerpo de la página | 288f52205686124e0177 | Mes Inventario por debajo de 1              Mes Inventario E [texto recortado] | Título / texto | 451 | 687 | 757 | 33 | 27000 | Sí | — |
| Cuerpo de la página | 575aa8a710aa90e0e175 | Forma sin título | Separador / forma | 943 | 692 | 20 | 21 | 24000 | Sí | — |
| Cuerpo de la página | fe886007489a0c365706 | Forma sin título | Forma / fondo de bloque | 1138 | 692 | 21 | 21 | 25000 | Sí | — |
| Cuerpo de la página | 1af9c93197804603d096 | Forma sin título | Separador / forma | 738 | 694 | 19 | 19 | 23000 | Sí | — |

### Clientes C  (`0fb25469bde0887f2205`)

| Zona | visual_id | Elemento | Rol en el diseño | x | y | Ancho | Alto | z | Oculto | Imagen (archivo · original → colocado) |
|---|---|---|---|---:|---:|---:|---:|---:|---|---|
| Banner superior | 874ba802e22b0b77d0fa | Forma sin título | Fondo del banner | 0 | 0 | 1299 | 157 | 0 | No | — |
| Banner superior | 0c794a8782a4e57d32bd | Clientes | Título / texto | 10 | 8 | 303 | 59 | 1000 | No | — |
| Banner superior | 71ee488f00c358c3a1dc | Imagen: Logo-Nebula_(1)5102427375064219.png | Logo / imagen | 1164 | 16 | 88 | 45 | 4000 | No | Logo-Nebula_(1)5102427375064219.png · 160×36 → 88×45 (55 %) · GC - Usados.Report/StaticResources/RegisteredResources/Logo-Nebula_(1)5102427375064219.png |
| Banner superior | db7b095a670fdc216724 | Última Actualización: | Contenido: Tarjeta | 323 | 17 | 214 | 52 | 3000 | No | — |
| Banner superior | 4787e4c47e1307b17303 | Forma sin título | Separador / forma | 307 | 20 | 16 | 42 | 2000 | No | — |
| Banner superior | 39e8ab2b7706e3130274 | Segmentación: Fecha (Calendario[Año]) | Contenido: Segmentación | 8 | 80 | 140 | 71 | 7000 | No | — |
| Banner superior | 3e9ac422aef864db6798 | Segmentación: Línea (LinkTable[Gama]) | Contenido: Segmentación | 267 | 80 | 105 | 71 | 8000 | No | — |
| Banner superior | f0c8ba897a0f3c137551 | Segmentación: Departamento (LinkTable[Departamento Final]) | Contenido: Segmentación | 376 | 80 | 151 | 71 | 11000 | No | — |
| Banner superior | 375858f287e6c11cb354 | Segmentación: LinkTable[Centro] | Contenido: Segmentación | 531 | 80 | 161 | 71 | 13000 | No | — |
| Banner superior | b74c3436047f10cafef0 | Segmentación: LinkTable[Tecnología] | Contenido: Segmentación | 701 | 80 | 136 | 70 | 10000 | No | — |
| Banner superior | 6d631fbe5f10b68bb65c | Segmentación: LinkTable[Combustible] | Contenido: Segmentación | 847 | 80 | 147 | 70 | 12000 | No | — |
| Banner superior | d63e6b7e93fee89323fd | Segmentación: Tipo/Genero (Tercero[Tipo Tercero]) | Contenido: Segmentación | 1164 | 80 | 125 | 71 | 15000 | No | — |
| Banner superior | 62872e88ad78ce9451e0 | Segmentación: LinkTable[Marca] | Contenido: Segmentación | 158 | 81 | 101 | 70 | 9000 | No | — |
| Banner superior | 61ad1ffaf3cff08bbae0 | Segmentación: Tercero[Recurrencia] | Contenido: Segmentación | 1003 | 81 | 154 | 70 | 14000 | No | — |

### Clientes (`3095349bcb0e2043a100`)

| Zona | visual_id | Elemento | Rol en el diseño | x | y | Ancho | Alto | z | Oculto | Imagen (archivo · original → colocado) |
|---|---|---|---|---:|---:|---:|---:|---:|---|---|
| Banner superior | d6bc6282776644c4417d | Forma sin título | Fondo del banner | 0 | 0 | 1299 | 157 | 1000 | No | — |
| Banner superior | 0bb02c26bb560d80a903 | Clientes | Título / texto | 10 | 8 | 303 | 59 | 10000 | No | — |
| Banner superior | 1871b0b6a115270d185a | Imagen: Logo-Nebula_(1)5102427375064219.png | Logo / imagen | 1164 | 16 | 88 | 45 | 13000 | No | Logo-Nebula_(1)5102427375064219.png · 160×36 → 88×45 (55 %) · GC - Usados.Report/StaticResources/RegisteredResources/Logo-Nebula_(1)5102427375064219.png |
| Banner superior | 9f797abb53906b421242 | Última Actualización: | Contenido: Tarjeta | 323 | 17 | 214 | 52 | 12000 | No | — |
| Banner superior | fc2da6abe0e9ed16007d | Forma sin título | Separador / forma | 307 | 20 | 16 | 42 | 11000 | No | — |
| Banner superior | c262e6731a295a288890 | Segmentación: Fecha (Calendario[Año]) | Contenido: Segmentación | 8 | 80 | 140 | 71 | 16000 | No | — |
| Banner superior | f86df0070ed95480cdd5 | Segmentación: Línea (LinkTable[Gama]) | Contenido: Segmentación | 267 | 80 | 105 | 71 | 17000 | No | — |
| Banner superior | 706891135278b085b0b9 | Segmentación: Departamento (LinkTable[Departamento Final]) | Contenido: Segmentación | 380 | 80 | 151 | 71 | 20000 | No | — |
| Banner superior | a7c952e6466707be250e | Segmentación: LinkTable[Tecnología] | Contenido: Segmentación | 707 | 80 | 136 | 70 | 19000 | No | — |
| Banner superior | 3a5a1e695409a5ad8162 | Segmentación: LinkTable[Combustible] | Contenido: Segmentación | 852 | 80 | 147 | 70 | 21000 | No | — |
| Banner superior | 3a4066b27ab2907580a5 | Segmentación: LinkTable[Marca] | Contenido: Segmentación | 158 | 81 | 101 | 70 | 18000 | No | — |
| Banner superior | 755ada1a1a05b0a47030 | Segmentación: LinkTable[Centro] | Contenido: Segmentación | 537 | 81 | 161 | 71 | 22000 | No | — |
| Banner superior | 1becd2e0890dad89301e | Segmentación: Tercero[Recurrencia] | Contenido: Segmentación | 1006 | 81 | 135 | 69 | 23000 | No | — |
| Banner superior | 54f5398f1bd0910527ea | Segmentación: Tipo/Genero (Tercero[Tipo Tercero]) | Contenido: Segmentación | 1149 | 81 | 125 | 71 | 24000 | No | — |
| Cuerpo de la página | f5ecf56f97a068555988 | General | Forma / fondo de bloque | 1171 | 209 | 100 | 24 | 35000 | Sí | — |
| Cuerpo de la página | 3b8e47223c907629b807 | Detalle | Forma / fondo de bloque | 1174 | 209 | 100 | 24 | 34000 | No | — |
| Cuerpo de la página | 7bf7d3b5b05a550ce3a4 | Inventario | Forma / fondo de bloque | 1314 | 455 | 100 | 24 | 2000 | No | — |
| Cuerpo de la página | e22a8995060e6ce1ab79 | Pedido mínimo: (Total de entregas * 1- Inventario total) " | Título / texto | 655 | 459 | 341 | 38 | 7000 | Sí | — |
| Cuerpo de la página | b0ab326766b14c79844b | Gamas | Forma / fondo de bloque | 1156 | 470 | 100 | 24 | 9000 | Sí | — |
| Cuerpo de la página | a6e54c22066704660280 | Mes Inventario por debajo de 1              Mes Inventario E [texto recortado] | Título / texto | 451 | 687 | 757 | 33 | 8000 | Sí | — |
| Cuerpo de la página | 9df745a2547e6bd90996 | Forma sin título | Separador / forma | 943 | 692 | 20 | 21 | 5000 | Sí | — |
| Cuerpo de la página | e583e8de50183546d0dd | Forma sin título | Forma / fondo de bloque | 1138 | 692 | 21 | 21 | 6000 | Sí | — |
| Cuerpo de la página | f2c25df69690dd78dd13 | Forma sin título | Separador / forma | 738 | 694 | 19 | 19 | 4000 | Sí | — |

### Comparativa D (`4e9f4a91a6156f3ae9cb`)

| Zona | visual_id | Elemento | Rol en el diseño | x | y | Ancho | Alto | z | Oculto | Imagen (archivo · original → colocado) |
|---|---|---|---|---:|---:|---:|---:|---:|---|---|
| Banner superior | d70a41a1a25ab3cb6f7d | Forma sin título | Fondo del banner | 0 | 0 | 1299 | 157 | 0 | No | — |
| Banner superior | 61b96812fb8e0bf3380f | Análisis de Mercado - Finandina | Título / texto | 10 | 9 | 499 | 58 | 1000 | No | — |
| Banner superior | 6736ca53593863f1fb06 | Forma sin título | Separador / forma | 500 | 16 | 16 | 42 | 2000 | No | — |
| Banner superior | 4a242325339b6133d24c | Última Actualización: | Contenido: Tarjeta | 517 | 16 | 214 | 52 | 3000 | No | — |
| Banner superior | 5d439b21207eb9385b8f | Imagen: Logo-Nebula_(1)5102427375064219.png | Logo / imagen | 1164 | 16 | 88 | 45 | 5000 | No | Logo-Nebula_(1)5102427375064219.png · 160×36 → 88×45 (55 %) · GC - Usados.Report/StaticResources/RegisteredResources/Logo-Nebula_(1)5102427375064219.png |
| Banner superior | c0b505e2b4ffa356f12b | Segmentación: Fecha (Calendario[Año]) | Contenido: Segmentación | 8 | 80 | 148 | 71 | 6000 | No | — |
| Banner superior | bca0ee0ea5b15511653b | Segmentación: LinkTable[Marca] | Contenido: Segmentación | 161 | 80 | 99 | 71 | 8000 | No | — |
| Banner superior | 09f2e23e825c2697154f | Segmentación: Línea (LinkTable[Gama]) | Contenido: Segmentación | 267 | 80 | 105 | 71 | 7000 | No | — |
| Banner superior | 3e7ec8b23f1fd3d0c54e | Segmentación: Departamento (LinkTable[Departamento Final]) | Contenido: Segmentación | 376 | 80 | 151 | 71 | 10000 | No | — |
| Banner superior | 2f4264bbfb61e18ab188 | Segmentación: LinkTable[Tecnología] | Contenido: Segmentación | 532 | 80 | 136 | 70 | 9000 | No | — |
| Banner superior | 55abaaa77e5290face96 | Segmentación: LinkTable[Combustible] | Contenido: Segmentación | 673 | 80 | 151 | 71 | 11000 | No | — |
| Banner superior | ac023611ed758fcf2dff | Segmentación: LinkTable[Tipo] | Contenido: Segmentación | 829 | 80 | 151 | 71 | 18000 | No | — |
| Banner superior | 3c76b53aa4d7d0ae4431 | Segmentación: Rango (entregas_totales[Rango Valor #]) | Contenido: Segmentación | 987 | 80 | 213 | 70 | 30000 | No | — |

### Comparativa  (`142283710a501749aa2c`)

| Zona | visual_id | Elemento | Rol en el diseño | x | y | Ancho | Alto | z | Oculto | Imagen (archivo · original → colocado) |
|---|---|---|---|---:|---:|---:|---:|---:|---|---|
| Banner superior | b049fdf8508d1d0017b8 | Forma sin título | Fondo del banner | 0 | 0 | 1299 | 157 | 3000 | No | — |
| Banner superior | faa1b561ba04c785cdcb | Análisis de Mercado - Finandina | Título / texto | 10 | 9 | 499 | 58 | 14000 | No | — |
| Banner superior | fc8b02598702219318e0 | Forma sin título | Separador / forma | 500 | 16 | 16 | 42 | 15000 | No | — |
| Banner superior | 102134738a5d4eb1bb27 | Última Actualización: | Contenido: Tarjeta | 517 | 16 | 214 | 52 | 16000 | No | — |
| Banner superior | e6b49b4d682045e004d2 | Imagen: Logo-Nebula_(1)5102427375064219.png | Logo / imagen | 1164 | 16 | 88 | 45 | 18000 | No | Logo-Nebula_(1)5102427375064219.png · 160×36 → 88×45 (55 %) · GC - Usados.Report/StaticResources/RegisteredResources/Logo-Nebula_(1)5102427375064219.png |
| Banner superior | 1224463e9e8b8ec49540 | Segmentación: Fecha (Calendario[Año]) | Contenido: Segmentación | 8 | 80 | 148 | 71 | 19000 | No | — |
| Banner superior | 1201f429a9137b5820ea | Segmentación: LinkTable[Marca] | Contenido: Segmentación | 161 | 80 | 99 | 71 | 21000 | No | — |
| Banner superior | ae08ae899e48114d00ed | Segmentación: Línea (LinkTable[Gama]) | Contenido: Segmentación | 267 | 80 | 105 | 71 | 20000 | No | — |
| Banner superior | 91dda6bbe903370bb935 | Segmentación: Departamento (LinkTable[Departamento Final]) | Contenido: Segmentación | 376 | 80 | 151 | 71 | 23000 | No | — |
| Banner superior | a684e420892540aeb3eb | Segmentación: LinkTable[Tecnología] | Contenido: Segmentación | 532 | 80 | 136 | 70 | 22000 | No | — |
| Banner superior | c1b0877ab65e7e67a74e | Segmentación: LinkTable[Combustible] | Contenido: Segmentación | 673 | 80 | 151 | 71 | 24000 | No | — |
| Banner superior | 0f7f36803710b4151c10 | Segmentación: LinkTable[Tipo] | Contenido: Segmentación | 829 | 80 | 151 | 71 | 31000 | No | — |
| Banner superior | f3c35864cdd0d3d84a08 | Segmentación: Rango (entregas_totales[Rango Valor #]) | Contenido: Segmentación | 987 | 80 | 213 | 70 | 38000 | No | — |
| Cuerpo de la página | 694ee495cee0300a1d79 | General | Forma / fondo de bloque | 1171 | 209 | 100 | 24 | 12000 | Sí | — |
| Cuerpo de la página | 53b8efb0ec6bcb976b06 | Días | Forma / fondo de bloque | 544 | 293 | 100 | 24 | 40000 | No | — |
| Cuerpo de la página | eac651da13ae507b8926 | Tendencia | Forma / fondo de bloque | 544 | 293 | 100 | 24 | 41000 | Sí | — |
| Cuerpo de la página | 43f074d8496e010ad9c6 | Inventario | Forma / fondo de bloque | 1314 | 455 | 100 | 24 | 4000 | No | — |
| Cuerpo de la página | af1cb26a0883a69d077e | Pedido mínimo: (Total de entregas * 1- Inventario total) " | Título / texto | 655 | 459 | 341 | 38 | 9000 | Sí | — |
| Cuerpo de la página | fd54952bc00d075de45e | Gamas | Forma / fondo de bloque | 1156 | 470 | 100 | 24 | 11000 | Sí | — |
| Cuerpo de la página | 9d81f1453b09e08c0366 | Marca | Forma / fondo de bloque | 690 | 535 | 100 | 24 | 43000 | Sí | — |
| Cuerpo de la página | 3cb9cebd7034286e9985 | Precio | Forma / fondo de bloque | 690 | 536 | 100 | 24 | 42000 | No | — |
| Cuerpo de la página | 52fd7f0146d2aeb29915 | Mes Inventario por debajo de 1              Mes Inventario E [texto recortado] | Título / texto | 451 | 687 | 757 | 33 | 10000 | Sí | — |
| Cuerpo de la página | b7a6f1056080759d4969 | Forma sin título | Separador / forma | 943 | 692 | 20 | 21 | 7000 | Sí | — |
| Cuerpo de la página | 803375eac6d9cbc36548 | Forma sin título | Forma / fondo de bloque | 1138 | 692 | 21 | 21 | 8000 | Sí | — |
| Cuerpo de la página | 8f582ff710e6d7013894 | Forma sin título | Separador / forma | 738 | 694 | 19 | 19 | 6000 | Sí | — |

### General - Finandina (`bfa9c0bd4af4d1694b26`)

| Zona | visual_id | Elemento | Rol en el diseño | x | y | Ancho | Alto | z | Oculto | Imagen (archivo · original → colocado) |
|---|---|---|---|---:|---:|---:|---:|---:|---|---|
| Banner superior | 6d8c410a762a74a3ab8c | Forma sin título | Fondo del banner | 0 | 0 | 1299 | 157 | 0 | No | — |
| Banner superior | f8004eab1e29be560cfd | Análisis de Mercado - Finandina | Título / texto | 10 | 9 | 499 | 58 | 1000 | No | — |
| Banner superior | b1db20943b48f94f6ba1 | Forma sin título | Separador / forma | 500 | 16 | 16 | 42 | 2000 | No | — |
| Banner superior | e0a0099f6a2383b92f66 | Última Actualización: | Contenido: Tarjeta | 517 | 16 | 214 | 52 | 3000 | No | — |
| Banner superior | 3bfa2bf3fcced143b413 | Imagen: Logo-Nebula_(1)5102427375064219.png | Logo / imagen | 1164 | 16 | 88 | 45 | 4000 | No | Logo-Nebula_(1)5102427375064219.png · 160×36 → 88×45 (55 %) · GC - Usados.Report/StaticResources/RegisteredResources/Logo-Nebula_(1)5102427375064219.png |
| Banner superior | 94e564a58a51f976250a | Segmentación: Fecha (Calendario[Año]) | Contenido: Segmentación | 8 | 80 | 148 | 71 | 5000 | No | — |
| Banner superior | 8b29a3466158c85516d8 | Segmentación: LinkTable[Marca] | Contenido: Segmentación | 161 | 80 | 99 | 71 | 8000 | No | — |
| Banner superior | 72ab2bdd5447f768feb8 | Segmentación: Línea (LinkTable[Gama]) | Contenido: Segmentación | 267 | 80 | 105 | 71 | 7000 | No | — |
| Banner superior | 2cbe7529395b46478835 | Segmentación: Departamento (LinkTable[Departamento Final]) | Contenido: Segmentación | 376 | 80 | 151 | 71 | 10000 | No | — |
| Banner superior | b5eb3b25e037fbd26509 | Segmentación: LinkTable[Segmento] | Contenido: Segmentación | 532 | 80 | 169 | 71 | 6000 | No | — |
| Banner superior | 2d05b439247efeeaffed | Segmentación: LinkTable[Tecnología] | Contenido: Segmentación | 706 | 80 | 136 | 70 | 9000 | No | — |
| Banner superior | 1b674926a6b20176f44e | Segmentación: LinkTable[Combustible] | Contenido: Segmentación | 847 | 80 | 151 | 71 | 11000 | No | — |

## 13.3 Tema

| Tema | Nombre | Archivo | dataColors | Fondo | Primer plano | Fuentes |
|---|---|---|---|---|---|---|
| base | CY24SU10 | SharedResources/BaseThemes/CY24SU10.json | #118DFF, #12239E, #E66C37, #6B007B, #E044A7, #744EC2, #D9B300, #D64550, #197278, #1AAB40, #15C6F4, #4092FF | #FFFFFF | #252423 | DIN, Segoe UI, Segoe UI Semibold |
| personalizado | Custom | RegisteredResources/Custom4159595302994621.json | #1A73E8, #8943A7, #AE0A33, #028AB0, #E06806, #C9A9D7, #DA8EA1, #8BC9DB | — | — | — |

## 13.4 Metadatos del proyecto

| Elemento | Valor |
|---|---|
| Archivo .pbip | GC - Usados.pbip |
| Modelo referenciado por el reporte | ../GC - Usados.SemanticModel |
| Versión PBIR | 4.0 |
| logicalId del reporte | b5d34e93-7305-4737-84b3-4c63efe1b336 |
| logicalId del modelo | 1a765aae-6741-49ca-ab7b-88cd6fb84601 |
| Página activa al abrir | 7969fdead720b5ad9044 · Análisis de Mercado - Finandina |

# 14. Reglas de negocio

La implementación remite al objeto que la contiene; el código está en las secciones 4, 6.1 y 11. Los filtros sin condición guardada no son reglas (siguen inventariados en 11.1).

| rule_id | Regla | Implementación (dónde) | Interpretación funcional | Certeza | Validación del dueño | Respuesta del dueño |
|---|---|---|---|---|---|---|
| RN01 | Filtro de carga en CustodioCompras | Paso 10 «Filas filtradas» (4): Table.SelectRows(#"Tipo cambiado", each [Inicio de Mes] >= #date(2025, 1, 1)) | Carga solo las filas de `CustodioCompras` con `Inicio de Mes` desde el 1 de enero de 2025. | Encontrado | No requerida | — |
| RN02 | Filtro de carga en entregas_totales | Paso 11 «Filas filtradas» (4): Table.SelectRows(#"Se expandió vw_UnidadDeNegocio (2)", each ([esultimamodificacion] = 1)) | Conserva solo las filas de `entregas_totales` con `esultimamodificacion` = 1; el motivo de negocio no está documentado (V-A04). | Encontrado | No requerida | — |
| RN03 | Filtro de carga en entregas_totales | Paso 13 «Filas filtradas1» (4): Table.SelectRows(#"Tipo cambiado", each [fechaentregacliente] >= #date(2025, 1, 1)) | Carga solo las entregas con `fechaentregacliente` desde el 1 de enero de 2025. | Encontrado | No requerida | — |
| RN04 | Filtro de carga en entregas_totales | Paso 21 «Filas filtradas2» (4): Table.SelectRows(#"Valor reemplazado1", each ([idempresas] <> 101)) | Excluye de `entregas_totales` las filas de la empresa con `idempresas` = 101. | Encontrado | No requerida | — |
| RN05 | Filtro de carga en FacturadosNoEntregadosVN_VO | Paso 5 «Filas filtradas» (4): Table.SelectRows(#"Tipo cambiado", each [FechaDeCorte] >= #date(2024, 1, 1)) | Carga solo los facturados no entregados con `FechaDeCorte` desde el 1 de enero de 2024. | Encontrado | No requerida | — |
| RN06 | Filtro de carga en FacturadosNoEntregadosVN_VO | Paso 21 «Filas filtradas1» (4): Table.SelectRows(#"Poner En Mayúsculas Cada Palabra1", each [Fecha nueva] <> null and [Fecha nueva] <> "") | Descarta las filas cuya `Fecha nueva` está vacía; las filas anexadas de «Consignados» no traen esa columna y pueden quedar fuera (H-A28). | Encontrado | No requerida | — |
| RN07 | Filtro de carga en Inventario VO | Paso 9 «Filas filtradas» (4): Table.SelectRows(#"Tipo cambiado1", each [Fecha] >= #date(2025, 1, 1)) | Carga solo las filas de `Inventario VO` con `Fecha` desde el 1 de enero de 2025. | Encontrado | No requerida | — |
| RN08 | Filtro de carga en Inventario VO | Paso 11 «Filas filtradas1» (4): Table.SelectRows(#"Columnas quitadas", each ([IdEmpresas] = 1) and ([CaseUnidadNegocio] = "Usados")) | Conserva solo las filas de `Inventario VO` con `IdEmpresas` = 1 y `CaseUnidadNegocio` = «Usados». | Encontrado | No requerida | — |
| RN09 | Filtro de carga en Inventario VO | Paso 12 «Filas filtradas2» (4): Table.SelectRows(#"Filas filtradas1", each Text.StartsWith([NombreCentro], "VO-")) | Conserva solo las filas de `Inventario VO` cuyo `NombreCentro` empieza por «VO-». | Encontrado | No requerida | — |
| RN10 | Filtro de carga en Inventarios_VN | Paso 9 «Filas filtradas» (4): Table.SelectRows(#"Tipo cambiado1", each [Fecha] >= #date(2025, 1, 1)) | Carga solo las filas de `Inventarios_VN` con `Fecha` desde el 1 de enero de 2025. | Encontrado | No requerida | — |
| RN11 | Filtro de carga en runt_final | Paso 5 «Filas filtradas» (4): Table.SelectRows(runt_final_Table, each [anio_mi] >= 2025) | Carga solo las matrículas de `runt_final` con `anio_mi` de 2025 en adelante. | Encontrado | No requerida | — |
| RN12 | Filtro de carga en spiga_Compras_SEL_StockVO | Paso 13 «Filas filtradas» (4): Table.SelectRows(#"Inicio del mes calculado", each [Inicio de mes] >= #date(2025, 1, 1)) | Carga solo las filas de `spiga_Compras_SEL_StockVO` con `Inicio de mes` desde el 1 de enero de 2025. | Encontrado | No requerida | — |
| RN13 | Filtro de carga en Stock_VO | Paso 22 «Filas filtradas» (4): Table.SelectRows(#"Valor reemplazado", each [DescripcionEstadoCompra] <> "Reservado") | Excluye de `Stock_VO` las filas con `DescripcionEstadoCompra` = «Reservado». | Encontrado | No requerida | — |
| RN14 | Filtro de carga en Stock_VO | Paso 23 «Filas filtradas1» (4): Table.SelectRows(#"Filas filtradas", each [Ano_Periodo] >= 2025) | Carga solo las filas de `Stock_VO` con `Ano_Periodo` de 2025 en adelante. | Encontrado | No requerida | — |
| RN15 | Filtro de carga en Terceros | Paso 6 «Filas filtradas» (4): Table.SelectRows(#"Texto recortado", each [NifCif] <> null and [NifCif] <> "") | Descarta de `Terceros` las filas con `NifCif` vacío. | Encontrado | No requerida | — |
| RN16 | Filtro de carga en Terceros | Paso 12 «Filas filtradas2» (4): Table.SelectRows(#"Duplicados quitados", each ([NifCif] <> "00000000")) | Excluye de `Terceros` el `NifCif` «00000000». | Encontrado | No requerida | — |
| RN17 | Filtro de carga en VO | Paso 5 «Filas filtradas» (4): Table.SelectRows(#"Valor reemplazado", each [MODELO] >= 2006) | Carga solo los traspasos de `VO` con `MODELO` (año del modelo) de 2006 en adelante. | Encontrado | No requerida | — |
| RN18 | Filtro de carga en VO | Paso 6 «Filas filtradas1» (4): Table.SelectRows(     #"Filas filtradas",     each not List.Contains(         {"BUS", "BUSETA", "CAMION", "MICROBUS", "TRACTOCAMION", "VOLQU | Excluye de `VO` ciertas clases de vehículo (lista en 4.15: BUS, BUSETA, CAMION, MICROBUS, TRACTOCAMION, VOLQU… ). | Encontrado | No requerida | — |
| RN19 | Filtro de carga en Consignados (consulta compartida de FacturadosNoEntregadosVN_VO) | Paso 5 «Filas filtradas» (4): Table.SelectRows(#"Columnas con nombre cambiado", each ([Descripcion] = "Consignacion")) | De la tabla escrita a mano «Consignados» conserva solo las filas con `Descripcion` = «Consignacion» (3.3). | Encontrado | No requerida | — |
| RN20 | Filtro de carga en 2025 (consulta compartida de VO) | Paso 2 «Filas filtradas» (4): Table.SelectRows(Origen, each Text.Contains([Name], "Finandina")) | Elige, por su nombre, los archivos del sitio de SharePoint cuyo nombre contiene «Finandina», antes de abrirlos; no filtra filas de la hoja. | Encontrado | No requerida | — |
| RN21 | Filtro de carga en 2026 (consulta compartida de VO) | Paso 2 «Filas filtradas» (4): Table.SelectRows(Origen, each Text.Contains([Name], "Finandina")) | Elige, por su nombre, los archivos del sitio de SharePoint cuyo nombre contiene «Finandina», antes de abrirlos; no filtra filas de la hoja. | Encontrado | No requerida | — |
| RN22 | Columna calculada Día | Calendario[Día] (6.1) | Número del día del mes de `Calendario[Fecha]`. | Inferido | Pendiente de validación | — |
| RN23 | Columna calculada Día habil | Calendario[Día habil] (6.1) | Número del día de la semana (lunes = 1 … domingo = 7), `WEEKDAY(fecha, 2)`; el nombre «habil» no indica si el día es hábil. Estado de uso: sin uso interno identificado. | Inferido | Pendiente de validación | — |
| RN24 | Columna calculada Mes | Calendario[Mes] (6.1) | Número del mes (1 a 12). | Inferido | Pendiente de validación | — |
| RN25 | Columna calculada Mes nombre | Calendario[Mes nombre] (6.1) | Nombre del mes en español según su número. | Inferido | Pendiente de validación | — |
| RN26 | Columna calculada Año | Calendario[Año] (6.1) | Año de la fecha. | Inferido | Pendiente de validación | — |
| RN27 | Columna calculada Día Semana | Calendario[Día Semana] (6.1) | Nombre del día de la semana, con inicial mayúscula. | Inferido | Pendiente de validación | — |
| RN28 | Columna calculada # Día Semana | Calendario[# Día Semana] (6.1) | Número del día de la semana (lunes = 1). Estado de uso: uso técnico. | Inferido | Pendiente de validación | — |
| RN29 | Columna calculada # Día - Día Semana | Calendario[# Día - Día Semana] (6.1) | Texto «día del mes - nombre del día». | Inferido | Pendiente de validación | — |
| RN30 | Columna calculada Llave | CustodioCompras[Llave] (6.1) | Texto «fecha de Inicio de Mes\|Nuevos\|marca\|gama\|centro\|N/A\|N/A\|N/A» que enlaza la tabla con `LinkTable`; fija el tipo en «Nuevos». `LinkTable` no la incluye en su unión (línea comentada, 3.5). Estado de uso: uso técnico. | Inferido | Pendiente de validación | — |
| RN31 | Columna calculada Llave | entregas_totales[Llave] (6.1) | Texto «fecha de entrega al cliente\|tipo\|marca\|gama\|centro\|combustible\|N/A\|N/A» que enlaza con `LinkTable`; el tipo viene de la columna `tipo` de la fuente. Estado de uso: uso técnico. | Inferido | Pendiente de validación | — |
| RN32 | Columna calculada Genero | entregas_totales[Genero] (6.1) | Busca el género del cliente en `Terceros` por NIT, luego por nombre y luego por `PkTerceros`; devuelve H, M o F, y «N/A» si no lo encuentra. Estado de uso: sin uso interno identificado. | Inferido | Pendiente de validación | — |
| RN33 | Columna calculada Llave Tercero | entregas_totales[Llave Tercero] (6.1) | Texto «NIT\|nombre del tercero»; identifica al cliente en `Tercero` y en `[#_Clientes]`. | Inferido | Pendiente de validación | — |
| RN34 | Columna calculada Rango Valor | entregas_totales[Rango Valor] (6.1) | Valor absoluto de `valor` dividido entre 20.000.000 y redondeado al entero más cercano (no truncado). Ver H05. | Inferido | Pendiente de validación | — |
| RN35 | Columna calculada Rango Valor # | entregas_totales[Rango Valor #] (6.1) | Etiqueta de rango de precio («Menos de 20'000.000», «Entre … y …», «Más de 200'000.000») armada desde `Rango Valor`. Ver H05. | Inferido | Pendiente de validación | — |
| RN36 | Columna calculada Orden Rango Valor | entregas_totales[Orden Rango Valor] (6.1) | Número de 0 a 10 que ordena las etiquetas de `Rango Valor #`. Estado de uso: uso técnico. | Inferido | Pendiente de validación | — |
| RN37 | Columna calculada Tipo F | entregas_totales[Tipo F] (6.1) | «Nuevos» si `tipo` es Nuevos; «Usados» si es Usados y la unidad de negocio es USADOS; «Demo» si es Usados de otra unidad de negocio. Estado de uso: sin uso interno identificado. | Inferido | Pendiente de validación | — |
| RN38 | Columna calculada Tipo_de_Compra | entregas_totales[Tipo_de_Compra] (6.1) | Busca la placa en `license_plates_view` y trae `tipo_de_compra`; «N/A» si no hay placa o no coincide. | Inferido | Pendiente de validación | — |
| RN39 | Columna calculada Standar | entregas_totales[Standar] (6.1) | Busca la placa en `buybags_view` y trae `standard`; queda vacío si no hay placa. Estado de uso: sin uso interno identificado. | Inferido | Pendiente de validación | — |
| RN40 | Columna calculada Llave | FacturadosNoEntregadosVN_VO[Llave] (6.1) | Texto «fecha nueva\|tipo\|marca\|gama\|centro\|N/A\|N/A\|N/A» que enlaza con `LinkTable`. Estado de uso: uso técnico. | Inferido | Pendiente de validación | — |
| RN41 | Columna calculada Tipo | FacturadosNoEntregadosVN_VO[Tipo] (6.1) | «Nuevos» si `tabla` es VN; «Usados» en cualquier otro caso, incluidas las filas anexadas de «Consignados», cuya `tabla` queda vacía (H-A28). | Inferido | Pendiente de validación | — |
| RN42 | Columna calculada vin Consignación | FacturadosNoEntregadosVN_VO[vin Consignación] (6.1) | VIN solo de las filas de consignación (cuando `Si y No Consignación` empieza por «Consi» o el tipo de compra empieza por «Consigna»); vacío en las demás (H-A02). | Inferido | Pendiente de validación | — |
| RN43 | Columna calculada Si y No Consignación | FacturadosNoEntregadosVN_VO[Si y No Consignación] (6.1) | «Consignación» si el tipo de compra empieza por «Consignaci» o «Fuera», o si `ID centro nuevo` es 1234; «Inventario Propio» en los demás casos. | Inferido | Pendiente de validación | — |
| RN44 | Columna calculada ID centro nuevo | FacturadosNoEntregadosVN_VO[ID centro nuevo] (6.1) | Código de centro que se reemplaza por «1234» cuando el tipo de compra empieza por «Fuera» o «Consignación Fuera», o cuando el centro es 63. | Inferido | Pendiente de validación | — |
| RN45 | Columna calculada Genero | FacturadosNoEntregadosVN_VO[Genero] (6.1) | Busca el género en `Terceros` por NIT y, si no, por nombre combinado; «N/A» si no lo encuentra. | Inferido | Pendiente de validación | — |
| RN46 | Columna calculada Llave Tercero | FacturadosNoEntregadosVN_VO[Llave Tercero] (6.1) | Texto «NIT\|nombre\|género». Su relación con `Tercero[Llave]` está inactiva (5.2) y el formato tiene tres partes, mientras que el de `entregas_totales` tiene dos. Estado de uso: uso técnico. | Inferido | Pendiente de validación | — |
| RN47 | Columna calculada Llave | Inventario VO[Llave] (6.1) | Texto «fecha\|Usados\|marca\|gama\|ubicación\|N/A\|N/A\|N/A»; fija el tipo en «Usados». Estado de uso: uso técnico. | Inferido | Pendiente de validación | — |
| RN48 | Columna calculada Dias2 | Inventario VO[Dias2] (6.1) | Días entre `FechaFactura` y `FechaDeCorte`; arma etiquetas de rango que no devuelve (devuelve el número de días). Ver H04. | Inferido | Pendiente de validación | — |
| RN49 | Columna calculada rangos nuevos | Inventario VO[rangos nuevos] (6.1) | Etiqueta de rango de antigüedad en inventario («Tipo A (<30 Días)» … «Tipo D») calculada desde `Dias2`. Estado de uso: sin uso interno identificado. | Inferido | Pendiente de validación | — |
| RN50 | Columna calculada Llave | Inventarios_VN[Llave] (6.1) | Texto «fecha\|Nuevos\|marca\|gama\|centro\|N/A\|N/A\|N/A»; fija el tipo en «Nuevos». Estado de uso: uso técnico. | Inferido | Pendiente de validación | — |
| RN51 | Columna calculada Dias2 | Inventarios_VN[Dias2] (6.1) | Días entre `FechaFactura` y `FechaDeCorte`; arma etiquetas de rango que no devuelve (devuelve el número de días). Ver H04. | Inferido | Pendiente de validación | — |
| RN52 | Columna calculada Centro | Inventarios_VN[Centro] (6.1) | Nombre del centro buscado en `vw_UnidadDeNegocio (2)` por empresa, centro y marca (con `EC-M` = «SI»); si el centro es «Minorista» toma el centro de la empresa; en otro caso usa `NombreCentro`. | Inferido | Pendiente de validación | — |
| RN53 | Columna calculada Fecha | LinkTable[Fecha] (6.1) | Fecha tomada del texto de `Llave` antes del primer «\|». | Inferido | Pendiente de validación | — |
| RN54 | Columna calculada P1 | LinkTable[P1] (6.1) | Posición del primer «\|» de `Llave` (auxiliar para separar el texto). | Inferido | Pendiente de validación | — |
| RN55 | Columna calculada T | LinkTable[T] (6.1) | Largo del texto de `Llave` (auxiliar). | Inferido | Pendiente de validación | — |
| RN56 | Columna calculada P2 | LinkTable[P2] (6.1) | Posición del siguiente «\|» de `Llave` (auxiliar). | Inferido | Pendiente de validación | — |
| RN57 | Columna calculada Tipo | LinkTable[Tipo] (6.1) | Segundo segmento de `Llave`: «Nuevos» o «Usados» (RN108). | Inferido | Pendiente de validación | — |
| RN58 | Columna calculada Marca | LinkTable[Marca] (6.1) | Tercer segmento de `Llave`; «BYD Autos» se muestra como «BYD». | Inferido | Pendiente de validación | — |
| RN59 | Columna calculada Marca VO | LinkTable[Marca VO] (6.1) | Marca de la tabla `VO` que contiene o está contenida en la marca de la llave; «OTRAS» si ninguna coincide. Estado de uso: sin uso interno identificado. | Inferido | Pendiente de validación | — |
| RN60 | Columna calculada P3 | LinkTable[P3] (6.1) | Posición del siguiente «\|» de `Llave` (auxiliar). | Inferido | Pendiente de validación | — |
| RN61 | Columna calculada Gama | LinkTable[Gama] (6.1) | Cuarto segmento de `Llave`. | Inferido | Pendiente de validación | — |
| RN62 | Columna calculada P4 | LinkTable[P4] (6.1) | Posición del siguiente «\|» de `Llave` (auxiliar). | Inferido | Pendiente de validación | — |
| RN63 | Columna calculada Centro | LinkTable[Centro] (6.1) | Quinto segmento de `Llave`. | Inferido | Pendiente de validación | — |
| RN64 | Columna calculada Departamentos | LinkTable[Departamentos] (6.1) | Departamento deducido de palabras que aparecen en el nombre del centro (por ejemplo, «CALI» da «Valle del Cauca»). | Inferido | Pendiente de validación | — |
| RN65 | Columna calculada Región | LinkTable[Región] (6.1) | Región del país (por ejemplo, «Amazonía») según `Departamento Final`. | Inferido | Pendiente de validación | — |
| RN66 | Columna calculada P5 | LinkTable[P5] (6.1) | Posición del siguiente «\|» de `Llave` (auxiliar). | Inferido | Pendiente de validación | — |
| RN67 | Columna calculada Combustible | LinkTable[Combustible] (6.1) | Sexto segmento de `Llave`. | Inferido | Pendiente de validación | — |
| RN68 | Columna calculada P6 | LinkTable[P6] (6.1) | Posición del siguiente «\|» de `Llave` (auxiliar). | Inferido | Pendiente de validación | — |
| RN69 | Columna calculada P7 | LinkTable[P7] (6.1) | Posición del siguiente «\|» de `Llave` (auxiliar). | Inferido | Pendiente de validación | — |
| RN70 | Columna calculada Segmento | LinkTable[Segmento] (6.1) | Séptimo segmento de `Llave`. | Inferido | Pendiente de validación | — |
| RN71 | Columna calculada Departamento | LinkTable[Departamento] (6.1) | Último segmento de `Llave`. | Inferido | Pendiente de validación | — |
| RN72 | Columna calculada Marca Final | LinkTable[Marca Final] (6.1) | Marca con nombres unificados (por ejemplo, «Citroën» da «Citroen» y «Dongfeng» da «Dong Feng»). | Inferido | Pendiente de validación | — |
| RN73 | Columna calculada Departamento Final | LinkTable[Departamento Final] (6.1) | Departamento con tildes corregidas (por ejemplo, «Bogota D.C.» da «Bogotá D.C.»); si el departamento es «N/A», usa el deducido del centro. | Inferido | Pendiente de validación | — |
| RN74 | Columna calculada Combustible Final | LinkTable[Combustible Final] (6.1) | Combustible normalizado en categorías (por ejemplo, «BIODIESEL» da «Biodiésel»). | Inferido | Pendiente de validación | — |
| RN75 | Columna calculada Tecnología | LinkTable[Tecnología] (6.1) | Tecnología del vehículo («Sin información» u otras categorías) según el texto del combustible. | Inferido | Pendiente de validación | — |
| RN76 | Columna calculada País | LinkTable[País] (6.1) | Texto «departamento final, Colombia». | Inferido | Pendiente de validación | — |
| RN77 | Columna calculada Gama Final | LinkTable[Gama Final] (6.1) | Copia de `Gama` sin cambios. | Inferido | Pendiente de validación | — |
| RN78 | Columna calculada Llave | runt_final[Llave] (6.1) | Texto «fecha\|Nuevos\|marca\|N/A\|N/A\|combustible\|segmento\|departamento»; fija el tipo en «Nuevos». Estado de uso: uso técnico. | Inferido | Pendiente de validación | — |
| RN79 | Columna calculada LlaveUsados | runt_final[LlaveUsados] (6.1) | Texto «fecha\|Usados\|marca\|línea consolidada\|N/A». Estado de uso: sin uso interno identificado. | Inferido | Pendiente de validación | — |
| RN80 | Columna calculada Llave Runt | runt_final[Llave Runt] (6.1) | Texto «fecha\|Nuevos\|MARCA». Estado de uso: sin uso interno identificado. | Inferido | Pendiente de validación | — |
| RN81 | Columna calculada Llave | spiga_Compras_SEL_StockVO[Llave] (6.1) | Texto «fecha de corte\|Usados\|marca\|gama\|centro\|N/A\|N/A\|N/A»; fija el tipo en «Usados». `LinkTable` no la incluye en su unión (línea comentada, 3.5). Estado de uso: uso técnico. | Inferido | Pendiente de validación | — |
| RN82 | Columna calculada P1 | Tercero[P1] (6.1) | Posición del «\|» de `Llave` (auxiliar). | Inferido | Pendiente de validación | — |
| RN83 | Columna calculada T | Tercero[T] (6.1) | Largo del texto de `Llave` (auxiliar). | Inferido | Pendiente de validación | — |
| RN84 | Columna calculada Sexo | Tercero[Sexo] (6.1) | Género (H, M o F) buscado en `Terceros` por NIT, por nombre o por `PkTerceros`; «N/A» si no lo encuentra. | Inferido | Pendiente de validación | — |
| RN85 | Columna calculada Genero | Tercero[Genero] (6.1) | «Hombre» si `Sexo` es H, «Mujer» si es M o F, y «N/A» en los demás casos. | Inferido | Pendiente de validación | — |
| RN86 | Columna calculada Entregas | Tercero[Entregas] (6.1) | Suma de `entregas_totales[cantidad]` del cliente. | Inferido | Pendiente de validación | — |
| RN87 | Columna calculada Recurrencia | Tercero[Recurrencia] (6.1) | Categoría según las entregas del cliente: sin recurrencia (1), poco recurrente (2–3), recurrente (4–5), muy recurrente (más de 5) o «N/A». | Inferido | Pendiente de validación | — |
| RN88 | Columna calculada Orden Recurrencia | Tercero[Orden Recurrencia] (6.1) | Letra de la «a» a la «e» que ordena `Recurrencia`. Estado de uso: uso técnico. | Inferido | Pendiente de validación | — |
| RN89 | Columna calculada Días Entre Visitas | Tercero[Días Entre Visitas] (6.1) | Días entre la primera y la última entrega del cliente; vacío si tiene una sola entrega. | Inferido | Pendiente de validación | — |
| RN90 | Columna calculada Promedio Días | Tercero[Promedio Días] (6.1) | `Días Entre Visitas` dividido entre `Visitas`. | Inferido | Pendiente de validación | — |
| RN91 | Columna calculada Nit | Tercero[Nit] (6.1) | Parte de `Llave` antes del «\|». | Inferido | Pendiente de validación | — |
| RN92 | Columna calculada Tercero | Tercero[Tercero] (6.1) | Parte de `Llave` después del «\|». | Inferido | Pendiente de validación | — |
| RN93 | Columna calculada Última Visita a Hoy | Tercero[Última Visita a Hoy] (6.1) | Meses entre la última entrega al cliente y la fecha de hoy. | Inferido | Pendiente de validación | — |
| RN94 | Columna calculada Visitas | Tercero[Visitas] (6.1) | Cantidad de fechas de entrega distintas del cliente. | Inferido | Pendiente de validación | — |
| RN95 | Columna calculada Clases | Tercero[Clases] (6.1) | Clase del tercero (`FkTerceroClases`) buscada en `Terceros` por NIT, nombre o `PkTerceros`; «N/A» si no la encuentra. | Inferido | Pendiente de validación | — |
| RN96 | Columna calculada Tipo Tercero | Tercero[Tipo Tercero] (6.1) | «Empresa» si `Clases` es 2, «Persona» si es 1; en otro caso, el valor de `Clases`. | Inferido | Pendiente de validación | — |
| RN97 | Columna calculada Sexo | Terceros[Sexo] (6.1) | «Hombre» si `Genero` es H, «Mujer» si es M y «N/A» en los demás; a diferencia de `Tercero[Genero]`, no reconoce F. Estado de uso: sin uso interno identificado. | Inferido | Pendiente de validación | — |
| RN98 | Columna calculada Llave | VO[Llave] (6.1) | Texto «fecha\|Usados\|marca\|línea\|N/A\|combustible\|segmento\|departamento»; fija el tipo en «Usados». Estado de uso: uso técnico. | Inferido | Pendiente de validación | — |
| RN99 | Columna calculada EC-M | vw_UnidadDeNegocio (2)[EC-M] (6.1) | «SI» si empresa, centro y marca coinciden con `ECS` o si el centro es 137; «NO» en los demás casos. | Inferido | Pendiente de validación | — |
| RN100 | Filtro de página en Análisis de Mercado - Finandina A | 27b4a276de5d81a7b29a: LinkTable[Tipo] IN (Usados) (11.1) | La página solo muestra registros con `LinkTable[Tipo]` = «Usados». | Encontrado | No requerida | — |
| RN101 | Filtro de página en Clientes C | 37415640117c56a324aa: LinkTable[Tipo] IN (Usados) (11.1) | La página solo muestra registros con `LinkTable[Tipo]` = «Usados». | Encontrado | No requerida | — |
| RN102 | Filtro de página en Clientes | 27b4a276de5d81a7b29a: LinkTable[Tipo] IN (Usados) (11.1) | La página solo muestra registros con `LinkTable[Tipo]` = «Usados». | Encontrado | No requerida | — |
| RN103 | Filtro de página en Análisis de Mercado - Finandina | 27b4a276de5d81a7b29a: LinkTable[Tipo] IN (Usados) (11.1) | La página solo muestra registros con `LinkTable[Tipo]` = «Usados». | Encontrado | No requerida | — |
| RN104 | Filtro de página en Entregas/Inventario B | 37415640117c56a324aa: LinkTable[Tipo] IN (Usados) (11.1) | La página solo muestra registros con `LinkTable[Tipo]` = «Usados». | Encontrado | No requerida | — |
| RN105 | Filtro de página en General - Finandina | 27b4a276de5d81a7b29a: LinkTable[Tipo] IN (Usados) (11.1) | La página solo muestra registros con `LinkTable[Tipo]` = «Usados». | Encontrado | No requerida | — |
| RN106 | Filtro de página en Entregas/Inventario | 27b4a276de5d81a7b29a: LinkTable[Tipo] IN (Usados) (11.1) | La página solo muestra registros con `LinkTable[Tipo]` = «Usados». | Encontrado | No requerida | — |
| RN107 | Regla de conjunto: universo «Usados» por página | RN100, RN101, RN102, RN103, RN104, RN105, RN106 (filtros de página, 11.1) | Siete páginas filtran `LinkTable[Tipo]` = «Usados»: Análisis de Mercado - Finandina (y su copia A), Entregas/Inventario (y su copia B), Clientes (y su copia C) y General - Finandina. Las dos páginas Comparativa no llevan filtro de página; cada tarjeta fija su tipo (Usados o Nuevos) en su propio filtro. | Inferido | Pendiente de validación | — |
| RN108 | Regla de conjunto: el tipo viaja dentro de la llave | RN30, RN31, RN40, RN41, RN47, RN50, RN78, RN81, RN98 (llaves), RN57 (`LinkTable[Tipo]`) | El tipo (Nuevos o Usados) es el segundo segmento de cada llave: `VO`, `Inventario VO` y `spiga_Compras_SEL_StockVO` lo fijan en «Usados»; `Inventarios_VN`, `CustodioCompras` y `runt_final` en «Nuevos»; `entregas_totales` lo trae de la fuente y `FacturadosNoEntregadosVN_VO` lo deduce de `tabla`. Con él los filtros de página reparten entregas, inventario, traspasos y matrículas entre Usados y Nuevos. | Inferido | Pendiente de validación | — |
| RN109 | Regla de conjunto: tablas escritas a mano | Tabla `Tipo` y consulta `Consignados` (3.3); RN19, RN06 | `Tipo` lista los dos valores Nuevos y Usados y no tiene relaciones. `Consignados` aporta cantidades mensuales por centro de vehículos en consignación (con fechas hasta el 01/10/2024) que se anexan a `FacturadosNoEntregadosVN_VO`; el filtro RN06 puede dejarlas fuera (H-A28). | Inferido | Pendiente de validación | — |

# 15. Dependencias

- Medidas más referenciadas por otras medidas: [#_Traspasos] (17), [#_Entregas] (13), [Fecha Max Actual] (11).
- Tablas sin relaciones con otras tablas: _Medidas, buybags_view, license_plates_view, Terceros, Tipo, vw_UnidadDeNegocio (2).

```text
Athena (DSN Athena_ODBC2): entregas_totales, buybags_view, license_plates_view, runt_final → tablas del mismo nombre → [#_Entregas], [#_Matrículas] → páginas Entregas/Inventario, Comparativa
SQL Server USCVMCPSCB-10\PSCNOMINABD3 (pscservice_db, PSCService_DB; el SQL lee también DBMLC_0190) → FacturadosNoEntregadosVN_VO, Terceros → [#_FacturadosNoEntregados], Tercero[Genero]/[Clases] (H-A20, H-A23)
Flujos de datos de Power BI (área de trabajo b2ee365d…, flujos b8a56a41… y b6a86eb7…) → CustodioCompras, Inventario VO, Inventarios_VN, spiga_Compras_SEL_StockVO, Stock_VO, vw_UnidadDeNegocio (2) → [#_Inventario…], [#_InventarioDías] → tarjetas Inventario Total y Días (prom) en Inventario (H-A24, H-A29)
SharePoint casatoro2/BellpiData (Finandina.xlsx, hojas BD2 y BD3) → consultas 2025 y 2026 → VO → [#_Traspasos] → páginas Análisis de Mercado y General - Finandina (V-A05)
Tablas escritas a mano: Tipo y Consignados (anexada a FacturadosNoEntregadosVN_VO, H-A28)
Todas las tablas de hechos (excepto CustodioCompras y spiga_Compras_SEL_StockVO, comentadas en la unión) → Llave → LinkTable → Calendario → medidas de la tabla _Medidas → visuales → 9 páginas (4 visibles y 5 ocultas; V01)
Tercero (calculada desde entregas_totales) → Recurrencia, Promedio Días → tarjetas de la página Clientes
Conexión desactivada: runt_final contra Redshift (3.5, H-A25)
```

# 16. Hallazgos, vacíos y puntos de revisión

Tabla maestra única (R45): hallazgos, riesgos, observaciones y vacíos de información, una fila por asunto. Las filas `H-A*` y `V-A*` las genera el script; la IA revisa certeza, prioridad e impacto y agrega las de negocio (`H01`, `V01`…). No se repite un asunto que ya cubre otra fila: se ajusta esa fila. La columna «Punto de revisión» no usa verbos de cambio (R47).

| ID | Tipo | Categoría | Descripción concreta | Página y objeto | page_id | visual_id / object_id (con nombre) | bookmark_id / estado | Evidencia exacta | Certeza | Objetos afectados y dependencias | Impacto | Prioridad | Punto de revisión | Validación requerida | Estado | Respuesta del dueño |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H-A01 | Riesgo | Referencias | El bookmark «2 Inventario» (Entregas/Inventario) aplica su estado a toda la página e incluye visuales que no existen en el PBIP: muestra `23ad1023ec7833c1c616`. La vista que guardó el bookmark contaba con un visual que ya no está. | Entregas/Inventario | dce4b60237b79978e8a5 | 23ad1023ec7833c1c616 | deba4b1455a6051a7dd8 · 2 Inventario | bookmark.json (12.2, fila «Se aplica (toda la página)») | Encontrado | Botones que lo invocan: 61e78b375d9ee51d0684 · Inventario | La vista del bookmark puede no ser la que se diseñó | Media | Validar visualmente en Power BI el bookmark «2 Inventario» y confirmar con el dueño qué mostraba el visual que falta. | Sí | Pendiente de validación | — |
| H-A02 | Hallazgo | Métrica | La columna calculada `FacturadosNoEntregadosVN_VO[vin Consignación]` devuelve vacío (BLANK) fuera de una condición: `var _1 = IF(LEFT(FacturadosNoEntregadosVN_VO[DescripcionCompraTipos],8)="Consigna",FacturadosNoEntregadosVN_VO[vin],BLANK()) RETURN IF(LEFT(FacturadosNoEntregadosVN_VO[Si y No Consignación],5)="Consi",FacturadosNoEntregadosVN_VO[vin],_1)`. La usan [#_FacturadosNoEntregados] (la cuenta con DISTINCTCOUNTNOBLANK), así que esas cifras cubren solo las filas que cumplen la condición. Tarjetas que las muestran: «Facturados No Entregados» en Entregas/Inventario, Entregas/Inventario B ([#_FacturadosNoEntregados]); «Inventario / Entregas Totales» en Entregas/Inventario, Entregas/Inventario B ([#_InventarioMes], a través de [#_Entregas + #_FacturadosNoEntregados], [#_FacturadosNoEntregados]); «Sugerido Ventas» en Entregas/Inventario, Entregas/Inventario B ([#_SugeridoVentas], a través de [#_FacturadosNoEntregados]). Sus títulos no dicen ese alcance. | Entregas/Inventario, Entregas/Inventario B | 7d10678b1286f2e06dcc, dce4b60237b79978e8a5 | 3d77e2df17c5c68b7d14 · Facturados No Entregados; 82d0f4427e9b3b681154 · Facturados No Entregados; 4401819402a2af950ac2 · Sugerido Ventas; 9c918b1267702569032e · Sugerido Ventas; 6d7b63417e1945151b62 · Inventario / Entregas Totales; ea05e880a0a6eec623ee · Inventario / Entregas Totales | — | Columna FacturadosNoEntregadosVN_VO[vin Consignación] (6.1) y medidas de la sección 7 | Encontrado | Medidas [#_FacturadosNoEntregados] y las tarjetas citadas | Quien lee la tarjeta puede entender un total cuando es una parte | Media | Confirmar con el dueño si las cifras que usan `FacturadosNoEntregadosVN_VO[vin Consignación]` deben cubrir solo las filas de esa condición y si los títulos de sus tarjetas lo reflejan. | Sí | Pendiente de validación | — |
| H-A03 | Riesgo | Referencias | El botón «Precio» navega a la página 9630eb975328dbb52d75, que no existe. | Comparativa | 142283710a501749aa2c | 3cb9cebd7034286e9985 · Precio | 144d811ea58423002412 · 4 Precio | visualLink en visual.json (12.4) | Encontrado | Bookmark asociado: 144d811ea58423002412 · 4 Precio | Botón sin destino | Media | Validar visualmente en Power BI a dónde lleva el botón. | Sí | Pendiente de validación | — |
| H-A04 | Riesgo | Referencias | El botón «Inventario» navega a la página 9630eb975328dbb52d75, que no existe. | Comparativa | 142283710a501749aa2c | 43f074d8496e010ad9c6 · Inventario | 45ea6d648acb2d54db61 · 2 Gamas | visualLink en visual.json (12.4) | Encontrado | Bookmark asociado: 45ea6d648acb2d54db61 · 2 Gamas | Botón sin destino | Media | Validar visualmente en Power BI a dónde lleva el botón. | Sí | Pendiente de validación | — |
| H-A05 | Riesgo | Referencias | El botón «Días» navega a la página 9630eb975328dbb52d75, que no existe. | Comparativa | 142283710a501749aa2c | 53b8efb0ec6bcb976b06 · Días | e5682202079bb0233033 · 4 Días | visualLink en visual.json (12.4) | Encontrado | Bookmark asociado: e5682202079bb0233033 · 4 Días | Botón sin destino | Media | Validar visualmente en Power BI a dónde lleva el botón. | Sí | Pendiente de validación | — |
| H-A06 | Riesgo | Referencias | El botón «General» navega a la página 9630eb975328dbb52d75, que no existe. | Comparativa | 142283710a501749aa2c | 694ee495cee0300a1d79 · General | 53131a79c4a7b712011e · 3 General | visualLink en visual.json (12.4) | Encontrado | Bookmark asociado: 53131a79c4a7b712011e · 3 General | Botón sin destino | Media | Validar visualmente en Power BI a dónde lleva el botón. | Sí | Pendiente de validación | — |
| H-A07 | Riesgo | Referencias | El botón «Marca» navega a la página 9630eb975328dbb52d75, que no existe. | Comparativa | 142283710a501749aa2c | 9d81f1453b09e08c0366 · Marca | 7c2b895886a10db7b937 · 4 Marca | visualLink en visual.json (12.4) | Encontrado | Bookmark asociado: 7c2b895886a10db7b937 · 4 Marca | Botón sin destino | Media | Validar visualmente en Power BI a dónde lleva el botón. | Sí | Pendiente de validación | — |
| H-A08 | Riesgo | Referencias | El botón «Tendencia» navega a la página 9630eb975328dbb52d75, que no existe. | Comparativa | 142283710a501749aa2c | eac651da13ae507b8926 · Tendencia | b72f24a1960a8c488121 · 4 Tendencia | visualLink en visual.json (12.4) | Encontrado | Bookmark asociado: b72f24a1960a8c488121 · 4 Tendencia | Botón sin destino | Media | Validar visualmente en Power BI a dónde lleva el botón. | Sí | Pendiente de validación | — |
| H-A09 | Riesgo | Referencias | El botón «Gamas» navega a la página 9630eb975328dbb52d75, que no existe. | Comparativa | 142283710a501749aa2c | fd54952bc00d075de45e · Gamas | 45ea6d648acb2d54db61 · 2 Gamas | visualLink en visual.json (12.4) | Encontrado | Bookmark asociado: 45ea6d648acb2d54db61 · 2 Gamas | Botón sin destino | Media | Validar visualmente en Power BI a dónde lleva el botón. | Sí | Pendiente de validación | — |
| H-A10 | Riesgo | Referencias | El botón «Detalle» navega a la página 9630eb975328dbb52d75, que no existe. | Clientes | 3095349bcb0e2043a100 | 3b8e47223c907629b807 · Detalle | 59de3c14ad0004a64ab1 · 3 Detalle | visualLink en visual.json (12.4) | Encontrado | Bookmark asociado: 59de3c14ad0004a64ab1 · 3 Detalle | Botón sin destino | Media | Validar visualmente en Power BI a dónde lleva el botón. | Sí | Pendiente de validación | — |
| H-A11 | Riesgo | Referencias | El botón «Inventario» navega a la página 9630eb975328dbb52d75, que no existe. | Clientes | 3095349bcb0e2043a100 | 7bf7d3b5b05a550ce3a4 · Inventario | 45ea6d648acb2d54db61 · 2 Gamas | visualLink en visual.json (12.4) | Encontrado | Bookmark asociado: 45ea6d648acb2d54db61 · 2 Gamas | Botón sin destino | Media | Validar visualmente en Power BI a dónde lleva el botón. | Sí | Pendiente de validación | — |
| H-A12 | Riesgo | Referencias | El botón «Gamas» navega a la página 9630eb975328dbb52d75, que no existe. | Clientes | 3095349bcb0e2043a100 | b0ab326766b14c79844b · Gamas | 45ea6d648acb2d54db61 · 2 Gamas | visualLink en visual.json (12.4) | Encontrado | Bookmark asociado: 45ea6d648acb2d54db61 · 2 Gamas | Botón sin destino | Media | Validar visualmente en Power BI a dónde lleva el botón. | Sí | Pendiente de validación | — |
| H-A13 | Riesgo | Referencias | El botón «General» navega a la página 9630eb975328dbb52d75, que no existe. | Clientes | 3095349bcb0e2043a100 | f5ecf56f97a068555988 · General | 53131a79c4a7b712011e · 3 General | visualLink en visual.json (12.4) | Encontrado | Bookmark asociado: 53131a79c4a7b712011e · 3 General | Botón sin destino | Media | Validar visualmente en Power BI a dónde lleva el botón. | Sí | Pendiente de validación | — |
| H-A14 | Riesgo | Referencias | El botón «Tendencia» navega a la página 9630eb975328dbb52d75, que no existe. | Análisis de Mercado - Finandina | 7969fdead720b5ad9044 | 3c8d2fa392847015338c · Tendencia | 5e0e330a919ea5c48a9b · 1 Tendencia | visualLink en visual.json (12.4) | Encontrado | Bookmark asociado: 5e0e330a919ea5c48a9b · 1 Tendencia | Botón sin destino | Media | Validar visualmente en Power BI a dónde lleva el botón. | Sí | Pendiente de validación | — |
| H-A15 | Riesgo | Referencias | El botón «Días» navega a la página 9630eb975328dbb52d75, que no existe. | Análisis de Mercado - Finandina | 7969fdead720b5ad9044 | a3cdf1f28a9d62664545 · Días | 917490ea77ed208ee67d · 1 Días | visualLink en visual.json (12.4) | Encontrado | Bookmark asociado: 917490ea77ed208ee67d · 1 Días | Botón sin destino | Media | Validar visualmente en Power BI a dónde lleva el botón. | Sí | Pendiente de validación | — |
| H-A16 | Riesgo | Referencias | El botón «Inventario» navega a la página 9630eb975328dbb52d75, que no existe. | Entregas/Inventario | dce4b60237b79978e8a5 | 61e78b375d9ee51d0684 · Inventario | deba4b1455a6051a7dd8 · 2 Inventario | visualLink en visual.json (12.4) | Encontrado | Bookmark asociado: deba4b1455a6051a7dd8 · 2 Inventario | Botón sin destino | Media | Validar visualmente en Power BI a dónde lleva el botón. | Sí | Pendiente de validación | — |
| H-A17 | Riesgo | Referencias | El botón «Inventario» navega a la página 9630eb975328dbb52d75, que no existe. | Entregas/Inventario | dce4b60237b79978e8a5 | 624dc02ea8b5c3c08ed2 · Inventario | 45ea6d648acb2d54db61 · 2 Gamas | visualLink en visual.json (12.4) | Encontrado | Bookmark asociado: 45ea6d648acb2d54db61 · 2 Gamas | Botón sin destino | Media | Validar visualmente en Power BI a dónde lleva el botón. | Sí | Pendiente de validación | — |
| H-A18 | Riesgo | Referencias | El botón «Gamas» navega a la página 9630eb975328dbb52d75, que no existe. | Entregas/Inventario | dce4b60237b79978e8a5 | adc3d1586cc664704968 · Gamas | 45ea6d648acb2d54db61 · 2 Gamas | visualLink en visual.json (12.4) | Encontrado | Bookmark asociado: 45ea6d648acb2d54db61 · 2 Gamas | Botón sin destino | Media | Validar visualmente en Power BI a dónde lleva el botón. | Sí | Pendiente de validación | — |
| H-A19 | Observación | Seguridad | El rol «Todo» no tiene reglas RLS. | Modelo | — | Todo | — | GC - Usados.SemanticModel/definition/roles/Todo.tmdl | Encontrado | Todas las tablas | Acceso total a las filas | Baja | Confirmar con el dueño si corresponde seguridad por filas. | Sí | Pendiente de validación | — |
| H-A20 | Vacío | Fuentes | La consulta SQL de «FacturadosNoEntregadosVN_VO» (Servidor `USCVMCPSCB-10\PSCNOMINABD3` · base `pscservice_db`) lee tablas que no están en el catálogo de Athena: `pscservice_db.dbo.spiga_FacturadosNoEntregadosVO` — posible equivalente en Athena, por nombre: `spiga.spiga_facturadosnoentregadosvo` (19 de 27 columnas del tablero coinciden), `spiga_dbmlc.spiga_facturadosnoentregadosvo` (19 de 27 columnas del tablero coinciden), `stage.spiga_facturadosnoentregadosvo` (19 de 27 columnas del tablero coinciden); `DBMLC_0190.dbo.Empresas` (otra base del mismo servidor) — posible equivalente en Athena, por nombre: `spiga_dbmlc.empresas` (1 de 27 columnas del tablero coinciden), `stage.empresas` (1 de 27 columnas del tablero coinciden); `PSCService_DB.dbo.spiga_VehiculosEntregados` — posible equivalente en Athena, por nombre: `spiga.spiga_vehiculosentregados` (6 de 27 columnas del tablero coinciden), `spiga_dbmlc.spiga_vehiculosentregados` (6 de 27 columnas del tablero coinciden), `stage.spiga_vehiculosentregados` (6 de 27 columnas del tablero coinciden), `spiga_materialized_data.vehiculos_entregados` (5 de 27 columnas del tablero coinciden); `pscservice_db.dbo.spiga_FacturadosNoEntregadosVN` — posible equivalente en Athena, por nombre: `spiga.spiga_facturadosnoentregadosvn` (19 de 27 columnas del tablero coinciden), `spiga_dbmlc.spiga_facturadosnoentregadosvn` (19 de 27 columnas del tablero coinciden), `stage.spiga_facturadosnoentregadosvn` (19 de 27 columnas del tablero coinciden). Las columnas que vienen de ellas no se pudieron comparar con su estructura real. | Modelo | — | FacturadosNoEntregadosVN_VO | — | Sección 3.2 y SQL de la sección 4 | Encontrado | Columnas de FacturadosNoEntregadosVN_VO (6.1) | No se sabe si el tablero trae esas columnas con su tipo real | Media | Confirmar con el dueño si esas tablas ya están migradas a Athena y con qué nombre. | Sí | Pendiente de validación | — |
| H-A21 | Observación | Fuentes | 1 columna(s) que el tablero carga de `alaris_db.purchase_transfer_view` no están en el catálogo de Athena: tipo_de_compra. | Modelo | — | 4ed5a8f5-e0e2-44ca-a8d6-8e2484a4fcf7 · license_plates_view[tipo_de_compra] | — | Sección 3.2 | Encontrado | — | Bajo: puede ser un catálogo desactualizado | Baja | Confirmar con el dueño si esas columnas siguen existiendo en la base. | Sí | Pendiente de validación | — |
| H-A22 | Riesgo | Fuentes | 1 columna(s) de `runt.runt_final` tienen en el tablero un tipo distinto al de la base: cantidad (string en la base, int64 en el tablero: texto → número). | Modelo | — | 899c74fe-2311-4236-9804-56b66d493ee2 · runt_final[Cantidad] | — | Sección 3.2 y pasos de cambio de tipo (4) | Encontrado | Visuales y medidas que usan esas columnas (6.1) | Un valor con letras, guiones o ceros a la izquierda se pierde o hace fallar la actualización | Media | Confirmar con el dueño si esas columnas siempre traen valores compatibles con el tipo del tablero. | Sí | Pendiente de validación | — |
| H-A23 | Vacío | Fuentes | La consulta SQL de «Terceros» (Servidor `USCVMCPSCB-10\PSCNOMINABD3` · base `PSCService_DB`) lee tablas que no están en el catálogo de Athena: `PSCService_DB.dbo.spiga_terceros` — posible equivalente en Athena, por nombre: `spiga.spiga_terceros` (3 de 7 columnas del tablero coinciden), `spiga_dbmlc.spiga_terceros` (3 de 7 columnas del tablero coinciden), `stage.spiga_terceros` (3 de 7 columnas del tablero coinciden); `PSCService_DB.dbo.spiga_tercerosCorreos` — posible equivalente en Athena, por nombre: `spiga.spiga_terceroscorreos` (0 de 7 columnas del tablero coinciden), `spiga_dbmlc.spiga_terceroscorreos` (0 de 7 columnas del tablero coinciden), `stage.spiga_terceroscorreos` (0 de 7 columnas del tablero coinciden). Las columnas que vienen de ellas no se pudieron comparar con su estructura real. | Modelo | — | Terceros | — | Sección 3.2 y SQL de la sección 4 | Encontrado | Columnas de Terceros (6.1) | No se sabe si el tablero trae esas columnas con su tipo real | Media | Confirmar con el dueño si esas tablas ya están migradas a Athena y con qué nombre. | Sí | Pendiente de validación | — |
| H-A24 | Vacío | Fuentes | 6 tabla(s) vienen de flujos de datos de Power BI, que el catálogo de Athena no incluye; su estructura real no se pudo comparar: «CustodioCompras» (entidad `Custodio`: posible equivalente en Athena, por nombre: `bi_materialized_data.custodio` (19 de 21 columnas del tablero coinciden)); «Inventario VO» (entidad `Inventario_VO`: posible equivalente en Athena, por nombre: `bi_materialized_data.inventario_vo` (24 de 26 columnas del tablero coinciden), `spiga.spiga_inventariovo` (17 de 26 columnas del tablero coinciden), `spiga_dbmlc.spiga_inventariovo` (17 de 26 columnas del tablero coinciden), `stage.spiga_inventariovo` (17 de 26 columnas del tablero coinciden)); «Inventarios_VN» (entidad `Inventarios_VN`: posible equivalente en Athena, por nombre: `bi_materialized_data.inventarios_vn` (21 de 22 columnas del tablero coinciden)); «spiga_Compras_SEL_StockVO» (entidad `Stock_VO`: posible equivalente en Athena, por nombre: `bi_materialized_data.stock_vo` (18 de 22 columnas del tablero coinciden)); «Stock_VO» (entidad `Stock_VO`: posible equivalente en Athena, por nombre: `bi_materialized_data.stock_vo` (11 de 15 columnas del tablero coinciden)); «vw_UnidadDeNegocio (2)» (entidad `vw_UnidadDeNegocio`: posible equivalente en Athena, por nombre: `spiga_dbmlc.vw_unidaddenegocio` (9 de 23 columnas del tablero coinciden), `spiga_materialized_data.vw_unidaddenegocio` (9 de 23 columnas del tablero coinciden), `stage.vw_unidaddenegocio` (9 de 23 columnas del tablero coinciden)). | Modelo | — | CustodioCompras, Inventario VO, Inventarios_VN, spiga_Compras_SEL_StockVO, Stock_VO, vw_UnidadDeNegocio (2) | — | Secciones 3.1 y 3.2 | Encontrado | Columnas de esas tablas (6.1) | No se sabe si el tablero trae todas las columnas ni con su tipo real | Media | Confirmar con el dueño de qué base alimenta cada flujo de datos y si ya existe en Athena. | Sí | Pendiente de validación | — |
| H-A25 | Observación | Fuentes | 1 conexión(es) desactivada(s) con código comentado: «runt_final» (AmazonRedshift.Database · Servidor `nebula-ds-redshift-cluster01.ci4nlgkja79o.us-west-2.redshift.amazonaws.com` · base `runt`). No es la fuente activa de la tabla, pero queda en el PBIP como referencia. | Modelo | — | F61 · runt_final | — | Secciones 3.1 y 3.5 | Encontrado | Ninguno en el tablero | Bajo: no cambia los datos mostrados | Baja | Confirmar con el dueño si esa conexión sigue siendo una fuente de respaldo o es historia. | Sí | Pendiente de validación | — |
| H-A26 | Observación | Modelo | 17 bloque(s) de código desactivado (comentado) en 15 objeto(s): LinkTable (tabla calculada) (2), Tercero (tabla calculada) (1), Tercero[Días Entre Visitas] (1), Tercero[Entregas] (1), Tercero[Orden Recurrencia] (1), Tercero[Recurrencia] (1), Tercero[Última Visita a Hoy] (1), [#_Clientes] (1), [#_Entregas] (1), [#_InventarioDisponible] (2), [#_Matrículas] (1), [#_Precio] (1), [#_Recurrencia] (1), [#_Traspasos] (1), entregas_totales (1). Son filtros, uniones o cálculos que no se ejecutan; el detalle está en 3.5. | Modelo | — | LinkTable (tabla calculada); Tercero (tabla calculada); Tercero[Días Entre Visitas]; Tercero[Entregas]; Tercero[Orden Recurrencia]; Tercero[Recurrencia]; Tercero[Última Visita a Hoy]; [#_Clientes]; [#_Entregas]; [#_InventarioDisponible]; [#_Matrículas]; [#_Precio]; [#_Recurrencia]; [#_Traspasos]; entregas_totales | — | Sección 3.5 | Encontrado | Los objetos listados | Bajo: no cambia los datos mostrados; puede confundir a quien lea el código | Baja | Confirmar con el dueño si ese código desactivado se conserva como referencia. | Sí | Pendiente de validación | — |
| H-A27 | Observación | Fuentes | 5 consulta(s) compartida(s) de `expressions.tmdl` no las carga ninguna tabla: `Terceros Colombia` (Servidor `USCVMCPSCB-10\PSCNOMINABD3` · base `PSCService_DB`); `Terceros Perú` (Servidor `USCVMCPSCB-10\PSCNOMINABD3` · base `PSCService_DB`); `spiga_InventarioVO` (Área de trabajo `b2ee365d-2f16-431d-a22b-a3d39f915104` · flujo de datos `b8a56a41-261b-47ff-8085-1fc406ba92de` · entidad `Inventario_VO`); `spiga_FacturadosNoEntregadosVO` (Servidor `USCVMCPSCB-10\PSCNOMINABD3` · base `PSCService_DB` · tabla `dbo.spiga_FacturadosNoEntregadosVO`); `2024` (Sitio `https://casatoro2.sharepoint.com/sites/BellpiData/` · archivo `Finandina.xlsx` · hoja `BD1`). Conservan su conexión en el PBIP aunque el tablero no las use. | Modelo | — | Terceros Colombia, Terceros Perú, spiga_InventarioVO, spiga_FacturadosNoEntregadosVO, 2024 | — | Secciones 3.1, 4 y 17.2 | Encontrado | Ninguno en el tablero | Bajo: no cambian los datos mostrados | Baja | Confirmar con el dueño si esas consultas siguen vigentes. | Sí | Pendiente de validación | — |
| H-A28 | Riesgo | Fuentes | «FacturadosNoEntregadosVN_VO» anexa las filas de «Consignados» (paso 8 «Consulta anexada», 4.5). Nombres que solo cambian en mayúsculas: «Consignados» trae `Tabla` y «FacturadosNoEntregadosVN_VO» usa `tabla`. Power Query distingue mayúsculas al anexar: quedan como columnas distintas y, en las filas anexadas, `tabla` vale vacío. Esas filas no traen columnas que usan los pasos siguientes, así que en ellas valen vacío: paso 11 «Columna duplicada2» usa `FechaVenta` para crear `FechaDeCorte - Copia`; paso 14 «Columna condicional agregada» usa `tabla`, `FechaVenta` para crear `Personalizado`. Después, paso 21 «Filas filtradas1» filtra por `Fecha nueva` y descarta los vacíos: puede dejar fuera todas las filas anexadas. Columnas del modelo que solo traen las filas anexadas: `Cantidad` (la usa #_FacturadosNoEntregados); `Tabla 2` (sin uso interno identificado). | Modelo | — | FacturadosNoEntregadosVN_VO; Consignados | — | Pasos de 4.5 y de 4.17; contenido en 3.3 | Inferido | Medidas #_FacturadosNoEntregados y sus tarjetas (10) | Las medidas que suman columnas de las filas anexadas pueden mostrar vacío o menos de lo esperado; no se ejecutó el modelo | Alta | Verificar en Power BI Desktop si «FacturadosNoEntregadosVN_VO» tiene filas de «Consignados» y confirmar con el dueño qué deben aportar a las medidas | Sí | Pendiente de validación | — |
| H-A29 | Observación | Fuentes | 2 tablas leen la misma fuente (PowerPlatform.Dataflows · Área de trabajo `b2ee365d-2f16-431d-a22b-a3d39f915104` · flujo de datos `b8a56a41-261b-47ff-8085-1fc406ba92de` · entidad `Stock_VO`): «spiga_Compras_SEL_StockVO», «Stock_VO». Cada una la transforma con sus propios pasos (sección 4). | Modelo | — | spiga_Compras_SEL_StockVO, Stock_VO | — | Sección 3.1 y pasos de la sección 4 | Encontrado | spiga_Compras_SEL_StockVO, Stock_VO | Bajo: dos versiones del mismo dato pueden dar cifras distintas | Baja | Confirmar con el dueño para qué sirve cada tabla que lee la misma fuente. | Sí | Pendiente de validación | — |
| H-A30 | Observación | Datos | 8 tabla(s) cargan columnas con posible dato personal (por el nombre): «buybags_view»: `plate`; «entregas_totales»: `cedulavendedor` (sin uso), `nombrevendedor` (sin uso), `nit`, `nombretercero`, `placa`, `correo` (sin uso), `telefono` (sin uso), `nombrevendedorhomologado` (sin uso), `emailvendedor` (sin uso); «FacturadosNoEntregadosVN_VO»: `NifCifPrincipal`, `NombreTerceroPrincipal`, `NifCifVendedor` (sin uso), `NombreVendedor` (sin uso); «Inventario VO»: `Matricula` (sin uso); «license_plates_view»: `placa`; «runt_final»: `NIT LEASING` (sin uso); «spiga_Compras_SEL_StockVO»: `Matricula` (sin uso); «Terceros»: `NifCif`, `Nombres`, `Genero`, `Email_Corporativo` (sin uso). 12 de ellas no tienen uso interno identificado. | Modelo | — | buybags_view, entregas_totales, FacturadosNoEntregadosVN_VO, Inventario VO, license_plates_view, runt_final, spiga_Compras_SEL_StockVO, Terceros | — | Sección 3.2 (posible dato personal) y Matriz A (6.1) | Encontrado | Columnas listadas | El modelo guarda datos personales; los que no se usan no aportan al tablero | Media | Confirmar con el dueño qué datos personales necesita el tablero. | Sí | Pendiente de validación | — |
| H-A31 | Observación | Datos | En «Stock_VO» la columna `NombreMarca` se quita (paso 17 «Columnas quitadas1») y luego `CaseUnidadNegocio` toma ese nombre (paso 18 «Columnas con nombre cambiado2»): `Stock_VO[NombreMarca]` contiene lo que era `CaseUnidadNegocio`, no lo que su nombre sugiere. | Modelo | — | Stock_VO[NombreMarca] | — | Pasos de la sección 4.12 | Encontrado | Columna Stock_VO[NombreMarca] (6.1) | Quien lea la columna puede tomarla por otro dato | Baja | Confirmar con el dueño qué representa `Stock_VO[NombreMarca]`. | Sí | Pendiente de validación | — |
| H-A32 | Riesgo | Modelo | La tabla «Stock_VO» no aparece en visuales, filtros ni medidas, pero sus relaciones conectan «FacturadosNoEntregadosVN_VO», «spiga_Compras_SEL_StockVO» y al menos una filtra en ambos sentidos: un filtro sobre una de ellas puede llegar a las otras a través de esta tabla. | Modelo | — | 20cdfefb-01ad-48b7-bbd5-8c3817ab5276 · Stock_VO[FechaDeCorte] → LocalDateTable_8ca04138-3e89-48ea-a942-22f3410aeb84[Date] (oneDirection); AutoDetected_99f68a6c-26fb-4779-a67a-245696357c2f · FacturadosNoEntregadosVN_VO[VIN] → Stock_VO[VIN] (oneDirection); AutoDetected_a49ab0e4-2a86-4c18-a432-b88dd85b04ea · spiga_Compras_SEL_StockVO[vin] → Stock_VO[VIN] (bothDirections) | — | relationships.tmdl (5.2) y Matriz A (6.1) | Encontrado | Tablas FacturadosNoEntregadosVN_VO, spiga_Compras_SEL_StockVO y las tarjetas que las usan | Las cifras de esas tablas pueden depender de esta tabla; quitarla o cambiarla puede cambiar resultados | Media | Confirmar con el dueño para qué está «Stock_VO» y si el filtro entre FacturadosNoEntregadosVN_VO, spiga_Compras_SEL_StockVO es intencional. | Sí | Pendiente de validación | — |
| V-A01 | Vacío | Gobierno | No se conoce: Frecuencia y proceso de actualización. | BI | — | — | — | El PBIP no guarda la programación de refresco | Desconocido | — | Vigencia del dato | Media | Confirmar con el dueño. | Sí (loana@nebula.com.co) | Pendiente de validación | — |
| V-A02 | Vacío | Gobierno | No se conoce: Ambiente y workspace de publicación. | BI | — | — | — | Sin evidencia en el PBIP | Desconocido | — | Dónde se consume | Media | Confirmar con el dueño. | Sí (loana@nebula.com.co) | Pendiente de validación | — |
| V-A03 | Vacío | Gobierno | No se conoce: Propietario de cada fuente de la sección 3. | BI | — | — | — | No está en el PBIP | Desconocido | — | Gobierno del dato | Media | Confirmar con el dueño. | Sí (loana@nebula.com.co) | Pendiente de validación | — |
| V-A04 | Vacío | Datos | No se conoce el motivo de negocio de 22 filtro(s) de carga (reglas «Filtro de carga» de la sección 14): «CustodioCompras» paso 10 «Filas filtradas»; «entregas_totales» paso 11 «Filas filtradas»; «entregas_totales» paso 13 «Filas filtradas1»; «entregas_totales» paso 21 «Filas filtradas2»; «FacturadosNoEntregadosVN_VO» paso 5 «Filas filtradas»; «FacturadosNoEntregadosVN_VO» paso 21 «Filas filtradas1»; «Inventario VO» paso 9 «Filas filtradas»; «Inventario VO» paso 11 «Filas filtradas1»; «Inventario VO» paso 12 «Filas filtradas2»; «Inventarios_VN» paso 9 «Filas filtradas»; «runt_final» paso 5 «Filas filtradas»; «spiga_Compras_SEL_StockVO» paso 13 «Filas filtradas»; «Stock_VO» paso 22 «Filas filtradas»; «Stock_VO» paso 23 «Filas filtradas1»; «Terceros» paso 6 «Filas filtradas»; «Terceros» paso 12 «Filas filtradas2»; «VO» paso 5 «Filas filtradas»; «VO» paso 6 «Filas filtradas1»; «Consignados» paso 5 «Filas filtradas»; «2025» paso 2 «Filas filtradas»; «2026» paso 2 «Filas filtradas»; «FacturadosNoEntregadosVN_VO» condiciones WHERE de su consulta SQL (sección 4). El PBIP dice qué filas quedan fuera, no por qué. | Modelo | — | — | — | Pasos «Filtro de filas» de la sección 4 | Desconocido | Filas que llegan a cada tabla y todas sus cifras | Si un filtro no es el esperado, las cifras cubren otro universo | Media | Confirmar con el dueño el motivo de cada filtro de carga y si define el universo esperado. | Sí (loana@nebula.com.co) | Pendiente de validación | — |
| V-A05 | Vacío | Gobierno | No se conoce quién genera y actualiza estos archivos o tablas escritas a mano, ni cada cuánto: «Tipo» (tabla escrita a mano, 2 filas, 3.3); «Consignados» (tabla escrita a mano, 176 filas, con fechas hasta el 01/10/2024, 3.3); «2025» (Sitio `https://casatoro2.sharepoint.com/sites/BellpiData/` · archivo `Finandina.xlsx` · hoja `BD2`); «2026» (Sitio `https://casatoro2.sharepoint.com/sites/BellpiData/` · archivo `Finandina.xlsx` · hoja `BD3`). No vienen de una base: su contenido depende de una persona o de un proceso fuera del tablero. | Modelo | — | — | — | Secciones 3.1 y 3.3 | Desconocido | Tablas que los cargan y sus cifras | Datos desactualizados o incompletos sin aviso | Media | Confirmar con el dueño quién mantiene cada archivo o tabla escrita a mano y cada cuánto se actualiza. | Sí (loana@nebula.com.co) | Pendiente de validación | — |
| H01 | Hallazgo | Métrica | La tarjeta «Variación Año» usa dos cálculos distintos: `[#_TraspasosAñoVS]` compara `[#_TraspasosAñoActual]` con `[#_TraspasosAñoAnterior]`. `[#_TraspasosAñoActual]` suma los traspasos con `YEAR(fecha) <= año de la fecha más reciente` (todos los años hasta el actual), mientras que `[#_TraspasosAñoAnterior]` suma solo el año anterior. En General - Finandina hay además otras dos tarjetas con el mismo título que calculan `[#_TraspasosMesActualVSMesAñoAnterior]` (mes actual contra el mismo mes del año anterior). | Análisis de Mercado - Finandina A, Análisis de Mercado - Finandina, General - Finandina | 0ccb8fde81311cc47ce7, 7969fdead720b5ad9044, bfa9c0bd4af4d1694b26 | 9a980073797450f114a7 · Variación Año; dbb610e2dcc2449909a7 · Variación Año; 6d21414b82feef926b2e · Variación Año; 0e269e0fc9a0c6d59d58 · Variación Año; f923058cc2de5189398a · Variación Año | — | Sección 7: `#_TraspasosAñoActual`, `#_TraspasosAñoAnterior`, `#_TraspasosAñoVS`, `#_TraspasosMesActualVSMesAñoAnterior` | Encontrado | Medidas `#_TraspasosAñoVS` y `#_TraspasosAñoActual`; tarjetas citadas | Quien lee «Variación Año» puede creer que compara un año contra otro cuando el año actual suma también los años anteriores; el mismo título significa dos comparaciones distintas | Alta | Confirmar con el dueño qué debe comparar cada tarjeta «Variación Año» (año contra año o mes contra el mismo mes del año anterior) y si el año actual debe incluir los años anteriores. | Sí | Pendiente de validación | — |
| H02 | Riesgo | Métrica | Las tarjetas de participación (`[%_ Mercado Nacional]`) dividen las entregas entre traspasos más matrículas. En las llaves, `VO` lleva el tipo «Usados» y `runt_final` el tipo «Nuevos». Por eso, con el filtro de tarjeta Tipo = Usados el denominador sería solo traspasos, con Tipo = Nuevos solo matrículas, y la tarjeta sin filtro de tipo suma ambos. | Comparativa, Comparativa D | 142283710a501749aa2c, 4e9f4a91a6156f3ae9cb | 6c331eeb20ce7db15b92 · Participación Mercado Nacional; 9941bfc3470c625a70a0 · Participación Usados; afd7d198c22496003b02 · Participación Nuevos; 36f07fec2e8a57e2d792 · Participación Mercado Nacional; 4837f824708567cc4a1c · Participación Usados; d6d5ddf82cb799ae1656 · Participación Nuevos | — | Secciones 7, 11.1 y 6.1 (llaves) | Inferido | Medidas `#_Entregas`, `#_Traspasos`, `#_Matrículas` y `#_ Mercado Nacional` | Una participación calculada contra un denominador distinto en cada tarjeta puede leerse como comparable cuando no lo es | Media | Confirmar con el dueño qué universo debe tener el denominador de cada tarjeta de participación. | Sí | Pendiente de validación | — |
| H03 | Hallazgo | Métrica | La tarjeta «Días (prom) en Inventario» muestra `[#_InventarioDías]`, que suma el promedio de `Inventario VO[Dias2]` y el promedio de `Inventarios_VN[Dias2]`. Es la suma de dos promedios, no el promedio de todos los vehículos en inventario. | Entregas/Inventario B, Entregas/Inventario | 7d10678b1286f2e06dcc, dce4b60237b79978e8a5 | 7071fdb23cbed57b0202 · Días (prom) en Inventario; 592e747308100dd8113c · Días (prom) en Inventario | — | Sección 7: `#_InventarioDías` | Encontrado | Columnas `Dias2` de `Inventario VO` e `Inventarios_VN` | Si ambas tablas tienen datos en el filtro, el valor sería mayor que cualquier promedio real | Media | Confirmar con el dueño cómo debe calcularse el promedio de días en inventario cuando hay vehículos nuevos y usados. | Sí | Pendiente de validación | — |
| H04 | Observación | Métrica | Las columnas calculadas `Dias2` arman etiquetas de rango de antigüedad («Tipo A(<30 Días)»…) en una variable que no devuelven: devuelven el número de días entre `FechaFactura` y `FechaDeCorte`. Las etiquetas repetidas dentro de la expresión se escriben «Tipo B(150 Días)» y «Tipo D(>120 Días <150 Días)», y `Inventario VO[rangos nuevos]` arma otras etiquetas desde `Dias2`. | Modelo | — | a42e9276-082b-4ad1-9c8d-8a594fe8457f · Inventario VO[Dias2]; 8c2b4cf2-2c98-44b7-a8cc-e13f01582994 · Inventarios_VN[Dias2]; 970f7378-9bcc-4784-888e-972baa250d18 · Inventario VO[rangos nuevos] | — | Expresiones de columnas calculadas (6.1) | Encontrado | Medida `#_InventarioDías` (usa `Dias2`); `rangos nuevos` no tiene uso interno identificado | El nombre y las etiquetas sugieren rangos, pero el valor es un número de días | Baja | Confirmar con el dueño si `Dias2` debe mostrar días o rango de antigüedad y si `rangos nuevos` se sigue necesitando. | Sí | Pendiente de validación | — |
| H05 | Riesgo | Métrica | `entregas_totales[Rango Valor]` redondea al entero más cercano el valor dividido entre 20.000.000, y `Rango Valor #` rotula cada entero como un rango que empieza en ese múltiplo: por ejemplo, 1 se rotula «Entre 20'000.000 y 40'000.000», pero con el redondeo incluye valores desde 10.000.000 hasta menos de 30.000.000; 0 se rotula «Menos de 20'000.000» e incluye hasta menos de 10.000.000. | Comparativa, Comparativa D | 142283710a501749aa2c, 4e9f4a91a6156f3ae9cb | ae77a43bca80cc69d09a · Entregas por Precio de venta Vehículos; cad46274a8c3b7d14fb5 · Entregas por Precio de venta Vehículos | — | Expresiones de `Rango Valor` y `Rango Valor #` (6.1) | Inferido | Segmentación «Rango» y gráfico «Entregas por Precio de venta Vehículos» | Una entrega puede aparecer en un rango de precio que no corresponde a su etiqueta | Media | Confirmar con el dueño si los rangos de precio deben empezar en cada múltiplo de 20 millones o centrarse en él. | Sí | Pendiente de validación | — |
| V01 | Vacío | Reporte | Cinco páginas están ocultas: Análisis de Mercado - Finandina A, Entregas/Inventario B, Clientes C y Comparativa D tienen el nombre y un número de visuales parecidos a los de una página visible, con otro tamaño de lienzo (1300×1200 o 1300×1500); General - Finandina muestra tarjetas de traspasos y no tiene página visible con ese nombre. No se sabe para qué se conservan ni quién las consulta. | Análisis de Mercado - Finandina A, Entregas/Inventario B, Clientes C, Comparativa D, General - Finandina | 0ccb8fde81311cc47ce7, 7d10678b1286f2e06dcc, 0fb25469bde0887f2205, 4e9f4a91a6156f3ae9cb, bfa9c0bd4af4d1694b26 | — | — | Sección 8 | Desconocido | Un cambio a una página visible tendría que revisarse también en las ocultas | Un cambio aplicado solo a una de las copias deja cifras distintas entre páginas | Media | Confirmar con el dueño para qué se usa cada página oculta. | Sí | Pendiente de validación | — |

# 17. Limitaciones y control para DLC posteriores

## 17.1 Limitaciones

1. Censo estructural: no se ejecutó el modelo ni se vieron datos; un binding correcto no garantiza el valor mostrado.
2. La base de datos no se consultó: su estructura real sale del catálogo de Athena (3.2), que es una copia y puede estar desactualizada; el uso de columnas fuera del PBIP no es verificable.
3. El efecto en ejecución de bookmarks y botones requiere validación visual en Power BI Desktop.
4. Literales de más de 300 caracteres en M se omiten en el código de la sección 4; el contenido de las tablas embebidas se muestra en 3.3.
5. El censo describe solo la versión analizada del PBIP; los cambios respecto a versiones anteriores están en «[BI] - cambios.md» (R52).

Sin limitaciones adicionales.

## 17.2 Candidatas a depuración

Objetos con estado `Sin uso interno identificado` o `Referencia rota`. Su detalle está en la sección de origen; aquí solo lo que necesita el DLC de depuración. Aprobación de todas: **Pendiente; el CENSO no autoriza eliminar** (R27). Los objetos `En uso` y `Uso técnico` se consideran protegidos. Los formatos huérfanos no son candidatos: su visual funciona.

Riesgo y pruebas por defecto según el tipo de objeto (la IA puede precisarlos en la columna «Nota» de cada fila):

| Tipo | Riesgo por defecto | Pruebas sugeridas |
|---|---|---|
| Columna | Medio: puede tener uso fuera del PBIP (fuente, otros reportes) | Confirmar con el dueño y con la fuente; comparar totales de visuales antes y después |
| Columna calculada | Bajo: sin consumidores en el PBIP | Comparar visuales y medidas antes y después |
| Consulta compartida | Bajo: ninguna tabla la carga; su conexión se conserva solo en el PBIP | Actualizar el modelo completo y revisar que ninguna tabla dé error |
| Medida | Bajo: sin consumidores en el PBIP | Abrir todas las páginas y revisar errores |

| # | Tipo | Objeto | ID | Sección | Estado de uso | Nota |
|---:|---|---|---|---|---|---|
| 1 | Columna | _Medidas[Columna1] | 21dd5d4d-6183-4fd0-ac6b-d6922513216c | 6.1 | Sin uso interno identificado | — |
| 2 | Columna calculada | Calendario[Día habil] | b42b3fd8-983a-4585-8534-8cf6bc650c4c | 6.1 | Sin uso interno identificado | — |
| 3 | Columna | CustodioCompras[IdEmpresas] | a868af2a-d1cc-40db-bcd2-ecf853c56e8e | 6.1 | Sin uso interno identificado | — |
| 4 | Columna | CustodioCompras[IdSecciones] | 2c7f70af-ab4f-48ff-8e09-ca16b06d6448 | 6.1 | Sin uso interno identificado | — |
| 5 | Columna | CustodioCompras[nombreempresa] | 4706e413-0bfa-4669-9696-723251bd001b | 6.1 | Sin uso interno identificado | — |
| 6 | Columna | CustodioCompras[IdCentros] | ce07a232-68f5-4945-b8ea-32ee666b2672 | 6.1 | Sin uso interno identificado | — |
| 7 | Columna | CustodioCompras[IdMarcas] | a2b6aecf-bdfe-4dc5-a6b0-97b06c797898 | 6.1 | Sin uso interno identificado | — |
| 8 | Columna | CustodioCompras[IdGamas] | 336b9814-1d81-4d06-aa2e-ee98993d57a7 | 6.1 | Sin uso interno identificado | — |
| 9 | Columna | CustodioCompras[NombreModelo] | 04097a52-47ac-43a9-98a9-56f86a2e1d8b | 6.1 | Sin uso interno identificado | — |
| 10 | Columna | CustodioCompras[CodModelo] | b2ec93ec-a08c-4256-8110-bc0734d76448 | 6.1 | Sin uso interno identificado | — |
| 11 | Columna | CustodioCompras[PrecioCompra] | e031df29-5bf8-4a84-9bbb-14ad05d472b6 | 6.1 | Sin uso interno identificado | — |
| 12 | Columna | CustodioCompras[PrecioVenta] | 3db6dd72-bc1a-4891-b098-375f7cc49590 | 6.1 | Sin uso interno identificado | — |
| 13 | Columna | CustodioCompras[ConteoCustodio] | a25622ff-2246-49ab-a3d9-46defe973ac7 | 6.1 | Sin uso interno identificado | — |
| 14 | Columna | CustodioCompras[CaseUnidadNegocio] | de39268c-125f-4b39-8e76-5766b6ebaa74 | 6.1 | Sin uso interno identificado | — |
| 15 | Columna | entregas_totales[año] | d29c72d1-3e0f-4610-8607-bd2c5d558e11 | 6.1 | Sin uso interno identificado | — |
| 16 | Columna | entregas_totales[codigoempresa] | 37d2fecf-3f65-4869-884f-c242c3183909 | 6.1 | Sin uso interno identificado | — |
| 17 | Columna | entregas_totales[empresa] | e4d76129-8663-4158-89c9-6577fa0076bb | 6.1 | Sin uso interno identificado | — |
| 18 | Columna | entregas_totales[codigocentro] | ac249ecf-0b2c-497e-82cb-5e869b335b62 | 6.1 | Sin uso interno identificado | — |
| 19 | Columna | entregas_totales[codigoseccion] | a53fca1a-4721-4e84-b9be-e166b1e23583 | 6.1 | Sin uso interno identificado | — |
| 20 | Columna | entregas_totales[seccion] | c454a84b-5f38-4ec3-a085-4d79a7ab38c6 | 6.1 | Sin uso interno identificado | — |
| 21 | Columna | entregas_totales[codigomarca] | 603ebea8-d71b-4ee0-b0c8-ab94e2620a38 | 6.1 | Sin uso interno identificado | — |
| 22 | Columna | entregas_totales[codigogama] | 221cf880-3e51-4948-9442-078ae448132b | 6.1 | Sin uso interno identificado | — |
| 23 | Columna | entregas_totales[codigomodelo] | bfbe1afa-b0b2-4f6e-9a33-2fb32554d72c | 6.1 | Sin uso interno identificado | — |
| 24 | Columna | entregas_totales[añomodelo] | f93bc4e9-5025-4172-9d74-84d86b803c7f | 6.1 | Sin uso interno identificado | — |
| 25 | Columna | entregas_totales[modelo] | 3a838491-cb95-44fc-8e0e-7fe5a1dd2bdc | 6.1 | Sin uso interno identificado | — |
| 26 | Columna | entregas_totales[cedulavendedor] | 38d07781-f72e-466d-ae3a-0aaf3af00c93 | 6.1 | Sin uso interno identificado | — |
| 27 | Columna | entregas_totales[nombrevendedor] | 7799a641-85f2-4623-8aaf-45385d381029 | 6.1 | Sin uso interno identificado | — |
| 28 | Columna | entregas_totales[VIN] | 31e04e29-e580-4920-942f-a2b2373c6508 | 6.1 | Sin uso interno identificado | — |
| 29 | Columna | entregas_totales[entrega] | 1041b6d4-34c2-47fd-8e52-915768ef59a4 | 6.1 | Sin uso interno identificado | — |
| 30 | Columna | entregas_totales[procedencia] | e6ecd79b-21a7-4d60-8028-cc4fff7d2f36 | 6.1 | Sin uso interno identificado | — |
| 31 | Columna | entregas_totales[procedenciadetalle] | 540ffdcc-471c-43a5-a967-39229be5e119 | 6.1 | Sin uso interno identificado | — |
| 32 | Columna | entregas_totales[tipooportunidad] | bb837eca-430b-40ca-bfb4-f5b3bff1493f | 6.1 | Sin uso interno identificado | — |
| 33 | Columna | entregas_totales[correo] | 9ef73bef-f3ba-4d1c-abc2-1fce89a3e9c3 | 6.1 | Sin uso interno identificado | — |
| 34 | Columna | entregas_totales[telefono] | 8b38c7ea-81d0-472b-9a95-4f04298078dd | 6.1 | Sin uso interno identificado | — |
| 35 | Columna | entregas_totales[codunidadnegocio] | 58aeb12a-b9e6-4dd6-bc0e-b8f11ee20522 | 6.1 | Sin uso interno identificado | — |
| 36 | Columna | entregas_totales[tipocliente] | 4d8fbd39-4cfb-432a-9df4-987c84241731 | 6.1 | Sin uso interno identificado | — |
| 37 | Columna | entregas_totales[nombrevendedorhomologado] | b21428bb-a57d-4c05-b75b-8c306b911a73 | 6.1 | Sin uso interno identificado | — |
| 38 | Columna | entregas_totales[clase] | 1939faa8-a632-4370-9baa-c35e30cb7399 | 6.1 | Sin uso interno identificado | — |
| 39 | Columna | entregas_totales[color] | 4e70a09a-fbb9-46eb-a07a-737ee5bd5eda | 6.1 | Sin uso interno identificado | — |
| 40 | Columna | entregas_totales[emailvendedor] | a363a81f-cd09-4f01-bb9a-f659620bc7ab | 6.1 | Sin uso interno identificado | — |
| 41 | Columna | entregas_totales[tipoventa_vista] | d92f6457-3b65-4ade-99ef-2afb57e4fef8 | 6.1 | Sin uso interno identificado | — |
| 42 | Columna | entregas_totales[rowhash] | f8a0a5ba-29ef-4318-a6f4-8f641a8cb3ca | 6.1 | Sin uso interno identificado | — |
| 43 | Columna | entregas_totales[extractionid] | bd1c5f87-0668-4a92-9f8c-a2b49d61ba62 | 6.1 | Sin uso interno identificado | — |
| 44 | Columna | entregas_totales[vw_UnidadDeNegocio (2).NombreUnidadNegocio] | 3d814262-1ce9-40d2-b95f-542d5346c3cb | 6.1 | Sin uso interno identificado | — |
| 45 | Columna | entregas_totales[CaseUnidadNegocio] | c295b08c-d845-47f7-babd-37caa175cfe3 | 6.1 | Sin uso interno identificado | — |
| 46 | Columna calculada | entregas_totales[Genero] | 608e6b2d-7774-44a6-ae60-a669e2dda534 | 6.1 | Sin uso interno identificado | — |
| 47 | Columna calculada | entregas_totales[Tipo F] | 9a604c15-6e6d-4f47-85f9-0efc8fd20f6e | 6.1 | Sin uso interno identificado | — |
| 48 | Columna calculada | entregas_totales[Standar] | 326ca2ce-f9cf-4227-8f94-18338c79584a | 6.1 | Sin uso interno identificado | — |
| 49 | Columna | FacturadosNoEntregadosVN_VO[IdEmpresas] | e3a1bb91-ed32-47dc-b91f-de8f36346d21 | 6.1 | Sin uso interno identificado | — |
| 50 | Columna | FacturadosNoEntregadosVN_VO[NombreEmpresa] | d9244c9b-9b21-4f37-ba62-fd5d4da81249 | 6.1 | Sin uso interno identificado | — |
| 51 | Columna | FacturadosNoEntregadosVN_VO[IdGamas] | 409341d3-5748-431b-b9c4-a5ba38f5bc74 | 6.1 | Sin uso interno identificado | — |
| 52 | Columna | FacturadosNoEntregadosVN_VO[DescripcionCompraEstados] | 4d2fbb59-2246-4d25-903e-1755ae96e4f3 | 6.1 | Sin uso interno identificado | — |
| 53 | Columna | FacturadosNoEntregadosVN_VO[NifCifVendedor] | a52a9715-9ec2-4379-a27e-425b7ef4fc6a | 6.1 | Sin uso interno identificado | — |
| 54 | Columna | FacturadosNoEntregadosVN_VO[NombreVendedor] | 34b6bd7c-3921-46a9-a287-7247d81c1e55 | 6.1 | Sin uso interno identificado | — |
| 55 | Columna | FacturadosNoEntregadosVN_VO[CaseUnidadNegocio] | 8c99341f-2885-43c1-859a-af95fac299bf | 6.1 | Sin uso interno identificado | — |
| 56 | Columna | FacturadosNoEntregadosVN_VO[TotalVenta] | c69c8d5a-a6a7-419e-ae96-349026327751 | 6.1 | Sin uso interno identificado | — |
| 57 | Columna | FacturadosNoEntregadosVN_VO[NombreModelo] | 1a34f55f-2679-4e87-8a68-fb5206d1476b | 6.1 | Sin uso interno identificado | — |
| 58 | Columna | FacturadosNoEntregadosVN_VO[estadoentrega] | c0ee659a-e551-471b-a0a4-1cc73c4255df | 6.1 | Sin uso interno identificado | — |
| 59 | Columna | FacturadosNoEntregadosVN_VO[Omitir] | 4883536d-6553-492a-b952-66c478db34ed | 6.1 | Sin uso interno identificado | — |
| 60 | Columna | FacturadosNoEntregadosVN_VO[Tabla 2] | 3d11d317-1481-4edd-9848-4424a118ca9e | 6.1 | Sin uso interno identificado | — |
| 61 | Columna | Inventario VO[NombreEmpresa] | 4f80a6e4-fc1d-4db5-8069-8f84b72a2a80 | 6.1 | Sin uso interno identificado | — |
| 62 | Columna | Inventario VO[IdMarcas] | 8911bf65-1f25-4ca4-8da0-7702d3acf75a | 6.1 | Sin uso interno identificado | — |
| 63 | Columna | Inventario VO[IdGamas] | b32c5778-c66d-45e3-9f70-79a68605eca8 | 6.1 | Sin uso interno identificado | — |
| 64 | Columna | Inventario VO[Matricula] | 90f71794-1476-4638-a547-340f2ce42827 | 6.1 | Sin uso interno identificado | — |
| 65 | Columna | Inventario VO[NombreModelo] | e2794078-fd0b-4765-affb-652eb3c89d27 | 6.1 | Sin uso interno identificado | — |
| 66 | Columna | Inventario VO[Dias] | ab8af154-449c-4835-8ba6-604b88374aa9 | 6.1 | Sin uso interno identificado | — |
| 67 | Columna | Inventario VO[Edad] | 360f620a-5b3c-420f-b7f8-910a0e0e6ffe | 6.1 | Sin uso interno identificado | — |
| 68 | Columna calculada | Inventario VO[rangos nuevos] | 970f7378-9bcc-4784-888e-972baa250d18 | 6.1 | Sin uso interno identificado | — |
| 69 | Columna | Inventario VO[IdCentros] | 0dc40e37-3c62-4a13-b4ab-9572aab8b3ca | 6.1 | Sin uso interno identificado | — |
| 70 | Columna | Inventario VO[NombreCentro_UDN] | 8abb7d66-da40-4948-a3fd-33981a70f22c | 6.1 | Sin uso interno identificado | — |
| 71 | Columna | Inventario VO[CodCentro_UDN] | 77dc3f59-9946-4c1f-a321-7b1a3e112dfd | 6.1 | Sin uso interno identificado | — |
| 72 | Columna | Inventario VO[valorCompra] | d96fb1f8-a355-4cf1-9ee9-cd191850d7bb | 6.1 | Sin uso interno identificado | — |
| 73 | Columna | Inventarios_VN[NombreEmpresa] | c6a66edc-c502-45f1-a72a-d1ac3e346a45 | 6.1 | Sin uso interno identificado | — |
| 74 | Columna | Inventarios_VN[IdGamas] | 1175a5e1-edcf-4786-9ecd-e839718182ff | 6.1 | Sin uso interno identificado | — |
| 75 | Columna | Inventarios_VN[NombreModelo] | 6e1228b5-d48b-4c80-954a-7cfe6848bbe8 | 6.1 | Sin uso interno identificado | — |
| 76 | Columna | Inventarios_VN[UsoDestino] | ed19e6ec-6bb2-456e-8536-3c92c1906dfe | 6.1 | Sin uso interno identificado | — |
| 77 | Columna | Inventarios_VN[valorcompra] | d30d6e93-3897-441c-8a1a-96a58865a910 | 6.1 | Sin uso interno identificado | — |
| 78 | Columna | Inventarios_VN[CaseUnidadNegocio] | 2dbb70dc-3561-40f5-8db4-ec70f03c6f7a | 6.1 | Sin uso interno identificado | — |
| 79 | Columna | Inventarios_VN[Dias] | 07fb1d23-b2aa-49fb-bece-900eb1101e15 | 6.1 | Sin uso interno identificado | — |
| 80 | Columna | Inventarios_VN[Edad] | 6ef0ba2a-b7ae-42ae-b876-b4059f14ee11 | 6.1 | Sin uso interno identificado | — |
| 81 | Columna calculada | LinkTable[Marca VO] | 10688c08-c315-4428-ade2-d0ff92162a08 | 6.1 | Sin uso interno identificado | — |
| 82 | Columna | runt_final[CONSECUTIVO] | 94464ec0-1871-4c60-a410-4fc53a1963b2 | 6.1 | Sin uso interno identificado | — |
| 83 | Columna | runt_final[MES MI] | 5264f3fb-afc7-4bde-9f98-2b6757d6ba98 | 6.1 | Sin uso interno identificado | — |
| 84 | Columna | runt_final[CLASE] | dbf1a8f1-a477-4673-8d7e-ec34531a1b5f | 6.1 | Sin uso interno identificado | — |
| 85 | Columna | runt_final[CARROCERIA] | b7c6ea79-2f3a-4019-8968-a05974f66cf5 | 6.1 | Sin uso interno identificado | — |
| 86 | Columna | runt_final[MARCA] | 0c955f75-881d-4e77-b85b-aa8e569e0044 | 6.1 | Sin uso interno identificado | — |
| 87 | Columna | runt_final[LINEA] | a3b1c319-aff8-4e53-ab69-756c2458bd07 | 6.1 | Sin uso interno identificado | — |
| 88 | Columna | runt_final[MODELO] | 1dda95ac-ef5f-4147-8835-1c2dec899b61 | 6.1 | Sin uso interno identificado | — |
| 89 | Columna | runt_final[SERVICIO] | f57846ad-ab83-4f09-ad0a-ef5b1038111b | 6.1 | Sin uso interno identificado | — |
| 90 | Columna | runt_final[NACIONAL/IMPORTADO] | 05013dfd-1e6f-41f4-98e7-7369f49824d5 | 6.1 | Sin uso interno identificado | — |
| 91 | Columna | runt_final[COLOR] | 185e5174-1b9a-4a86-ac2f-ae4a86f48f5e | 6.1 | Sin uso interno identificado | — |
| 92 | Columna | runt_final[SUB-SEGMENTOS] | c95a417a-38d7-4144-891f-067bea7550d4 | 6.1 | Sin uso interno identificado | — |
| 93 | Columna | runt_final[CILINDRAJE] | 42b6d160-ddbe-4c6d-b064-5a3341b36ffb | 6.1 | Sin uso interno identificado | — |
| 94 | Columna | runt_final[CANTIDAD EJES] | c11d78cf-8457-484a-87d4-b81a4a0d304c | 6.1 | Sin uso interno identificado | — |
| 95 | Columna | runt_final[PUERTAS] | 91c1eb7d-d41c-4d66-830a-59cea4318481 | 6.1 | Sin uso interno identificado | — |
| 96 | Columna | runt_final[PASAJEROS SENTADOS] | 949a1382-45eb-432a-82c3-b0137da97945 | 6.1 | Sin uso interno identificado | — |
| 97 | Columna | runt_final[CAPACIDAD CARGA] | 89aba06d-eb84-4f84-9f55-5ac0c1f33693 | 6.1 | Sin uso interno identificado | — |
| 98 | Columna | runt_final[PESO] | c87bf2ed-5ad4-4d6b-8d4d-ba0af70f3b88 | 6.1 | Sin uso interno identificado | — |
| 99 | Columna | runt_final[REGION] | 4b0a6446-ee7e-487e-975d-fc5c91510dbd | 6.1 | Sin uso interno identificado | — |
| 100 | Columna | runt_final[MINICIPIO/CIUDAD] | d0d540e4-1273-4154-9f68-6a474269063d | 6.1 | Sin uso interno identificado | — |
| 101 | Columna | runt_final[COMBUST NEV] | 391ab985-39ac-447b-b168-22ba51909eeb | 6.1 | Sin uso interno identificado | — |
| 102 | Columna | runt_final[TIPO MATRICULA] | 77e8a81d-9478-409a-bc05-ed69a631bf3a | 6.1 | Sin uso interno identificado | — |
| 103 | Columna | runt_final[PRENDA(SI/NO)] | 65524af9-39a6-4ac8-85cb-62a9db9b512f | 6.1 | Sin uso interno identificado | — |
| 104 | Columna | runt_final[NOMBRE ENTIDAD PRENDA] | 2c67b17c-40e6-4a3f-8491-8ccf6e35018b | 6.1 | Sin uso interno identificado | — |
| 105 | Columna | runt_final[CIUDAD RESIDENCIA PROPIETARIO] | e8af6e62-e8ac-41ad-9841-a0856b755369 | 6.1 | Sin uso interno identificado | — |
| 106 | Columna | runt_final[MODALIDAD TRANSPORTE] | 52128a2b-73f2-4c90-a879-7ae3a5b4e382 | 6.1 | Sin uso interno identificado | — |
| 107 | Columna | runt_final[A/C] | cb8d502b-ab55-4275-a0c0-133257c1cfd4 | 6.1 | Sin uso interno identificado | — |
| 108 | Columna | runt_final[AIRBAGS] | 54d60b62-c24d-433c-b31e-f03b302955ed | 6.1 | Sin uso interno identificado | — |
| 109 | Columna | runt_final[TRANSMISION] | 642de9ca-aeb1-4438-8e17-0e3de508bd98 | 6.1 | Sin uso interno identificado | — |
| 110 | Columna | runt_final[NIVEL EMISIONES] | 5e254406-2d7c-4695-a14f-da1aa84910cc | 6.1 | Sin uso interno identificado | — |
| 111 | Columna | runt_final[TIPO ASPIRACION] | eea13c3a-ff2b-41fe-8381-2f895085e3b1 | 6.1 | Sin uso interno identificado | — |
| 112 | Columna | runt_final[APOYACABEZAS] | de327f8c-e422-4efe-8e86-82260c6e9a24 | 6.1 | Sin uso interno identificado | — |
| 113 | Columna | runt_final[TIPO FRENO] | 84244707-9f44-453d-baf8-87c1c73de03e | 6.1 | Sin uso interno identificado | — |
| 114 | Columna | runt_final[TIPO TRACCION] | 3d963094-5517-441c-9233-b5bfe6d1f816 | 6.1 | Sin uso interno identificado | — |
| 115 | Columna | runt_final[LEASING] | 64d7dc2e-d24e-4d3d-a795-54ea7b104c5c | 6.1 | Sin uso interno identificado | — |
| 116 | Columna | runt_final[NOMBRE ENTIDAD LEASING] | c89acf44-46f0-421f-a5f8-05ffb3621436 | 6.1 | Sin uso interno identificado | — |
| 117 | Columna | runt_final[NIT LEASING] | e723620b-347a-435e-bfb4-97d5d7b2d9df | 6.1 | Sin uso interno identificado | — |
| 118 | Columna | runt_final[ACREEDOR] | bdebe3dc-a91d-4723-aa10-185edd922bbf | 6.1 | Sin uso interno identificado | — |
| 119 | Columna | runt_final[NOMBRE ASEGURADORA] | 3bef00d7-538d-4250-bf3a-faea56649cf2 | 6.1 | Sin uso interno identificado | — |
| 120 | Columna | runt_final[CLARABOYA SUNROOF] | 6ff3ca41-f494-4c25-85e2-ad9d25ce1533 | 6.1 | Sin uso interno identificado | — |
| 121 | Columna | runt_final[IDENTIFICADOR COMBUSTIBLE] | 8132d302-8d25-4ab7-89c6-78f9a3c7d64a | 6.1 | Sin uso interno identificado | — |
| 122 | Columna | runt_final[Origen] | 4e066011-fef2-4f53-a0aa-78cdf4145044 | 6.1 | Sin uso interno identificado | — |
| 123 | Columna | runt_final[BYD_Rel] | c2d34110-1820-4bb8-92cf-24abab2334b6 | 6.1 | Sin uso interno identificado | — |
| 124 | Columna | runt_final[CONCATENADO] | 634fdad6-63cf-42c9-9af8-2373a7e67f76 | 6.1 | Sin uso interno identificado | — |
| 125 | Columna | runt_final[CONCATENADO2] | 27b1d106-1dc9-4469-bcb0-c72022b104c9 | 6.1 | Sin uso interno identificado | — |
| 126 | Columna | runt_final[Representante / Importador VC] | 399de0f0-342d-4215-8e77-fe0e80da6d12 | 6.1 | Sin uso interno identificado | — |
| 127 | Columna | runt_final[Representante / Importador NEV] | 91264ce3-d6cf-4b51-a6fb-b4fcc161ae42 | 6.1 | Sin uso interno identificado | — |
| 128 | Columna | runt_final[SEGMENTO TAMAÑO] | e1ed569a-cf70-45c2-9fed-0379eb03cf8a | 6.1 | Sin uso interno identificado | — |
| 129 | Columna | runt_final[CruceTamaño] | 9e916191-bc25-470a-b37b-3f3e8e0ba74b | 6.1 | Sin uso interno identificado | — |
| 130 | Columna | runt_final[LLAVEPAIS] | 6d41679d-9ae7-44f0-a2a1-726a993c5b9f | 6.1 | Sin uso interno identificado | — |
| 131 | Columna | runt_final[llave_mt] | df096110-f657-4a8f-8b25-1f3832674a72 | 6.1 | Sin uso interno identificado | — |
| 132 | Columna | runt_final[minitrucks] | 70188889-e989-4df0-bf8c-a0e3db7685b7 | 6.1 | Sin uso interno identificado | — |
| 133 | Columna | runt_final[sub_segmento_vhc] | 507317ce-f9bd-47c4-ae7b-fc3dbd155175 | 6.1 | Sin uso interno identificado | — |
| 134 | Columna | runt_final[segmento_vhc] | 6c7690d6-a1dc-4388-9cf2-e3113be12760 | 6.1 | Sin uso interno identificado | — |
| 135 | Columna | runt_final[sub_sub_segmento_vhc] | cf53c543-34d9-44ea-8a3d-2f82e50a9ad7 | 6.1 | Sin uso interno identificado | — |
| 136 | Columna | runt_final[filtro_carroceria] | f4c5c287-1875-4c49-b1f6-0404918013ed | 6.1 | Sin uso interno identificado | — |
| 137 | Columna | runt_final[sub_segmento_vhc_2] | b51f4c0e-ea94-420e-b3ea-f2464eac7289 | 6.1 | Sin uso interno identificado | — |
| 138 | Columna calculada | runt_final[LlaveUsados] | 762a4568-2638-4134-82ed-1939d180e0c7 | 6.1 | Sin uso interno identificado | — |
| 139 | Columna calculada | runt_final[Llave Runt] | 47c3f39a-d2ed-4ced-9524-6db38ab00bc9 | 6.1 | Sin uso interno identificado | — |
| 140 | Columna | spiga_Compras_SEL_StockVO[IdEmpresas] | 6c95deb0-1446-452a-9b57-b5d26808a17d | 6.1 | Sin uso interno identificado | — |
| 141 | Columna | spiga_Compras_SEL_StockVO[IdCentros] | 2298f712-86ad-4c78-9a32-7fb006e51584 | 6.1 | Sin uso interno identificado | — |
| 142 | Columna | spiga_Compras_SEL_StockVO[IdSecciones] | e82be8fe-11a1-40d3-9978-5674fb050533 | 6.1 | Sin uso interno identificado | — |
| 143 | Columna | spiga_Compras_SEL_StockVO[ImporteCompra] | 96a9a1f7-a00a-4921-bcf9-de7c6e923638 | 6.1 | Sin uso interno identificado | — |
| 144 | Columna | spiga_Compras_SEL_StockVO[Matricula] | 383f5405-4ffe-4521-bf8f-7c8125b03395 | 6.1 | Sin uso interno identificado | — |
| 145 | Columna | spiga_Compras_SEL_StockVO[NombreModelo] | 2bbbee22-2edb-4cd1-a65a-1afac77ee8f2 | 6.1 | Sin uso interno identificado | — |
| 146 | Columna | spiga_Compras_SEL_StockVO[NombreEmpresa] | 61e9e681-6d6e-4729-9bc0-78804dd98d54 | 6.1 | Sin uso interno identificado | — |
| 147 | Columna | spiga_Compras_SEL_StockVO[DiasStock] | eeeff25f-4b64-4e6c-9f89-4188686c58b1 | 6.1 | Sin uso interno identificado | — |
| 148 | Columna | spiga_Compras_SEL_StockVO[DescripcionCompraTipos] | b4c31972-009f-47e9-9537-cdf83b72fddc | 6.1 | Sin uso interno identificado | — |
| 149 | Columna | spiga_Compras_SEL_StockVO[ImporteBI] | d188ffce-c21f-495c-a8ba-dd710a4b52dc | 6.1 | Sin uso interno identificado | — |
| 150 | Columna | spiga_Compras_SEL_StockVO[CaseUnidadNegocio] | 511b5a48-7858-457d-b34e-2abe98953dec | 6.1 | Sin uso interno identificado | — |
| 151 | Columna | Stock_VO[Mes_Periodo] | c07b4ed8-8250-4a40-a628-0cd6c15cee3e | 6.1 | Sin uso interno identificado | La tabla Stock_VO propaga filtros entre FacturadosNoEntregadosVN_VO, spiga_Compras_SEL_StockVO (relaciones de 5.2): no basta con revisar esta columna |
| 152 | Columna | Stock_VO[NombreEmpresa] | 68988d33-e22a-46d4-b8ca-eb6db94f003d | 6.1 | Sin uso interno identificado | La tabla Stock_VO propaga filtros entre FacturadosNoEntregadosVN_VO, spiga_Compras_SEL_StockVO (relaciones de 5.2): no basta con revisar esta columna |
| 153 | Columna | Stock_VO[IdEmpresas] | ae846002-03c3-4a2c-9a9d-a8166f999e17 | 6.1 | Sin uso interno identificado | La tabla Stock_VO propaga filtros entre FacturadosNoEntregadosVN_VO, spiga_Compras_SEL_StockVO (relaciones de 5.2): no basta con revisar esta columna |
| 154 | Columna | Stock_VO[IdCentros] | d42abfe0-3ebd-4aef-a8ae-fa1473af2ac7 | 6.1 | Sin uso interno identificado | La tabla Stock_VO propaga filtros entre FacturadosNoEntregadosVN_VO, spiga_Compras_SEL_StockVO (relaciones de 5.2): no basta con revisar esta columna |
| 155 | Columna | Stock_VO[IdSecciones] | 5846979b-34d5-4cd8-8c47-1dd7d8eb7c9f | 6.1 | Sin uso interno identificado | La tabla Stock_VO propaga filtros entre FacturadosNoEntregadosVN_VO, spiga_Compras_SEL_StockVO (relaciones de 5.2): no basta con revisar esta columna |
| 156 | Columna | Stock_VO[NombreCentro] | 8cbc3a30-90ea-43d9-8ce8-2d3a428053c0 | 6.1 | Sin uso interno identificado | La tabla Stock_VO propaga filtros entre FacturadosNoEntregadosVN_VO, spiga_Compras_SEL_StockVO (relaciones de 5.2): no basta con revisar esta columna |
| 157 | Columna | Stock_VO[NombreModelo] | 9cb1ba80-87fa-4ea8-ae12-380d2ada1b84 | 6.1 | Sin uso interno identificado | La tabla Stock_VO propaga filtros entre FacturadosNoEntregadosVN_VO, spiga_Compras_SEL_StockVO (relaciones de 5.2): no basta con revisar esta columna |
| 158 | Columna | Stock_VO[TotalVenta] | 7f96b969-ed0a-49cb-8527-96c2161b1289 | 6.1 | Sin uso interno identificado | La tabla Stock_VO propaga filtros entre FacturadosNoEntregadosVN_VO, spiga_Compras_SEL_StockVO (relaciones de 5.2): no basta con revisar esta columna |
| 159 | Columna | Stock_VO[NombreMarca] | b8ae98ca-6307-4995-8049-7358d79b5e88 | 6.1 | Sin uso interno identificado | La tabla Stock_VO propaga filtros entre FacturadosNoEntregadosVN_VO, spiga_Compras_SEL_StockVO (relaciones de 5.2): no basta con revisar esta columna |
| 160 | Columna | Stock_VO[NombreGama] | aef466e3-8b00-4c93-894b-ece659fcb8f5 | 6.1 | Sin uso interno identificado | La tabla Stock_VO propaga filtros entre FacturadosNoEntregadosVN_VO, spiga_Compras_SEL_StockVO (relaciones de 5.2): no basta con revisar esta columna |
| 161 | Columna | Terceros[Email_Corporativo] | 6d69c3a4-4202-4ff3-af42-cd88795ab83b | 6.1 | Sin uso interno identificado | — |
| 162 | Columna calculada | Terceros[Sexo] | 489cd34e-1f68-4660-bfb5-77925a5ff50e | 6.1 | Sin uso interno identificado | — |
| 163 | Columna | Tipo[Origen] | 3e20ea0a-e2c8-4f48-8c7b-d8d93815edbf | 6.1 | Sin uso interno identificado | — |
| 164 | Columna | VO[CONSECUTIVO] | 2b19c43d-b77e-4e8a-94f8-4c2ca98d4fde | 6.1 | Sin uso interno identificado | — |
| 165 | Columna | VO[TRIMESTRE] | 5fb5c57b-ce25-4c27-a529-9c81c81e8d75 | 6.1 | Sin uso interno identificado | — |
| 166 | Columna | VO[CARROCERIA] | dc45a621-620f-4d34-ab07-70080375be78 | 6.1 | Sin uso interno identificado | — |
| 167 | Columna | VO[MARCA SIMPLE] | a5e8a3e9-49be-41e4-aa83-41210aa17f3d | 6.1 | Sin uso interno identificado | — |
| 168 | Columna | VO[SERVICIO] | ce8d7b4b-2bff-466c-8c4e-73b0c0877dd2 | 6.1 | Sin uso interno identificado | — |
| 169 | Columna | VO[ORIGEN] | 441fd6cd-5038-4486-a31f-14865e4e3340 | 6.1 | Sin uso interno identificado | — |
| 170 | Columna | VO[COLOR] | a9053764-af38-446e-8c57-0f9e938f5b8b | 6.1 | Sin uso interno identificado | — |
| 171 | Columna | VO[CILINDRAJE] | c8a3f0db-5b31-4567-a0e6-4d2762e0dd6f | 6.1 | Sin uso interno identificado | — |
| 172 | Columna | VO[CANTIDAD EJES] | 66d53ba5-b169-48d0-b27e-dd15e5469600 | 6.1 | Sin uso interno identificado | — |
| 173 | Columna | VO[PUERTAS] | e93c3de8-1780-4b48-b3bf-4aff40fa5624 | 6.1 | Sin uso interno identificado | — |
| 174 | Columna | VO[PASAJEROS SENTADOS] | f7d7c958-2122-4125-96d8-a6acc13df75d | 6.1 | Sin uso interno identificado | — |
| 175 | Columna | VO[CAPACIDAD CARGA] | edc841e2-ac5b-4682-a326-501938536f95 | 6.1 | Sin uso interno identificado | — |
| 176 | Columna | VO[MUNICIPIO] | 5e4d71ee-4800-4645-870c-ed87551e6739 | 6.1 | Sin uso interno identificado | — |
| 177 | Columna | VO[REGIONAL] | 4cb9d739-4b03-4187-92ef-ddc129b8731d | 6.1 | Sin uso interno identificado | — |
| 178 | Columna | VO[MES] | 8b4fba5f-91db-4a7b-877d-ee6debc609a2 | 6.1 | Sin uso interno identificado | — |
| 179 | Columna | VO[ENTIDAD] | 10ebd931-02f7-4551-b886-e1a0860e9a25 | 6.1 | Sin uso interno identificado | — |
| 180 | Columna | VO[FINANCIACIÓN] | 0ba0b199-4fa5-4da4-9dd5-60a723ffabb7 | 6.1 | Sin uso interno identificado | — |
| 181 | Columna | VO[ENTIDAD  2] | 197d5fb0-62e3-40bd-bc9a-a2c88017c482 | 6.1 | Sin uso interno identificado | — |
| 182 | Columna | VO[ESTADO VEHICULO] | ddd28199-d3b2-4b66-b20c-9a28e137753d | 6.1 | Sin uso interno identificado | — |
| 183 | Columna | VO[TIPO CREDITO] | e44aa623-71f9-4add-ba5a-7fe5b5c1232b | 6.1 | Sin uso interno identificado | — |
| 184 | Columna | VO[GMICA] | fe806eb0-5b81-4363-8c4c-2f9cc55bbe30 | 6.1 | Sin uso interno identificado | — |
| 185 | Columna | VO[CIUDAD RESIDENCIA DEL PROPIETARIO] | abfdbbcb-3a69-4bf0-b0e7-f22c9e73bbf1 | 6.1 | Sin uso interno identificado | — |
| 186 | Columna | VO[COMBUSTIBLE ] | 786dc173-4111-419f-b412-667a4a2e7633 | 6.1 | Sin uso interno identificado | — |
| 187 | Columna | VO[RAZON SOCIAL] | 9cdc274f-f42a-4fb4-8ad8-35f7409009d2 | 6.1 | Sin uso interno identificado | — |
| 188 | Columna | VO[FINANCIACIÓN1] | d8feeb26-9e61-4118-900c-110e30e31cb2 | 6.1 | Sin uso interno identificado | — |
| 189 | Columna | VO[REGIONAL ANGELA DUQUE] | 8159c59b-8833-4487-8665-e67119ff9d85 | 6.1 | Sin uso interno identificado | — |
| 190 | Columna | VO[MERCADO OBJETIVO ANGELA DUQUE ] | c7bf1f56-5622-463d-afbb-f39c207db8bd | 6.1 | Sin uso interno identificado | — |
| 191 | Columna | VO[MERCADO OBJ] | e51283b7-05e0-4e45-a3e6-33467185a35d | 6.1 | Sin uso interno identificado | — |
| 192 | Columna | VO[Tipo] | d033c061-d450-4b73-ae33-8bea25cbacaa | 6.1 | Sin uso interno identificado | — |
| 193 | Columna | vw_UnidadDeNegocio (2)[NombreEmpresa] | e6af6ab3-71df-423d-86f8-dc7254bc2c83 | 6.1 | Sin uso interno identificado | — |
| 194 | Columna | vw_UnidadDeNegocio (2)[CodSeccion] | 5cd86dd3-07da-406a-827a-5816d9377eaa | 6.1 | Sin uso interno identificado | — |
| 195 | Columna | vw_UnidadDeNegocio (2)[NombreSeccion] | 5f95aec9-4ec5-47cc-b34a-fa678aa63939 | 6.1 | Sin uso interno identificado | — |
| 196 | Columna | vw_UnidadDeNegocio (2)[CodUnidadNegocio] | f80b58f8-afae-4bfe-9808-c4f2c322bd8f | 6.1 | Sin uso interno identificado | — |
| 197 | Columna | vw_UnidadDeNegocio (2)[NombreEmp-Centro] | 3141a8ce-e325-4526-a400-94a4474fb8f7 | 6.1 | Sin uso interno identificado | — |
| 198 | Columna | vw_UnidadDeNegocio (2)[NombreECSeccion] | 9d03a048-768a-498f-ac2d-7024fe03defb | 6.1 | Sin uso interno identificado | — |
| 199 | Columna | vw_UnidadDeNegocio (2)[NombreMarca] | 5c5f3be2-72b5-4802-98e6-0583c801ee83 | 6.1 | Sin uso interno identificado | — |
| 200 | Columna | vw_UnidadDeNegocio (2)[NombreECUnidadNegocio] | 27881aee-af87-4511-89a9-f7217b0cbe97 | 6.1 | Sin uso interno identificado | — |
| 201 | Columna | vw_UnidadDeNegocio (2)[CUnidadNegocio] | b24d0580-2665-45fd-b8cb-45ade15ca18d | 6.1 | Sin uso interno identificado | — |
| 202 | Columna | vw_UnidadDeNegocio (2)[NCCentro] | e7c7ccc5-5f34-4ea0-8f42-69a1feefb4a3 | 6.1 | Sin uso interno identificado | — |
| 203 | Columna | vw_UnidadDeNegocio (2)[NCMarcas] | 128658d2-1111-49fe-a9a2-9744b46bb50b | 6.1 | Sin uso interno identificado | — |
| 204 | Columna | vw_UnidadDeNegocio (2)[NCGerencias] | 100a141c-168c-48d8-9146-4455778c0f0e | 6.1 | Sin uso interno identificado | — |
| 205 | Columna | vw_UnidadDeNegocio (2)[Sigla] | 301b7db0-23d4-4f12-b0b2-2bd8a9f23d5e | 6.1 | Sin uso interno identificado | — |
| 206 | Columna | vw_UnidadDeNegocio (2)[LlaveLim] | 7247dc8c-5a92-4eb8-a0c8-e4f4d03e6652 | 6.1 | Sin uso interno identificado | — |
| 207 | Columna | vw_UnidadDeNegocio (2)[MJ] | c1e07042-8273-47a1-bd08-8fefce6a0502 | 6.1 | Sin uso interno identificado | — |
| 208 | Columna | vw_UnidadDeNegocio (2)[Columna] | 490d81e5-8028-4394-a4f1-e1a17acf5c7b | 6.1 | Sin uso interno identificado | — |
| 209 | Medida | [#_Precio] | b258de1a-13c5-422e-9a22-e3c55d6f8537 | 7 | Sin uso interno identificado | — |
| 210 | Medida | [#_EntregasUsados] | 297a07e5-be7c-4951-9347-2f1095f5ad34 | 7 | Sin uso interno identificado | — |
| 211 | Medida | [#_EntregasUsados + #_FacturadosNoEntregadosUsados] | 67ee374f-bf8e-4f73-80c4-9b438d2ecaf8 | 7 | Sin uso interno identificado | — |
| 212 | Medida | [#_TraspasosAñoAnteriorHastaFechaActual] | 8d9f193b-a6d0-4d06-83d3-ed75a7b63545 | 7 | Sin uso interno identificado | — |
| 213 | Medida | [#_TraspasosAñoActualHastaFechaActual] | 4a3b6b11-5d7c-4595-9216-13df6fed2adb | 7 | Sin uso interno identificado | — |
| 214 | Consulta compartida | `Terceros Colombia` (expressions.tmdl) | Terceros Colombia | 3.1 y 4.18 | Sin uso interno identificado | Ninguna tabla la carga |
| 215 | Consulta compartida | `Terceros Perú` (expressions.tmdl) | Terceros Perú | 3.1 y 4.19 | Sin uso interno identificado | Ninguna tabla la carga |
| 216 | Consulta compartida | `spiga_InventarioVO` (expressions.tmdl) | spiga_InventarioVO | 3.1 y 4.20 | Sin uso interno identificado | Ninguna tabla la carga |
| 217 | Consulta compartida | `spiga_FacturadosNoEntregadosVO` (expressions.tmdl) | spiga_FacturadosNoEntregadosVO | 3.1 y 4.21 | Sin uso interno identificado | Ninguna tabla la carga |
| 218 | Consulta compartida | `2024` (expressions.tmdl) | 2024 | 3.1 y 4.24 | Sin uso interno identificado | Ninguna tabla la carga |

# 18. Validación final

## 18.1 Conciliación contra el PBIP

| Inventario | En PBIP | En este documento | Diferencia |
|---|---:|---:|---:|
| Tablas | 52 | 52 | 0 |
| Columnas | 638 | 638 | 0 |
| Medidas | 57 | 57 | 0 |
| Relaciones | 45 | 45 | 0 |
| Páginas | 9 | 9 | 0 |
| Visuales | 271 | 271 | 0 |
| Filtros | 90 | 90 | 0 |
| Segmentaciones | 69 | 69 | 0 |
| Interacciones | 82 | 82 | 0 |
| Bookmarks | 10 | 10 | 0 |
| Recursos | 3 | 3 | 0 |

`censo.py validar` recalcula esta tabla desde el documento y el PBIP. El resultado de la validación queda en `historial-censos.md`.

## 18.2 Estado final

El documento cubre todos los objetos del PBIP y concilia sin diferencias (18.1), pero quedan reglas de la sección 14 y puntos de la sección 16 con validación pendiente del dueño (loana@nebula.com.co); la ejecutó otra persona (miguel.b@nebula.com.co). Mientras queden puntos sin respuesta, el tablero no es apto para el DLC de modificación ni para el de depuración (R56).
