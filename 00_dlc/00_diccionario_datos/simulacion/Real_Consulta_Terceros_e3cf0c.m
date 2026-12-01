let
    Servidor = Sql.Database("USCVMCPSCB-10\PSCNOMINABD3", "PSCService_DB"),
    Origen = Value.NativeQuery(Servidor, "SELECT DISTINCT#(lf)    st.FkTerceroClases,#(lf)    st.Apellido1,  #(lf)    st.Apellido2, #(lf)    st.NifCif,#(lf)    st.PkTerceros,#(lf)    st.Nombre AS Nombres,#(lf)    st.Sexo AS Genero,#(lf)    stc.Email AS Email_Corporativo#(lf)FROM PSCService_DB.dbo.spiga_terceros st#(lf)LEFT JOIN PSCService_DB.dbo.spiga_tercerosCorreos stc#(lf)    ON st.PkTerceros = stc.PkFkTerceros;", null, [EnableFolding = true])
in
    Origen
