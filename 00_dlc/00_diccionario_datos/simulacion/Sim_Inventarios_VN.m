// Versión de práctica: estructura real del origen (catálogo de Athena o, si no está, censos); 0 filas. No contiene datos.
let
    Fuente = #table(
        type table [
            #"Ano_Periodo" = type text,
            #"Mes_Periodo" = type text,
            #"IdEmpresas" = type text,
            #"IdCentros" = type text,
            #"NombreEmpresa" = type text,
            #"NombreCentro" = type text,
            #"IdMarcas" = type text,
            #"IdGamas" = Int64.Type,
            #"NombreMarca" = type text,
            #"NombreGama" = type text,
            #"NombreModelo" = type text,
            #"vin" = type text,
            #"DescripcionCompraEstados" = type text,
            #"UsoDestino" = type text,
            #"valorcompra" = type number,
            #"CaseUnidadNegocio" = type text,
            #"FechaDeCorte" = type datetime,
            #"FechaFactura" = type datetime,
            #"Dias" = Int64.Type,
            #"Edad" = type text,
            #"pacto" = Int64.Type,
            #"IdSecciones" = type any,
            #"UltimaUbicacionVN" = type any,
            #"UbicacionVNFechaInventario" = type any,
            #"v2" = type any,
            #"ECS" = type any,
            #"Llave" = type any
        ],
        {}
    )
in
    Fuente
