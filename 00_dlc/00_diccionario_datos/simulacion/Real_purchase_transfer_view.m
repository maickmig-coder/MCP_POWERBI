let
    Origen = AmazonAthena.Databases("Athena_ODBC2", null, []),
    Nav1_AwsDataCatalog = Origen{[Name="AwsDataCatalog",Kind="Database"]}[Data],
    Nav2_alaris_db = Nav1_AwsDataCatalog{[Name="alaris_db",Kind="Schema"]}[Data],
    Nav3_purchase_transfer_view = Nav2_alaris_db{[Name="purchase_transfer_view",Kind="Table"]}[Data]
in
    Nav3_purchase_transfer_view
