let
    Origen = PowerPlatform.Dataflows(null),
    Nav1_workspaces = Origen{[Id="Workspaces"]}[Data],
    Nav2_workspace = Nav1_workspaces{[workspaceId="b2ee365d-2f16-431d-a22b-a3d39f915104"]}[Data],
    Nav3_dataflow = Nav2_workspace{[dataflowId="b6a86eb7-0a71-4ced-9fa8-c73e818d8701"]}[Data],
    Nav4_vw_UnidadDeNegocio = Nav3_dataflow{[entity="vw_UnidadDeNegocio",version=""]}[Data]
in
    Nav4_vw_UnidadDeNegocio
