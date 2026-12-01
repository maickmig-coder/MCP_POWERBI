# Diccionario de datos — Fuentes de los tableros

> diccionario_id: 20261124T184956-diccionario · generado 2026-11-24T18:49:56-05:00 por miguel.b@nebula.com.co · versión 2.4.2
>
> Censos usados: GC - Flotillas (20261113T213106-gc-flotillas), GC - Leads MG (20261120T143932-gc-leads-mg), GC - Usados (20261124T184949-gc-usados)

La estructura es la **real de la base**, antes de cualquier ajuste de un tablero: si la tabla está en el catálogo de Athena, columnas y tipos salen de ahí; si no (fuente aún no migrada), salen del censo y se marcan «no verificado en catálogo». En una consulta SQL, las columnas son las que devuelve el SQL (según el censo); cada una toma su tipo real de la tabla del catálogo que lee el SQL, o se marca «calculada o renombrada en el SQL». No se registran datos ni contraseñas. Aquí aparecen las tablas que algún tablero censado usa.

**Para tableros nuevos:** el catálogo de Athena tiene además **650 tablas que ningún tablero usa todavía**. No se listan aquí, pero se encuentran con «busca fuente …» y se puede preparar su versión de práctica igual que las demás.

## 1. Conexiones

| Conexión | Tipo de conexión | Servidor / DSN | Tablas | Tableros que la usan |
|---|---|---|---:|---|
| `amazon_athena:Athena_ODBC2` | Amazon Athena (`AmazonAthena.Databases`) | Athena_ODBC2 | 6 | GC - Flotillas, GC - Leads MG, GC - Usados |
| `flujo_de_datos_de_power_bi:workspace b2ee365d-2f16-431d-a22b-a3d39f915104` | Flujo de datos de Power BI (`PowerPlatform.Dataflows`) | workspace b2ee365d-2f16-431d-a22b-a3d39f915104 | 5 | GC - Usados |
| `sharepoint:https://casatoro2.sharepoint.com/sites/BellpiData/` | SharePoint (`SharePoint.Files`) | https://casatoro2.sharepoint.com/sites/BellpiData/ | 2 | GC - Usados |
| `sql_server:USCVMCPSCB-10\PSCNOMINABD3` | SQL Server (`Sql.Database`) | USCVMCPSCB-10\PSCNOMINABD3 | 2 | GC - Usados |

## 2. Tablas

| Tabla | Conexión | Ruta | Columnas | Estructura tomada de | Tableros que la usan |
|---|---|---|---:|---|---|
| **purchase_transfer_view** | `amazon_athena:Athena_ODBC2` | AwsDataCatalog / alaris_db / purchase_transfer_view | 36 | Catálogo Athena (diccionario-datos.md) | GC - Usados |
| **buybags_view** | `amazon_athena:Athena_ODBC2` | AwsDataCatalog / batuu_backend_db / buybags_view | 21 | Catálogo Athena (diccionario-datos.md) | GC - Usados |
| **entregas_totales** | `amazon_athena:Athena_ODBC2` | AwsDataCatalog / bi_materialized_data / entregas_totales | 47 | Catálogo Athena (diccionario-datos.md) | GC - Flotillas, GC - Usados |
| **runt_final** | `amazon_athena:Athena_ODBC2` | AwsDataCatalog / runt / runt_final | 67 | Catálogo Athena (diccionario-datos.md) | GC - Usados |
| **Consulta Orbi leads 7251fe** | `amazon_athena:Athena_ODBC2` | Consulta nativa: lee tatooine_prod_core.materialized_leads_tracking | 48 | Consulta SQL: columnas del censo; lee del catálogo tatooine_prod_core.materialized_leads_tracking | GC - Leads MG |
| **Consulta Atom c1cfb0** | `amazon_athena:Athena_ODBC2` | Consulta nativa: lee atom_leads.leads, atom_leads.nebula_tiempos_de_agentes | 27 | Consulta SQL: columnas del censo; lee del catálogo atom_leads.leads, atom_leads.nebula_tiempos_de_agentes | GC - Leads MG |
| **vw_UnidadDeNegocio** | `flujo_de_datos_de_power_bi:workspace b2ee365d-2f16-431d-a22b-a3d39f915104` | b2ee365d-2f16-431d-a22b-a3d39f915104 / b6a86eb7-0a71-4ced-9fa8-c73e818d8701 / vw_UnidadDeNegocio | 23 | Solo censo (no está en el catálogo) | GC - Usados |
| **Custodio** | `flujo_de_datos_de_power_bi:workspace b2ee365d-2f16-431d-a22b-a3d39f915104` | b2ee365d-2f16-431d-a22b-a3d39f915104 / b8a56a41-261b-47ff-8085-1fc406ba92de / Custodio | 20 | Solo censo (no está en el catálogo) | GC - Usados |
| **Inventario_VO** | `flujo_de_datos_de_power_bi:workspace b2ee365d-2f16-431d-a22b-a3d39f915104` | b2ee365d-2f16-431d-a22b-a3d39f915104 / b8a56a41-261b-47ff-8085-1fc406ba92de / Inventario_VO | 30 | Solo censo (no está en el catálogo) | GC - Usados |
| **Inventarios_VN** | `flujo_de_datos_de_power_bi:workspace b2ee365d-2f16-431d-a22b-a3d39f915104` | b2ee365d-2f16-431d-a22b-a3d39f915104 / b8a56a41-261b-47ff-8085-1fc406ba92de / Inventarios_VN | 27 | Solo censo (no está en el catálogo) | GC - Usados |
| **Stock_VO** | `flujo_de_datos_de_power_bi:workspace b2ee365d-2f16-431d-a22b-a3d39f915104` | b2ee365d-2f16-431d-a22b-a3d39f915104 / b8a56a41-261b-47ff-8085-1fc406ba92de / Stock_VO | 19 | Solo censo (no está en el catálogo) | GC - Usados |
| **Finandina.xlsx · BD2** | `sharepoint:https://casatoro2.sharepoint.com/sites/BellpiData/` | Finandina.xlsx / BD2 | 0 | Solo censo (no está en el catálogo) | GC - Usados |
| **Finandina.xlsx · BD3** | `sharepoint:https://casatoro2.sharepoint.com/sites/BellpiData/` | Finandina.xlsx / BD3 | 0 | Solo censo (no está en el catálogo) | GC - Usados |
| **Consulta FacturadosNoEntregadosVN_VO ba73c5** | `sql_server:USCVMCPSCB-10\PSCNOMINABD3` | Consulta nativa en la base pscservice_db: lee pscservice_db.dbo.spiga_FacturadosNoEntregadosVO, DBMLC_0190.dbo.Empresas, PSCService_DB.dbo.spiga_VehiculosEntregados, pscservice_db.dbo.spiga_FacturadosNoEntregadosVN | 0 | Consulta SQL: columnas del censo; lee fuera del catálogo pscservice_db.dbo.spiga_FacturadosNoEntregadosVO, DBMLC_0190.dbo.Empresas, PSCService_DB.dbo.spiga_VehiculosEntregados, pscservice_db.dbo.spiga_FacturadosNoEntregadosVN | GC - Usados |
| **Consulta Terceros e3cf0c** | `sql_server:USCVMCPSCB-10\PSCNOMINABD3` | Consulta nativa en la base PSCService_DB: lee PSCService_DB.dbo.spiga_terceros, PSCService_DB.dbo.spiga_tercerosCorreos | 8 | Consulta SQL: columnas del censo; lee fuera del catálogo PSCService_DB.dbo.spiga_terceros, PSCService_DB.dbo.spiga_tercerosCorreos | GC - Usados |

## 3. Columnas por tabla

### 3.1 purchase_transfer_view

Referencia: `amazon_athena:Athena_ODBC2/AwsDataCatalog/alaris_db/purchase_transfer_view` · versión de práctica `simulacion/Sim_purchase_transfer_view.m` · conexión real `simulacion/Real_purchase_transfer_view.m`

