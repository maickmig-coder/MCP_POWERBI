let
    Origen = AmazonAthena.Databases("Athena_ODBC2", null, []),
    Nav1_AwsDataCatalog = Origen{[Name="AwsDataCatalog",Kind="Database"]}[Data],
    Nav2_runt = Nav1_AwsDataCatalog{[Name="runt",Kind="Schema"]}[Data],
    Nav3_runt_final = Nav2_runt{[Name="runt_final",Kind="Table"]}[Data]
in
    Nav3_runt_final
