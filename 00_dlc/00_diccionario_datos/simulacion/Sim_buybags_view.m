// Versión de práctica: estructura real del origen (catálogo de Athena o, si no está, censos); 0 filas. No contiene datos.
let
    Fuente = #table(
        type table [
            #"id" = type number,
            #"plate" = type text,
            #"sede" = type text,
            #"id_empresa" = Int64.Type,
            #"id_centro" = Int64.Type,
            #"id_line" = type text,
            #"created_at" = type datetime,
            #"adviser_name" = type text,
            #"adviser_document" = type text,
            #"adviser_email" = type text,
            #"buyer_name" = type text,
            #"buyer_document" = type text,
            #"standard" = type text,
            #"first_quote_date" = type datetime,
            #"expertise_date" = type datetime,
            #"state" = type text,
            #"state_date" = type datetime,
            #"last_quote_date" = type datetime,
            #"centro" = type text,
            #"estimated_expertise_value" = type number,
            #"expertise_description" = type text
        ],
        {}
    )
in
    Fuente