| Columna | Tipo real | Nombre en los tableros | Posible dato personal |
|---|---|---|---|
| `id` | decimal(20,0) | ningún tablero la usa | — |
| `placa` | string | placa (GC - Usados) | Sí (por el nombre) |
| `asignacion_placa` | string | ningún tablero la usa | Sí (por el nombre) |
| `marca` | string | ningún tablero la usa | — |
| `cf` | string | ningún tablero la usa | — |
| `ch` | string | ningún tablero la usa | — |
| `vehicle_price` | decimal(15,2) | ningún tablero la usa | — |
| `empresa` | string | ningún tablero la usa | — |
| `empresa_id` | int | ningún tablero la usa | — |
| `linea` | string | ningún tablero la usa | — |
| `linea_id` | string | ningún tablero la usa | — |
| `sede` | string | ningún tablero la usa | — |
| `sede_id` | int | ningún tablero la usa | — |
| `asesor` | string | ningún tablero la usa | Sí (por el nombre) |
| `cedula_asesor` | string | ningún tablero la usa | Sí (por el nombre) |
| `analista` | string | ningún tablero la usa | Sí (por el nombre) |
| `cedula_analista` | string | ningún tablero la usa | Sí (por el nombre) |
| `correo_analista` | string | ningún tablero la usa | Sí (por el nombre) |
| `fecha_solicitud` | timestamp | ningún tablero la usa | — |
| `fecha_de_inicio` | timestamp | ningún tablero la usa | — |
| `prenda` | string | ningún tablero la usa | — |
| `entidad_financiera` | string | ningún tablero la usa | — |
| `estado_pagos` | string | ningún tablero la usa | — |
| `estado_paz_y_salvo` | string | ningún tablero la usa | — |
| `fecha_de_pte_documentos` | timestamp | ningún tablero la usa | — |
| `fecha_de_en_radicacion` | timestamp | ningún tablero la usa | — |
| `fecha_de_pte_entrega_tp` | timestamp | ningún tablero la usa | — |
| `fecha_de_finalizado` | timestamp | ningún tablero la usa | — |
| `estado_actual` | string | ningún tablero la usa | — |
| `fecha_rechazo` | timestamp | ningún tablero la usa | — |
| `motivo_rechazo` | string | ningún tablero la usa | — |
| `fecha_novedad_1` | timestamp | ningún tablero la usa | — |
| `motivo_novedad_1` | string | ningún tablero la usa | — |
| `fecha_novedad_2` | timestamp | ningún tablero la usa | — |
| `motivo_novedad_2` | string | ningún tablero la usa | — |
| `tipo_de_compra` | ⚠ No está en el catálogo (en el tablero: string) | tipo_de_compra (GC - Usados) | — |

Tableros que la usan (sus filtros son reglas de ese tablero; no se heredan sin aprobación):

- **GC - Usados** (tabla «license_plates_view»): filtros de carga: sin filtros

### 3.2 buybags_view

Referencia: `amazon_athena:Athena_ODBC2/AwsDataCatalog/batuu_backend_db/buybags_view` · versión de práctica `simulacion/Sim_buybags_view.m` · conexión real `simulacion/Real_buybags_view.m`

| Columna | Tipo real | Nombre en los tableros | Posible dato personal |
|---|---|---|---|
| `id` | decimal(20,0) | ningún tablero la usa | — |
| `plate` | string | plate (GC - Usados) | Sí (por el nombre) |
| `sede` | string | ningún tablero la usa | — |
| `id_empresa` | int | ningún tablero la usa | — |
| `id_centro` | int | ningún tablero la usa | — |
| `id_line` | string | ningún tablero la usa | — |
| `created_at` | timestamp | ningún tablero la usa | — |
| `adviser_name` | string | ningún tablero la usa | Sí (por el nombre) |
| `adviser_document` | string | ningún tablero la usa | Sí (por el nombre) |
| `adviser_email` | string | ningún tablero la usa | Sí (por el nombre) |
| `buyer_name` | string | ningún tablero la usa | Sí (por el nombre) |
| `buyer_document` | string | ningún tablero la usa | Sí (por el nombre) |
| `standard` | string | standard (GC - Usados) | — |
| `first_quote_date` | timestamp | ningún tablero la usa | — |
| `expertise_date` | timestamp | ningún tablero la usa | — |
| `state` | string | ningún tablero la usa | — |
| `state_date` | timestamp | ningún tablero la usa | — |
| `last_quote_date` | timestamp | ningún tablero la usa | — |
| `centro` | string | ningún tablero la usa | — |
| `estimated_expertise_value` | decimal(10,2) | ningún tablero la usa | — |
| `expertise_description` | string | ningún tablero la usa | — |

Tableros que la usan (sus filtros son reglas de ese tablero; no se heredan sin aprobación):

- **GC - Usados** (tabla «buybags_view»): filtros de carga: sin filtros

### 3.3 entregas_totales

Referencia: `amazon_athena:Athena_ODBC2/AwsDataCatalog/bi_materialized_data/entregas_totales` · versión de práctica `simulacion/Sim_entregas_totales.m` · conexión real `simulacion/Real_entregas_totales.m`

| Columna | Tipo real | Nombre en los tableros | Posible dato personal |
|---|---|---|---|
| `fechadecorte` | timestamp | FechaDeCorte (GC - Flotillas) | — |
| `idempresas` | int | IdEmpresas (GC - Flotillas) | — |
| `año` | int | año (GC - Flotillas) | — |
| `codigoempresa` | int | CodigoEmpresa (GC - Flotillas) | — |
| `empresa` | string | Empresa (GC - Flotillas) | — |
| `codigocentro` | int | CodigoCentro (GC - Flotillas) | — |
| `centro` | string | Centro (GC - Flotillas) | — |
| `codigoseccion` | int | CodigoSeccion (GC - Flotillas) | — |
| `seccion` | string | Seccion (GC - Flotillas) | — |
| `codigomarca` | int | CodigoMarca (GC - Flotillas) | — |
| `marca` | string | Marca (GC - Flotillas) | — |
| `codigogama` | int | CodigoGama (GC - Flotillas) | — |
| `gama` | string | Gama (GC - Flotillas) | — |
| `codigomodelo` | string | CodigoModelo (GC - Flotillas) | — |
| `añomodelo` | string | AñoModelo (GC - Flotillas) | — |
| `modelo` | string | Modelo (GC - Flotillas) | — |
| `cedulavendedor` | string | CedulaVendedor (GC - Flotillas) | Sí (por el nombre) |
| `nombrevendedor` | string | NombreVendedor (GC - Flotillas) | Sí (por el nombre) |
| `nit` | string | Nit (GC - Flotillas, lo cambia a int64) | Sí (por el nombre) |
| `nombretercero` | string | NombreTercero (GC - Flotillas) | Sí (por el nombre) |
| `cantidad` | int | Cantidad (GC - Flotillas) | — |
| `valor` | double | Valor (GC - Flotillas) | — |
| `tipo` | string | tipo (GC - Flotillas) | — |
| `fechaentregacliente` | timestamp | FechaEntregaCliente (GC - Flotillas) | — |
| `fechafactura` | timestamp | FechaFactura (GC - Flotillas) | — |
| `fechamod` | timestamp | FechaMod (GC - Flotillas) | — |
| `vin` | string | VIN (GC - Flotillas) | — |
| `entrega` | string | Entrega (GC - Flotillas) | — |
| `placa` | string | placa (GC - Flotillas) | Sí (por el nombre) |
| `fechamatriculacion` | timestamp | fechamatriculacion (GC - Flotillas) | — |
| `combustible` | string | combustible (GC - Flotillas) | — |
| `procedencia` | string | procedencia (GC - Flotillas) | — |
| `procedenciadetalle` | string | procedenciadetalle (GC - Flotillas) | — |
| `tipooportunidad` | string | tipooportunidad (GC - Flotillas) | — |
| `correo` | string | correo (GC - Flotillas) | Sí (por el nombre) |
| `telefono` | string | quitada en GC - Flotillas | Sí (por el nombre) |
| `codunidadnegocio` | int | codunidadnegocio (GC - Flotillas) | — |
| `nombreunidadnegocio` | string | nombreunidadnegocio (GC - Flotillas) | — |
| `tipocliente` | string | tipocliente (GC - Flotillas) | — |
| `nombrevendedorhomologado` | string | nombrevendedorhomologado (GC - Flotillas) | Sí (por el nombre) |
| `clase` | string | clase (GC - Flotillas) | — |
| `color` | string | color (GC - Flotillas) | — |
| `esultimamodificacion` | int | esultimamodificacion (GC - Flotillas) | — |
| `emailvendedor` | string | emailvendedor (GC - Flotillas) | Sí (por el nombre) |
| `tipoventa_vista` | string | tipoventa_vista (GC - Flotillas) | — |
| `rowhash` | string | rowhash (GC - Flotillas) | — |
| `extractionid` | bigint | extractionid (GC - Flotillas) | — |

