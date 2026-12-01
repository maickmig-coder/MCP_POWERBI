// Versión de práctica: estructura real del origen (catálogo de Athena o, si no está, censos); 0 filas. No contiene datos.
let
    Fuente = #table(
        type table [
            #"FechaDeCorte" = type datetime,
            #"IdEmpresas" = Int64.Type,
            #"IdCentros" = Int64.Type,
            #"IdSecciones" = Int64.Type,
            #"NombreCentro" = type text,
            #"FechaAlta" = type datetime,
            #"FechaRecepcion" = type datetime,
            #"ImporteCompra" = type number,
            #"vin" = type text,
            #"Matricula" = type text,
            #"NombreMarca" = type text,
            #"NombreGama" = type text,
            #"NombreModelo" = type text,
            #"DescripcionEstadoCompra" = type text,
            #"NombreEmpresa" = type text,
            #"DiasStock" = Int64.Type,
            #"DescripcionCompraTipos" = type text,
            #"ImporteBI" = type number,
            #"CaseUnidadNegocio" = type text
        ],
        {}
    )
in
    Fuente
