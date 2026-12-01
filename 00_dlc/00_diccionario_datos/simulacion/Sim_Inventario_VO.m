// Versión de práctica: estructura real del origen (catálogo de Athena o, si no está, censos); 0 filas. No contiene datos.
let
    Fuente = #table(
        type table [
            #"Ano_Periodo" = type text,
            #"Mes_Periodo" = type text,
            #"IdEmpresas" = Int64.Type,
            #"NombreEmpresa" = type text,
            #"IdMarcas" = Int64.Type,
            #"IdGamas" = Int64.Type,
            #"NombreGama" = type text,
            #"Matricula" = type text,
            #"NombreModelo" = type text,
            #"FechaDeCorte" = type datetime,
            #"FechaFactura" = type datetime,
            #"Dias" = Int64.Type,
            #"Edad" = type text,
            #"pacto" = Int64.Type,
            #"IdCentros" = Int64.Type,
            #"NombreCentro" = type text,
            #"NombreMarca" = type text,
            #"NombreCentro_UDN" = type text,
            #"CodCentro_UDN" = type text,
            #"vin" = type text,
            #"DescripcionCompraEstados" = type text,
            #"CaseUnidadNegocio" = type text,
            #"UsoDestino" = type text,
            #"valorCompra" = type number,
            #"NuevaUbicacionReserva" = type text,
            #"IdSecciones" = type any,
            #"UltimaUbicacionVN" = type any,
            #"UbicacionVNFechaInventario" = type any,
            #"ECS" = type any,
            #"Llave" = type any
        ],
        {}
    )
in
    Fuente