Tableros que la usan (sus filtros son reglas de ese tablero; no se heredan sin aprobación):

- **GC - Flotillas** (tabla «Entregas Totales»): filtros de carga: ([Cantidad] = 1); ([tipo] = "Nuevos")
- **GC - Usados** (tabla «entregas_totales»): filtros de carga: ([esultimamodificacion] = 1); [fechaentregacliente] >= #date(2025, 1, 1); ([idempresas] <> 101)

### 3.4 runt_final

Referencia: `amazon_athena:Athena_ODBC2/AwsDataCatalog/runt/runt_final` · versión de práctica `simulacion/Sim_runt_final.m` · conexión real `simulacion/Real_runt_final.m`

| Columna | Tipo real | Nombre en los tableros | Posible dato personal |
|---|---|---|---|
| `consecutivo` | int | CONSECUTIVO (GC - Usados) | — |
| `anio_mi` | int | AÑO MI (GC - Usados) | — |
| `mes_mi` | int | MES MI (GC - Usados) | — |
| `clase` | string | CLASE (GC - Usados) | — |
| `carroceria` | string | CARROCERIA (GC - Usados) | — |
| `marca` | string | MARCA (GC - Usados) | — |
| `marca_otras` | string | MARCA OTRAS (GC - Usados) | — |
| `linea` | string | LINEA (GC - Usados) | — |
| `linea_consolidada` | string | LINEA CONSOLIDAD (GC - Usados) | — |
| `modelo` | int | MODELO (GC - Usados) | — |
| `servicio` | string | SERVICIO (GC - Usados) | — |
| `nacional_importado` | string | NACIONAL/IMPORTADO (GC - Usados) | — |
| `color` | string | COLOR (GC - Usados) | — |
| `segmento` | string | SEGMENTO (GC - Usados) | — |
| `sub_segmentos` | string | SUB-SEGMENTOS (GC - Usados) | — |
| `cilindraje` | string | CILINDRAJE (GC - Usados) | — |
| `cantidad_ejes` | string | CANTIDAD EJES (GC - Usados) | — |
| `puertas` | string | PUERTAS (GC - Usados) | — |
| `pasajeros_sentados` | string | PASAJEROS SENTADOS (GC - Usados) | — |
| `capacidad_carga` | string | CAPACIDAD CARGA (GC - Usados) | — |
| `peso` | string | PESO (GC - Usados) | — |
| `departamento` | string | DEPARTAMENTO (GC - Usados) | — |
| `region` | string | REGION (GC - Usados) | — |
| `municipio_ciudad` | string | MINICIPIO/CIUDAD (GC - Usados) | — |
| `combustible` | string | COMBUSTIBLE (GC - Usados) | — |
| `combust_nev` | string | COMBUST NEV (GC - Usados) | — |
| `tipo_matricula` | string | TIPO MATRICULA (GC - Usados) | — |
| `prenda_si_no` | string | PRENDA(SI/NO) (GC - Usados) | — |
| `nombre_entidad_prenda` | string | NOMBRE ENTIDAD PRENDA (GC - Usados) | — |
| `ciudad_residencia_propietario` | string | CIUDAD RESIDENCIA PROPIETARIO (GC - Usados) | — |
| `modalidad_transporte` | string | MODALIDAD TRANSPORTE (GC - Usados) | — |
| `a_c` | string | A/C (GC - Usados) | — |
| `airbags` | string | AIRBAGS (GC - Usados) | — |
| `transmision` | string | TRANSMISION (GC - Usados) | — |
| `nivel_emisiones` | string | NIVEL EMISIONES (GC - Usados) | — |
| `tipo_aspiracion` | string | TIPO ASPIRACION (GC - Usados) | — |
| `apoyacabezas` | string | APOYACABEZAS (GC - Usados) | — |
| `tipo_freno` | string | TIPO FRENO (GC - Usados) | — |
| `tipo_traccion` | string | TIPO TRACCION (GC - Usados) | — |
| `leasing` | string | LEASING (GC - Usados) | — |
| `nombre_entidad_leasing` | string | NOMBRE ENTIDAD LEASING (GC - Usados) | — |
| `nit_leasing` | string | NIT LEASING (GC - Usados) | Sí (por el nombre) |
| `acreedor` | string | ACREEDOR (GC - Usados) | — |
| `nombre_aseguradora` | string | NOMBRE ASEGURADORA (GC - Usados) | — |
| `claraboya_sunroof` | string | CLARABOYA SUNROOF (GC - Usados) | — |
| `identificador_combustible` | string | IDENTIFICADOR COMBUSTIBLE (GC - Usados) | — |
| `fecha` | date | #Fecha (GC - Usados) | — |
| `origen` | string | quitada en GC - Usados | — |
| `iso_ue` | string | Origen (GC - Usados) | — |
| `byd_rel` | string | BYD_Rel (GC - Usados) | — |
| `cantidad` | string | Cantidad (GC - Usados, lo cambia a int64) | — |
| `concatenado` | string | CONCATENADO (GC - Usados) | — |
| `concatenado2` | string | CONCATENADO2 (GC - Usados) | — |
| `segmento_x` | string | quitada en GC - Usados | — |
| `segmento_e` | string | quitada en GC - Usados | — |
| `body_style` | string | quitada en GC - Usados | — |
| `representante_importador_vc` | string | Representante / Importador VC (GC - Usados) | — |
| `representante_importador_nev` | string | Representante / Importador NEV (GC - Usados) | — |
| `seg_tamanio` | string | SEGMENTO TAMAÑO (GC - Usados) | — |
| `crucetamanio` | string | CruceTamaño (GC - Usados) | — |
| `llavepais` | string | LLAVEPAIS (GC - Usados) | — |
| `llave_mt` | string | llave_mt (GC - Usados) | — |
| `minitrucks` | string | minitrucks (GC - Usados) | — |
| `sub_segmento_vhc` | string | sub_segmento_vhc (GC - Usados) | — |
| `segmento_vhc` | string | segmento_vhc (GC - Usados) | — |
| `sub_sub_segmento_vhc` | string | sub_sub_segmento_vhc (GC - Usados) | — |
| `filtro_carroceria` | string | filtro_carroceria (GC - Usados) | — |

Tableros que la usan (sus filtros son reglas de ese tablero; no se heredan sin aprobación):

- **GC - Usados** (tabla «runt_final»): filtros de carga: [anio_mi] >= 2025

### 3.5 Consulta Orbi leads 7251fe

Referencia: `amazon_athena:Athena_ODBC2/consulta:7251fe3e02` · versión de práctica `simulacion/Sim_Consulta_Orbi_leads_7251fe.m` · conexión real `simulacion/Real_Consulta_Orbi_leads_7251fe.m`

