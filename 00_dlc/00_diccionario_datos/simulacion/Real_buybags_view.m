let
    Origen = AmazonAthena.Databases("Athena_ODBC2", null, []),
    Nav1_AwsDataCatalog = Origen{[Name="AwsDataCatalog",Kind="Database"]}[Data],
    Nav2_batuu_backend_db = Nav1_AwsDataCatalog{[Name="batuu_backend_db",Kind="Schema"]}[Data],
    Nav3_buybags_view = Nav2_batuu_backend_db{[Name="buybags_view",Kind="Table"]}[Data]
in
    Nav3_buybags_view
