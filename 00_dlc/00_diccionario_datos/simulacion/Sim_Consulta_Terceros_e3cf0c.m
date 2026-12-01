// Versión de práctica: estructura real del origen (catálogo de Athena o, si no está, censos); 0 filas. No contiene datos.
let
    Fuente = #table(
        type table [
            #"FkTerceroClases" = type text,
            #"NifCif" = type text,
            #"PkTerceros" = type text,
            #"Nombres" = type text,
            #"Genero" = type text,
            #"Email_Corporativo" = type text,
            #"Apellido1" = type any,
            #"Apellido2" = type any
        ],
        {}
    )
in
    Fuente