Consulta nativa:

```sql
select distinct
*
from
(select distinct
 LAST_VALUE(id)                        OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as id
,LAST_VALUE(clasification_id)          OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as clasification_id
,LAST_VALUE(clasification_name)        OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as clasification_name
,LAST_VALUE(action_id)                 OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as action_id
,LAST_VALUE(action_name)               OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as action_name
,LAST_VALUE(status_id)                 OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as status_id
,LAST_VALUE(status_name)               OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as status_name
,LAST_VALUE(campaing_id)               OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as campaing_id
,LAST_VALUE(campaing_name)             OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as campaing_name
,LAST_VALUE(channel_id)                OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as channel_id
,LAST_VALUE(channel_value)             OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as channel_value
,LAST_VALUE(medium_id)                 OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as medium_id
,LAST_VALUE(medium_value)              OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as medium_value
,LAST_VALUE(category_id)               OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as category_id
,LAST_VALUE(category_name)             OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as category_name
,LAST_VALUE(country_name)              OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as country_name
,LAST_VALUE(company_id)                OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as company_id
,LAST_VALUE(company_name)              OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as company_name
,LAST_VALUE(brand_id)                  OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as brand_id
,LAST_VALUE(brand_name)                OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as brand_name
,LAST_VALUE(wholesaler)                OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as wholesaler
,LAST_VALUE(adviser_id)                OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as adviser_id
,LAST_VALUE(adviser_name)              OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as adviser_name
,LAST_VALUE(adviser_email)             OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as adviser_email
,LAST_VALUE(adviser_document_type)     OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as adviser_document_type
,LAST_VALUE(adviser_document_number)   OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as adviser_document_number
,LAST_VALUE(concessionaire_id)         OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as concessionaire_id
,LAST_VALUE(concessionaire_names)      OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as concessionaire_names
,LAST_VALUE(client_name)               OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as client_name
,LAST_VALUE(client_phone)              OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as client_phone
,LAST_VALUE(client_email)              OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as client_email
,LAST_VALUE(client_document_type_name) OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as client_document_type_name
,LAST_VALUE(client_document_number)    OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as client_document_number
,LAST_VALUE(model_id)                  OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as model_id
,LAST_VALUE(model_name)                OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as model_name
,LAST_VALUE(model_year)                OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as model_year
,LAST_VALUE(license_plate)             OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as license_plate
,LAST_VALUE(created_at)                OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as created_at
,LAST_VALUE(updated_at)                OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as updated_at
,LAST_VALUE(lead_created_at)           OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as lead_created_at
,LAST_VALUE(management_time)           OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as management_time
,LAST_VALUE(adviser_business_type_id)  OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as adviser_business_type_id
,LAST_VALUE(adviser_business_type)     OVER (PARTITION BY lead_id ORDER BY created_at asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as adviser_business_type
,lead_id
from tatooine_prod_core.materialized_leads_tracking)a

left join
(SELECT
    lead_id as lead_id2,
    MIN(lead_created_at) AS fecha_llegada,
    MIN(CASE WHEN status_id <> 1 THEN created_at END) AS fecha_primera_gestion,
    date_diff(
        'second',
        MIN(lead_created_at),
        MIN(CASE WHEN status_id <> 1 THEN created_at END)
    ) AS segundos_hasta_gestion
FROM tatooine_prod_core.materialized_leads_tracking
GROUP BY lead_id)k
on lead_id2 = lead_id

where upper(brand_name) like '%MG%'
```

| Columna | Tipo real | Nombre en los tableros | Posible dato personal |
|---|---|---|---|
| `id` | bigint | id (GC - Leads MG) | — |
| `clasification_id` | bigint | clasification_id (GC - Leads MG) | — |
| `clasification_name` | string | clasification_name (GC - Leads MG) | — |
| `action_id` | bigint | action_id (GC - Leads MG) | — |
| `action_name` | string | action_name (GC - Leads MG) | — |
| `status_id` | bigint | status_id (GC - Leads MG) | — |
| `status_name` | string | status_name (GC - Leads MG) | — |
| `campaing_id` | bigint | campaing_id (GC - Leads MG) | — |
| `campaing_name` | string | campaing_name (GC - Leads MG) | — |
| `channel_id` | bigint | channel_id (GC - Leads MG) | — |
| `channel_value` | string | channel_value (GC - Leads MG) | — |
| `medium_id` | bigint | medium_id (GC - Leads MG) | — |
| `medium_value` | string | medium_value (GC - Leads MG) | — |
| `category_id` | bigint | category_id (GC - Leads MG) | — |
| `category_name` | string | category_name (GC - Leads MG) | — |
| `country_name` | string | country_name (GC - Leads MG) | — |
| `company_id` | bigint | company_id (GC - Leads MG) | — |
| `company_name` | string | company_name (GC - Leads MG) | — |
| `brand_id` | bigint | brand_id (GC - Leads MG) | — |
| `brand_name` | string | brand_name (GC - Leads MG) | — |
| `wholesaler` | smallint | wholesaler (GC - Leads MG) | — |
| `adviser_id` | bigint | adviser_id (GC - Leads MG) | — |
| `adviser_name` | string | adviser_name (GC - Leads MG) | Sí (por el nombre) |
| `adviser_email` | string | adviser_email (GC - Leads MG) | Sí (por el nombre) |
| `adviser_document_type` | string | adviser_document_type (GC - Leads MG) | Sí (por el nombre) |
| `adviser_document_number` | string | adviser_document_number (GC - Leads MG) | Sí (por el nombre) |
| `concessionaire_id` | bigint | concessionaire_id (GC - Leads MG) | — |
| `concessionaire_names` | string | concessionaire_names (GC - Leads MG) | — |
| `client_name` | string | client_name (GC - Leads MG) | — |
| `client_phone` | string | client_phone (GC - Leads MG) | — |
| `client_email` | string | client_email (GC - Leads MG) | Sí (por el nombre) |
| `client_document_type_name` | string | client_document_type_name (GC - Leads MG) | Sí (por el nombre) |
| `client_document_number` | string | client_document_number (GC - Leads MG) | Sí (por el nombre) |
| `model_id` | bigint | model_id (GC - Leads MG) | — |
| `model_name` | string | model_name (GC - Leads MG) | — |
| `model_year` | string | model_year (GC - Leads MG) | — |
| `license_plate` | string | license_plate (GC - Leads MG) | — |
| `created_at` | timestamp | created_at (GC - Leads MG) | — |
| `updated_at` | timestamp | updated_at (GC - Leads MG) | — |
| `lead_created_at` | timestamp | lead_created_at (GC - Leads MG) | — |
| `management_time` | int | management_time (GC - Leads MG) | — |
| `adviser_business_type_id` | bigint | adviser_business_type_id (GC - Leads MG) | — |
| `adviser_business_type` | string | adviser_business_type (GC - Leads MG) | — |
| `lead_id` | bigint | lead_id (GC - Leads MG) | — |
| `lead_id2` | Calculada o renombrada en el SQL (en el tablero: int64) | lead_id2 (GC - Leads MG) | — |
| `fecha_llegada` | Calculada o renombrada en el SQL (en el tablero: datetime) | fecha_llegada (GC - Leads MG) | — |
| `fecha_primera_gestion` | Calculada o renombrada en el SQL (en el tablero: datetime) | fecha_primera_gestion (GC - Leads MG) | — |
| `segundos_hasta_gestion` | Calculada o renombrada en el SQL (en el tablero: int64) | segundos_hasta_gestion (GC - Leads MG) | — |

Tableros que la usan (sus filtros son reglas de ese tablero; no se heredan sin aprobación):

- **GC - Leads MG** (tabla «Orbi leads»): filtros de carga: sin filtros

### 3.6 Consulta Atom c1cfb0

