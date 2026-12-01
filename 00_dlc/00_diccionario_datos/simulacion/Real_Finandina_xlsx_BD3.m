let
    Origen = SharePoint.Files("https://casatoro2.sharepoint.com/sites/BellpiData/"),
    Nav1_Finandina_xlsx = Origen{[Name="Finandina.xlsx",#"Folder Path"="https://casatoro2.sharepoint.com/sites/BellpiData/Documentos compartidos/Fuentes de datos/"]}[Content],
    Nav2_BD3 = Nav1_Finandina_xlsx{[Item="BD3",Kind="Sheet"]}[Data]
in
    Nav2_BD3
