let
    Origen = SharePoint.Files("https://casatoro2.sharepoint.com/sites/BellpiData/"),
    Nav1_Finandina_xlsx = Origen{[Name="Finandina.xlsx",#"Folder Path"="https://casatoro2.sharepoint.com/sites/BellpiData/Documentos compartidos/Fuentes de datos/"]}[Content],
    Nav2_BD2 = Nav1_Finandina_xlsx{[Item="BD2",Kind="Sheet"]}[Data]
in
    Nav2_BD2