Referencia: `amazon_athena:Athena_ODBC2/consulta:c1cfb0c4c1` · versión de práctica `simulacion/Sim_Consulta_Atom_c1cfb0.m` · conexión real `simulacion/Real_Consulta_Atom_c1cfb0.m`

Consulta nativa:

```sql
select distinct
lead_id
,campaing_name
,medium_value
,category_name
,brand_name
,adviser_name
,adviser_email
,client_name
,client_phone
,client_email
,created_at
,updated_at
,lead_created_at
,management_time
,nombre_origen
,grupo
,atencion
,primer_usuario
,primer_grupo
,tipificacion
,atendido
,ultima_actualizacion
,fecha_asignacion
,asignado
,canal
,fh_primer_mensaje_agente
,fh_asignacion_primera
from
(select
 lead_id
,upper(nombre_campania) as campaing_name
,case when trim(split_part(canal, '-', 1))='WA' then 'Whatsapp'  
      when trim(split_part(canal, '-', 1))='IG' then 'Redes Sociales'
      when trim(split_part(canal, '-', 1))='FB' then 'Redes Sociales'
      end as medium_value
,case when lower(customtipodenegocio)='taller' then 'Posventa' when trim(customtipodenegocio) = '' then 'Sin definir' else customtipodenegocio end as category_name
,case when canal2 <> '' then 'MG' else null end as brand_name
,b.agente as adviser_name
,b.email_agente as adviser_email
,nombre_cliente as client_name
,telefono as client_phone
,correo as client_email
,b.fh_asignacion as created_at
,b.ultima_actualizacion2 as updated_at
,fecha_inicio_conversacion as lead_created_at
,b.tiempo_de_atencion as management_time
,nombre_origen
,b.grupo
,b.atencion
,primer_usuario
,primer_grupo
,tipificacion
,atendido
,ultima_actualizacion
,fecha_asignacion
,asignado
,canal
,b.fh_primer_mensaje_agente
,b.fh_asignacion_primera
from atom_leads.leads

-- Canal MG
left join
(select distinct
canal as canal2
from atom_leads.leads
where (upper(nombre_campania) like '%MG%' or upper(grupo) like '%MG%') and (lower(canal) like '%MG%' or lower(canal) like '%+%')
) m
on canal2 = canal

--Ultima Gestion
left join
(select distinct
*
from
(select distinct
 LAST_VALUE(grupo)                  OVER (PARTITION BY lead_id ORDER BY fh_asignacion asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as grupo
,LAST_VALUE(agente)                 OVER (PARTITION BY lead_id ORDER BY fh_asignacion asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as agente
,LAST_VALUE(email_agente)           OVER (PARTITION BY lead_id ORDER BY fh_asignacion asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as email_agente
,LAST_VALUE(fh_asignacion)          OVER (PARTITION BY lead_id ORDER BY fh_asignacion asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as fh_asignacion
,LAST_VALUE(fh_asignacion)          OVER (PARTITION BY lead_id ORDER BY fh_asignacion desc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as fh_asignacion_primera
,LAST_VALUE(channel_name)           OVER (PARTITION BY lead_id ORDER BY fh_asignacion asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as channel_name
,LAST_VALUE(tiempo_de_atencion)     OVER (PARTITION BY lead_id ORDER BY fh_asignacion asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as tiempo_de_atencion
,LAST_VALUE(ultima_actualizacion)   OVER (PARTITION BY lead_id ORDER BY fh_asignacion asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as ultima_actualizacion2
,LAST_VALUE(atencion)               OVER (PARTITION BY lead_id ORDER BY fh_asignacion asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as atencion
,LAST_VALUE(categoria_atencion)     OVER (PARTITION BY lead_id ORDER BY fh_asignacion asc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as categoria_atencion
,LAST_VALUE(fh_primer_mensaje_agente)     OVER (PARTITION BY lead_id ORDER BY fh_primer_mensaje_agente desc rows BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) as fh_primer_mensaje_agente
,lead_id as lead_id2
from atom_leads.nebula_tiempos_de_agentes)a)b
on lead_id2 = lead_id
)a
where not brand_name is null
```

| Columna | Tipo real | Nombre en los tableros | Posible dato personal |
|---|---|---|---|
| `lead_id` | string | lead_id (GC - Leads MG) | — |
| `campaing_name` | Calculada o renombrada en el SQL (en el tablero: string) | campaing_name (GC - Leads MG) | — |
| `medium_value` | Calculada o renombrada en el SQL (en el tablero: string) | medium_value (GC - Leads MG) | — |
| `category_name` | Calculada o renombrada en el SQL (en el tablero: string) | category_name (GC - Leads MG) | — |
| `brand_name` | Calculada o renombrada en el SQL (en el tablero: string) | brand_name (GC - Leads MG) | — |
| `adviser_name` | Calculada o renombrada en el SQL (en el tablero: string) | adviser_name (GC - Leads MG) | Sí (por el nombre) |
| `adviser_email` | Calculada o renombrada en el SQL (en el tablero: string) | adviser_email (GC - Leads MG) | Sí (por el nombre) |
| `client_name` | Calculada o renombrada en el SQL (en el tablero: string) | client_name (GC - Leads MG) | — |
| `client_phone` | Calculada o renombrada en el SQL (en el tablero: string) | client_phone (GC - Leads MG) | — |
| `client_email` | Calculada o renombrada en el SQL (en el tablero: string) | client_email (GC - Leads MG) | Sí (por el nombre) |
| `created_at` | Calculada o renombrada en el SQL (en el tablero: datetime) | created_at (GC - Leads MG) | — |
| `updated_at` | Calculada o renombrada en el SQL (en el tablero: datetime) | updated_at (GC - Leads MG) | — |
| `lead_created_at` | Calculada o renombrada en el SQL (en el tablero: datetime) | lead_created_at (GC - Leads MG) | — |
| `management_time` | Calculada o renombrada en el SQL (en el tablero: double) | management_time (GC - Leads MG) | — |
| `nombre_origen` | string | nombre_origen (GC - Leads MG) | — |
| `grupo` | string | grupo (GC - Leads MG) | — |
| `primer_usuario` | string | primer_usuario (GC - Leads MG) | — |
| `primer_grupo` | string | primer_grupo (GC - Leads MG) | — |
| `tipificacion` | string | tipificacion (GC - Leads MG) | — |
| `atencion` | string | atencion (GC - Leads MG) | — |
| `atendido` | string | atendido (GC - Leads MG) | — |
| `ultima_actualizacion` | timestamp | ultima_actualizacion (GC - Leads MG) | — |
| `fecha_asignacion` | timestamp | fecha_asignacion (GC - Leads MG) | — |
| `asignado` | string | asignado (GC - Leads MG) | — |
| `canal` | string | canal (GC - Leads MG) | — |
| `fh_primer_mensaje_agente` | timestamp | fh_primer_mensaje_agente (GC - Leads MG) | — |
| `fh_asignacion_primera` | Calculada o renombrada en el SQL (en el tablero: string) | fh_asignacion_primera (GC - Leads MG) | — |

Tableros que la usan (sus filtros son reglas de ese tablero; no se heredan sin aprobación):

- **GC - Leads MG** (tabla «Atom»): filtros de carga: sin filtros

### 3.7 vw_UnidadDeNegocio

Referencia: `flujo_de_datos_de_power_bi:workspace b2ee365d-2f16-431d-a22b-a3d39f915104/b2ee365d-2f16-431d-a22b-a3d39f915104/b6a86eb7-0a71-4ced-9fa8-c73e818d8701/vw_UnidadDeNegocio` · versión de práctica `simulacion/Sim_vw_UnidadDeNegocio.m` · conexión real `simulacion/Real_vw_UnidadDeNegocio.m`

