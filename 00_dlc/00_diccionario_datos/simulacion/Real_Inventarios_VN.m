let
    Origen = PowerPlatform.Dataflows(null),
    Nav1_workspaces = Origen{[Id="Workspaces"]}[Data],
    Nav2_workspace = Nav1_workspaces{[workspaceId="b2ee365d-2f16-431d-a22b-a3d39f915104"]}[Data],
    Nav3_dataflow = Nav2_workspace{[dataflowId="b8a56a41-261b-47ff-8085-1fc406ba92de"]}[Data],
    Nav4_Inventarios_VN = Nav3_dataflow{[entity="Inventarios_VN",version=""]}[Data]
in
    Nav4_Inventarios_VN
