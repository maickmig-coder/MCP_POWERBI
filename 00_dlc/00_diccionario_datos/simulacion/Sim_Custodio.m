// Versión de práctica: estructura real del origen (catálogo de Athena o, si no está, censos); 0 filas. No contiene datos.
let
    Fuente = #table(
        type table [
            #"FechaAsiento" = type datetime,
            #"fechadecorte" = type datetime,
            #"FechaAlta" = type datetime,
            #"IdEmpresas" = Int64.Type,
            #"IdSecciones" = Int64.Type,
            #"nombreempresa" = type text,
            #"IdCentros" = Int64.Type,
            #"NombreCentro" = type text,
            #"IdMarcas" = Int64.Type,
            #"NombreMarca" = type text,
            #"IdGamas" = Int64.Type,
            #"NombreGama" = type text,
            #"NombreModelo" = type text,
            #"CodModelo" = type text,
            #"vin" = type text,
            #"PrecioCompra" = type number,
            #"PrecioVenta" = type number,
            #"DescripcionEstadoCompra" = type text,
            #"ConteoCustodio" = Int64.Type,
            #"CaseUnidadNegocio" = type text
        ],
        {}
    )
in
    Fuente