| Columna | Tipo real | Nombre en los tableros | Posible dato personal |
|---|---|---|---|
| `CodEmpresa` | No verificado en catálogo (en el tablero: string) | CodEmpresa (GC - Usados) | — |
| `NombreEmpresa` | No verificado en catálogo (en el tablero: string) | NombreEmpresa (GC - Usados) | — |
| `CodCentro` | No verificado en catálogo (en el tablero: string) | CodCentro (GC - Usados) | — |
| `NombreCentro` | No verificado en catálogo (en el tablero: string) | NombreCentro (GC - Usados) | — |
| `CodSeccion` | No verificado en catálogo (en el tablero: string) | CodSeccion (GC - Usados) | — |
| `NombreSeccion` | No verificado en catálogo (en el tablero: string) | NombreSeccion (GC - Usados) | — |
| `CodUnidadNegocio` | No verificado en catálogo (en el tablero: string) | CodUnidadNegocio (GC - Usados) | — |
| `NombreUnidadNegocio` | No verificado en catálogo (en el tablero: string) | NombreUnidadNegocio (GC - Usados) | — |
| `NombreEmp-Centro` | No verificado en catálogo (en el tablero: string) | NombreEmp-Centro (GC - Usados) | — |
| `NombreECSeccion` | No verificado en catálogo (en el tablero: string) | NombreECSeccion (GC - Usados) | — |
| `ECS` | No verificado en catálogo (en el tablero: string) | ECS (GC - Usados) | — |
| `CodMarca` | No verificado en catálogo (en el tablero: string) | CodMarca (GC - Usados) | — |
| `NombreMarca` | No verificado en catálogo (en el tablero: string) | NombreMarca (GC - Usados) | — |
| `NombreECUnidadNegocio` | No verificado en catálogo (en el tablero: string) | NombreECUnidadNegocio (GC - Usados) | — |
| `CUnidadNegocio` | No verificado en catálogo (en el tablero: string) | CUnidadNegocio (GC - Usados) | — |
| `NCCentro` | No verificado en catálogo (en el tablero: string) | NCCentro (GC - Usados) | — |
| `NCMarcas` | No verificado en catálogo (en el tablero: string) | NCMarcas (GC - Usados) | — |
| `NCGerencias` | No verificado en catálogo (en el tablero: string) | NCGerencias (GC - Usados) | — |
| `Sigla` | No verificado en catálogo (en el tablero: string) | Sigla (GC - Usados) | — |
| `LlaveLim` | No verificado en catálogo (en el tablero: string) | LlaveLim (GC - Usados) | — |
| `MJ` | No verificado en catálogo (en el tablero: string) | MJ (GC - Usados) | — |
| `Permisos_Marcas` | No verificado en catálogo (en el tablero: string) | Permisos_Marcas (GC - Usados) | — |
| `Columna` | No verificado en catálogo (desconocido) | Columna (GC - Usados) | — |

Tableros que la usan (sus filtros son reglas de ese tablero; no se heredan sin aprobación):

- **GC - Usados** (tabla «vw_UnidadDeNegocio (2)»): filtros de carga: sin filtros

### 3.8 Custodio

Referencia: `flujo_de_datos_de_power_bi:workspace b2ee365d-2f16-431d-a22b-a3d39f915104/b2ee365d-2f16-431d-a22b-a3d39f915104/b8a56a41-261b-47ff-8085-1fc406ba92de/Custodio` · versión de práctica `simulacion/Sim_Custodio.m` · conexión real `simulacion/Real_Custodio.m`

| Columna | Tipo real | Nombre en los tableros | Posible dato personal |
|---|---|---|---|
| `FechaAsiento` | No verificado en catálogo (en el tablero: datetime) | FechaAsiento (GC - Usados) | — |
| `fechadecorte` | No verificado en catálogo (en el tablero: datetime) | fechadecorte (GC - Usados) | — |
| `FechaAlta` | No verificado en catálogo (en el tablero: datetime) | FechaAlta (GC - Usados) | — |
| `IdEmpresas` | No verificado en catálogo (en el tablero: int64) | IdEmpresas (GC - Usados) | — |
| `IdSecciones` | No verificado en catálogo (en el tablero: int64) | IdSecciones (GC - Usados) | — |
| `nombreempresa` | No verificado en catálogo (en el tablero: string) | nombreempresa (GC - Usados) | — |
| `IdCentros` | No verificado en catálogo (en el tablero: int64) | IdCentros (GC - Usados) | — |
| `NombreCentro` | No verificado en catálogo (en el tablero: string) | NombreCentro (GC - Usados) | — |
| `IdMarcas` | No verificado en catálogo (en el tablero: int64) | IdMarcas (GC - Usados) | — |
| `NombreMarca` | No verificado en catálogo (en el tablero: string) | NombreMarca (GC - Usados) | — |
| `IdGamas` | No verificado en catálogo (en el tablero: int64) | IdGamas (GC - Usados) | — |
| `NombreGama` | No verificado en catálogo (en el tablero: string) | NombreGama (GC - Usados) | — |
| `NombreModelo` | No verificado en catálogo (en el tablero: string) | NombreModelo (GC - Usados) | — |
| `CodModelo` | No verificado en catálogo (en el tablero: string) | CodModelo (GC - Usados) | — |
| `vin` | No verificado en catálogo (en el tablero: string) | vin (GC - Usados) | — |
| `PrecioCompra` | No verificado en catálogo (en el tablero: double) | PrecioCompra (GC - Usados) | — |
| `PrecioVenta` | No verificado en catálogo (en el tablero: double) | PrecioVenta (GC - Usados) | — |
| `DescripcionEstadoCompra` | No verificado en catálogo (en el tablero: string) | DescripcionEstadoCompra (GC - Usados) | — |
| `ConteoCustodio` | No verificado en catálogo (en el tablero: int64) | ConteoCustodio (GC - Usados) | — |
| `CaseUnidadNegocio` | No verificado en catálogo (en el tablero: string) | CaseUnidadNegocio (GC - Usados) | — |

Tableros que la usan (sus filtros son reglas de ese tablero; no se heredan sin aprobación):

- **GC - Usados** (tabla «CustodioCompras»): filtros de carga: [Inicio de Mes] >= #date(2025, 1, 1)

### 3.9 Inventario_VO

Referencia: `flujo_de_datos_de_power_bi:workspace b2ee365d-2f16-431d-a22b-a3d39f915104/b2ee365d-2f16-431d-a22b-a3d39f915104/b8a56a41-261b-47ff-8085-1fc406ba92de/Inventario_VO` · versión de práctica `simulacion/Sim_Inventario_VO.m` · conexión real `simulacion/Real_Inventario_VO.m`

