// Versión de práctica: estructura real del origen (catálogo de Athena o, si no está, censos); 0 filas. No contiene datos.
let
    Fuente = #table(
        type table [
            #"CodEmpresa" = type text,
            #"NombreEmpresa" = type text,
            #"CodCentro" = type text,
            #"NombreCentro" = type text,
            #"CodSeccion" = type text,
            #"NombreSeccion" = type text,
            #"CodUnidadNegocio" = type text,
            #"NombreUnidadNegocio" = type text,
            #"NombreEmp-Centro" = type text,
            #"NombreECSeccion" = type text,
            #"ECS" = type text,
            #"CodMarca" = type text,
            #"NombreMarca" = type text,
            #"NombreECUnidadNegocio" = type text,
            #"CUnidadNegocio" = type text,
            #"NCCentro" = type text,
            #"NCMarcas" = type text,
            #"NCGerencias" = type text,
            #"Sigla" = type text,
            #"LlaveLim" = type text,
            #"MJ" = type text,
            #"Permisos_Marcas" = type text,
            #"Columna" = type any
        ],
        {}
    )
in
    Fuente
