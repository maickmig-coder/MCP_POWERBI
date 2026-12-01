// Versión de práctica: estructura real del origen (catálogo de Athena o, si no está, censos); 0 filas. No contiene datos.
let
    Fuente = #table(
        type table [
            #"id" = type number,
            #"placa" = type text,
            #"asignacion_placa" = type text,
            #"marca" = type text,
            #"cf" = type text,
            #"ch" = type text,
            #"vehicle_price" = type number,
            #"empresa" = type text,
            #"empresa_id" = Int64.Type,
            #"linea" = type text,
            #"linea_id" = type text,
            #"sede" = type text,
            #"sede_id" = Int64.Type,
            #"asesor" = type text,
            #"cedula_asesor" = type text,
            #"analista" = type text,
            #"cedula_analista" = type text,
            #"correo_analista" = type text,
            #"fecha_solicitud" = type datetime,
            #"fecha_de_inicio" = type datetime,
            #"prenda" = type text,
            #"entidad_financiera" = type text,
            #"estado_pagos" = type text,
            #"estado_paz_y_salvo" = type text,
            #"fecha_de_pte_documentos" = type datetime,
            #"fecha_de_en_radicacion" = type datetime,
            #"fecha_de_pte_entrega_tp" = type datetime,
            #"fecha_de_finalizado" = type datetime,
            #"estado_actual" = type text,
            #"fecha_rechazo" = type datetime,
            #"motivo_rechazo" = type text,
            #"fecha_novedad_1" = type datetime,
            #"motivo_novedad_1" = type text,
            #"fecha_novedad_2" = type datetime,
            #"motivo_novedad_2" = type text,
            #"tipo_de_compra" = type text
        ],
        {}
    )
in
    Fuente