| Columna | Tipo real | Nombre en los tableros | Posible dato personal |
|---|---|---|---|
| `Ano_Periodo` | No verificado en catálogo (en el tablero: string) | Ano_Periodo (GC - Usados) | — |
| `Mes_Periodo` | No verificado en catálogo (en el tablero: string) | Mes_Periodo (GC - Usados) | — |
| `IdEmpresas` | No verificado en catálogo (en el tablero: int64) | IdEmpresas (GC - Usados) | — |
| `NombreEmpresa` | No verificado en catálogo (en el tablero: string) | NombreEmpresa (GC - Usados) | — |
| `IdMarcas` | No verificado en catálogo (en el tablero: int64) | IdMarcas (GC - Usados) | — |
| `IdGamas` | No verificado en catálogo (en el tablero: int64) | IdGamas (GC - Usados) | — |
| `NombreGama` | No verificado en catálogo (en el tablero: string) | NombreGama (GC - Usados) | — |
| `Matricula` | No verificado en catálogo (en el tablero: string) | Matricula (GC - Usados) | Sí (por el nombre) |
| `NombreModelo` | No verificado en catálogo (en el tablero: string) | NombreModelo (GC - Usados) | — |
| `FechaDeCorte` | No verificado en catálogo (en el tablero: datetime) | FechaDeCorte (GC - Usados) | — |
| `FechaFactura` | No verificado en catálogo (en el tablero: datetime) | FechaFactura (GC - Usados) | — |
| `Dias` | No verificado en catálogo (en el tablero: int64) | Dias (GC - Usados) | — |
| `Edad` | No verificado en catálogo (en el tablero: string) | Edad (GC - Usados) | — |
| `pacto` | No verificado en catálogo (en el tablero: int64) | pacto (GC - Usados) | — |
| `IdCentros` | No verificado en catálogo (en el tablero: int64) | IdCentros (GC - Usados) | — |
| `NombreCentro` | No verificado en catálogo (en el tablero: string) | NombreCentro (GC - Usados) | — |
| `NombreMarca` | No verificado en catálogo (en el tablero: string) | NombreMarca (GC - Usados) | — |
| `NombreCentro_UDN` | No verificado en catálogo (en el tablero: string) | NombreCentro_UDN (GC - Usados) | — |
| `CodCentro_UDN` | No verificado en catálogo (en el tablero: string) | CodCentro_UDN (GC - Usados) | — |
| `vin` | No verificado en catálogo (en el tablero: string) | vin (GC - Usados) | — |
| `DescripcionCompraEstados` | No verificado en catálogo (en el tablero: string) | DescripcionCompraEstados (GC - Usados) | — |
| `CaseUnidadNegocio` | No verificado en catálogo (en el tablero: string) | CaseUnidadNegocio (GC - Usados) | — |
| `UsoDestino` | No verificado en catálogo (en el tablero: string) | UsoDestino (GC - Usados) | — |
| `valorCompra` | No verificado en catálogo (en el tablero: double) | valorCompra (GC - Usados) | — |
| `NuevaUbicacionReserva` | No verificado en catálogo (en el tablero: string) | NuevaUbicacionReserva (GC - Usados) | — |
| `IdSecciones` | No verificado en catálogo (desconocido) | quitada en GC - Usados | — |
| `UltimaUbicacionVN` | No verificado en catálogo (desconocido) | quitada en GC - Usados | — |
| `UbicacionVNFechaInventario` | No verificado en catálogo (desconocido) | quitada en GC - Usados | — |
| `ECS` | No verificado en catálogo (desconocido) | quitada en GC - Usados | — |
| `Llave` | No verificado en catálogo (desconocido) | quitada en GC - Usados | — |

Tableros que la usan (sus filtros son reglas de ese tablero; no se heredan sin aprobación):

- **GC - Usados** (tabla «Inventario VO»): filtros de carga: [Fecha] >= #date(2025, 1, 1); ([IdEmpresas] = 1) and ([CaseUnidadNegocio] = "Usados"); Text.StartsWith([NombreCentro], "VO-")

### 3.10 Inventarios_VN

Referencia: `flujo_de_datos_de_power_bi:workspace b2ee365d-2f16-431d-a22b-a3d39f915104/b2ee365d-2f16-431d-a22b-a3d39f915104/b8a56a41-261b-47ff-8085-1fc406ba92de/Inventarios_VN` · versión de práctica `simulacion/Sim_Inventarios_VN.m` · conexión real `simulacion/Real_Inventarios_VN.m`

| Columna | Tipo real | Nombre en los tableros | Posible dato personal |
|---|---|---|---|
| `Ano_Periodo` | No verificado en catálogo (en el tablero: string) | Ano_Periodo (GC - Usados) | — |
| `Mes_Periodo` | No verificado en catálogo (en el tablero: string) | Mes_Periodo (GC - Usados) | — |
| `IdEmpresas` | No verificado en catálogo (en el tablero: string) | IdEmpresas (GC - Usados) | — |
| `IdCentros` | No verificado en catálogo (en el tablero: string) | IdCentros (GC - Usados) | — |
| `NombreEmpresa` | No verificado en catálogo (en el tablero: string) | NombreEmpresa (GC - Usados) | — |
| `NombreCentro` | No verificado en catálogo (en el tablero: string) | NombreCentro (GC - Usados) | — |
| `IdMarcas` | No verificado en catálogo (en el tablero: string) | IdMarcas (GC - Usados) | — |
| `IdGamas` | No verificado en catálogo (en el tablero: int64) | IdGamas (GC - Usados) | — |
| `NombreMarca` | No verificado en catálogo (en el tablero: string) | NombreMarca (GC - Usados) | — |
| `NombreGama` | No verificado en catálogo (en el tablero: string) | NombreGama (GC - Usados) | — |
| `NombreModelo` | No verificado en catálogo (en el tablero: string) | NombreModelo (GC - Usados) | — |
| `vin` | No verificado en catálogo (en el tablero: string) | vin (GC - Usados) | — |
| `DescripcionCompraEstados` | No verificado en catálogo (en el tablero: string) | DescripcionCompraEstados (GC - Usados) | — |
| `UsoDestino` | No verificado en catálogo (en el tablero: string) | UsoDestino (GC - Usados) | — |
| `valorcompra` | No verificado en catálogo (en el tablero: double) | valorcompra (GC - Usados) | — |
| `CaseUnidadNegocio` | No verificado en catálogo (en el tablero: string) | CaseUnidadNegocio (GC - Usados) | — |
| `FechaDeCorte` | No verificado en catálogo (en el tablero: datetime) | FechaDeCorte (GC - Usados) | — |
| `FechaFactura` | No verificado en catálogo (en el tablero: datetime) | FechaFactura (GC - Usados) | — |
| `Dias` | No verificado en catálogo (en el tablero: int64) | Dias (GC - Usados) | — |
| `Edad` | No verificado en catálogo (en el tablero: string) | Edad (GC - Usados) | — |
| `pacto` | No verificado en catálogo (en el tablero: int64) | pacto (GC - Usados) | — |
| `IdSecciones` | No verificado en catálogo (desconocido) | quitada en GC - Usados | — |
| `UltimaUbicacionVN` | No verificado en catálogo (desconocido) | quitada en GC - Usados | — |
| `UbicacionVNFechaInventario` | No verificado en catálogo (desconocido) | quitada en GC - Usados | — |
| `v2` | No verificado en catálogo (desconocido) | quitada en GC - Usados | — |
| `ECS` | No verificado en catálogo (desconocido) | quitada en GC - Usados | — |
| `Llave` | No verificado en catálogo (desconocido) | quitada en GC - Usados | — |

Tableros que la usan (sus filtros son reglas de ese tablero; no se heredan sin aprobación):

- **GC - Usados** (tabla «Inventarios_VN»): filtros de carga: [Fecha] >= #date(2025, 1, 1)

### 3.11 Stock_VO

Referencia: `flujo_de_datos_de_power_bi:workspace b2ee365d-2f16-431d-a22b-a3d39f915104/b2ee365d-2f16-431d-a22b-a3d39f915104/b8a56a41-261b-47ff-8085-1fc406ba92de/Stock_VO` · versión de práctica `simulacion/Sim_Stock_VO.m` · conexión real `simulacion/Real_Stock_VO.m`

| Columna | Tipo real | Nombre en los tableros | Posible dato personal |
|---|---|---|---|
| `FechaDeCorte` | No verificado en catálogo (en el tablero: datetime) | FechaDeCorte (GC - Usados) | — |
| `IdEmpresas` | No verificado en catálogo (en el tablero: int64) | IdEmpresas (GC - Usados) | — |
| `IdCentros` | No verificado en catálogo (en el tablero: int64) | IdCentros (GC - Usados) | — |
| `IdSecciones` | No verificado en catálogo (en el tablero: int64) | IdSecciones (GC - Usados) | — |
| `NombreCentro` | No verificado en catálogo (en el tablero: string) | NombreCentro (GC - Usados) | — |
| `FechaAlta` | No verificado en catálogo (en el tablero: datetime) | FechaAlta (GC - Usados); quitada en GC - Usados | — |
| `FechaRecepcion` | No verificado en catálogo (en el tablero: datetime) | FechaRecepcion (GC - Usados); quitada en GC - Usados | — |
| `ImporteCompra` | No verificado en catálogo (en el tablero: double) | ImporteCompra (GC - Usados); quitada en GC - Usados | — |
| `vin` | No verificado en catálogo (en el tablero: string) | VIN (GC - Usados) | — |
| `Matricula` | No verificado en catálogo (en el tablero: string) | Matricula (GC - Usados); quitada en GC - Usados | Sí (por el nombre) |
| `NombreMarca` | No verificado en catálogo (en el tablero: string) | NombreMarca (GC - Usados); quitada en GC - Usados | — |
| `NombreGama` | No verificado en catálogo (en el tablero: string) | NombreGama (GC - Usados) | — |
| `NombreModelo` | No verificado en catálogo (en el tablero: string) | NombreModelo (GC - Usados) | — |
| `DescripcionEstadoCompra` | No verificado en catálogo (en el tablero: string) | DescripcionEstadoCompra (GC - Usados) | — |
| `NombreEmpresa` | No verificado en catálogo (en el tablero: string) | NombreEmpresa (GC - Usados) | — |
| `DiasStock` | No verificado en catálogo (en el tablero: int64) | DiasStock (GC - Usados); quitada en GC - Usados | — |
| `DescripcionCompraTipos` | No verificado en catálogo (en el tablero: string) | DescripcionCompraTipos (GC - Usados); quitada en GC - Usados | — |
| `ImporteBI` | No verificado en catálogo (en el tablero: double) | TotalVenta (GC - Usados) | — |
| `CaseUnidadNegocio` | No verificado en catálogo (en el tablero: string) | NombreMarca (GC - Usados) | — |

Tableros que la usan (sus filtros son reglas de ese tablero; no se heredan sin aprobación):

- **GC - Usados** (tabla «spiga_Compras_SEL_StockVO»): filtros de carga: [Inicio de mes] >= #date(2025, 1, 1)
- **GC - Usados** (tabla «Stock_VO»): filtros de carga: [DescripcionEstadoCompra] <> "Reservado"; [Ano_Periodo] >= 2025

### 3.12 Finandina.xlsx · BD2

Referencia: `sharepoint:https://casatoro2.sharepoint.com/sites/BellpiData//Finandina.xlsx/BD2` · versión de práctica `simulacion/Sim_Finandina_xlsx_BD2.m` · conexión real `simulacion/Real_Finandina_xlsx_BD2.m`

| Columna | Tipo real | Nombre en los tableros | Posible dato personal |
|---|---|---|---|

Tableros que la usan (sus filtros son reglas de ese tablero; no se heredan sin aprobación):

- **GC - Usados** (tabla «VO (vía la consulta compartida «2025»)»): filtros de carga: Text.Contains([Name], "Finandina")

### 3.13 Finandina.xlsx · BD3

Referencia: `sharepoint:https://casatoro2.sharepoint.com/sites/BellpiData//Finandina.xlsx/BD3` · versión de práctica `simulacion/Sim_Finandina_xlsx_BD3.m` · conexión real `simulacion/Real_Finandina_xlsx_BD3.m`

| Columna | Tipo real | Nombre en los tableros | Posible dato personal |
|---|---|---|---|

Tableros que la usan (sus filtros son reglas de ese tablero; no se heredan sin aprobación):

- **GC - Usados** (tabla «VO (vía la consulta compartida «2026»)»): filtros de carga: Text.Contains([Name], "Finandina")

### 3.14 Consulta FacturadosNoEntregadosVN_VO ba73c5

Referencia: `sql_server:USCVMCPSCB-10\PSCNOMINABD3/consulta:ba73c5b560` · versión de práctica `simulacion/Sim_Consulta_FacturadosNoEntregadosVN_VO_ba73c5.m` · conexión real `simulacion/Real_Consulta_FacturadosNoEntregadosVN_VO_ba73c5.m`

Consulta nativa:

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

| Columna | Tipo real | Nombre en los tableros | Posible dato personal |
|---|---|---|---|

Tableros que la usan (sus filtros son reglas de ese tablero; no se heredan sin aprobación):

- **GC - Usados** (tabla «FacturadosNoEntregadosVN_VO»): filtros de carga: [FechaDeCorte] >= #date(2024, 1, 1); [Fecha nueva] <> null and [Fecha nueva] <> ""

### 3.15 Consulta Terceros e3cf0c

Referencia: `sql_server:USCVMCPSCB-10\PSCNOMINABD3/consulta:e3cf0cc65d` · versión de práctica `simulacion/Sim_Consulta_Terceros_e3cf0c.m` · conexión real `simulacion/Real_Consulta_Terceros_e3cf0c.m`

Consulta nativa:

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

| Columna | Tipo real | Nombre en los tableros | Posible dato personal |
|---|---|---|---|
| `FkTerceroClases` | No verificado en catálogo (en el tablero: string) | FkTerceroClases (GC - Usados) | — |
| `NifCif` | No verificado en catálogo (en el tablero: string) | NifCif (GC - Usados) | Sí (por el nombre) |
| `PkTerceros` | No verificado en catálogo (en el tablero: string) | PkTerceros (GC - Usados) | — |
| `Nombres` | No verificado en catálogo (en el tablero: string) | Nombres (GC - Usados) | Sí (por el nombre) |
| `Genero` | No verificado en catálogo (en el tablero: string) | Genero (GC - Usados) | Sí (por el nombre) |
| `Email_Corporativo` | No verificado en catálogo (en el tablero: string) | Email_Corporativo (GC - Usados) | Sí (por el nombre) |
| `Apellido1` | No verificado en catálogo (desconocido) | quitada en GC - Usados | Sí (por el nombre) |
| `Apellido2` | No verificado en catálogo (desconocido) | quitada en GC - Usados | Sí (por el nombre) |

Tableros que la usan (sus filtros son reglas de ese tablero; no se heredan sin aprobación):

- **GC - Usados** (tabla «Terceros»): filtros de carga: [NifCif] <> null and [NifCif] <> ""; ([NifCif] <> "00000000")

## Avisos

- GC - Usados: «entregas_totales» combina varios orígenes; sus columnas no se atribuyen a amazon_athena:Athena_ODBC2/AwsDataCatalog/bi_materialized_data/entregas_totales
- GC - Usados: «FacturadosNoEntregadosVN_VO» combina varios orígenes; sus columnas no se atribuyen a sql_server:USCVMCPSCB-10\PSCNOMINABD3/consulta:ba73c5b560
- GC - Usados: «2025» combina varios orígenes; sus columnas no se atribuyen a sharepoint:https://casatoro2.sharepoint.com/sites/BellpiData//Finandina.xlsx/BD2
- GC - Usados: «2026» combina varios orígenes; sus columnas no se atribuyen a sharepoint:https://casatoro2.sharepoint.com/sites/BellpiData//Finandina.xlsx/BD3
- GC - Usados: «runt_final» tiene una conexión desactivada (código comentado): AmazonRedshift.Database · Servidor `nebula-ds-redshift-cluster01.ci4nlgkja79o.us-west-2.redshift.amazonaws.com` · base `runt`; no se registra como fuente activa
- sql_server:USCVMCPSCB-10\PSCNOMINABD3/consulta:ba73c5b560: sin columnas atribuidas; no se puede simular
- purchase_transfer_view: 1 columna(s) que usan los tableros no están en el catálogo (tipo_de_compra); el catálogo puede estar desactualizado
- sharepoint:https://casatoro2.sharepoint.com/sites/BellpiData//Finandina.xlsx/BD2: sin columnas atribuidas; no se puede simular
- sharepoint:https://casatoro2.sharepoint.com/sites/BellpiData//Finandina.xlsx/BD3: sin columnas atribuidas; no se puede simular

