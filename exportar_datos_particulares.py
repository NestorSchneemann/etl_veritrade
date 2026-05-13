# -*- coding: utf-8 -*-

import conexiones_bd as bd

# Cargar BD actualizadas
df_hechos = bd.carga_bd("veritrade_competencia")
df_dim_descripciones = bd.carga_bd("dim_productos")

# Límite de caracteres para la columna DESCRIPCION
df_hechos['DESCRIPCION'] = df_hechos['DESCRIPCION'].str[:254]
df_dim_descripciones['DESCRIPCION'] = df_dim_descripciones['DESCRIPCION'].str[:254]

# Limpieza de espacios duplicados, iniciales y finales de columnas de texto
df_hechos["DESCRIPCION"] = df_hechos["DESCRIPCION"].map(lambda x: ' '.join(x.split()) if isinstance(x, str) else x)
df_dim_descripciones["DESCRIPCION"] = df_dim_descripciones["DESCRIPCION"].map(lambda x: ' '.join(x.split()) if isinstance(x, str) else x)

# Eliminar duplicados de las tablas dimensiones
df_dim_descripciones = df_dim_descripciones.drop_duplicates(subset="DESCRIPCION")

# Join con dimensión Descripciones
join_hechos_descripciones = df_hechos.merge(df_dim_descripciones, on="DESCRIPCION", how="left", suffixes=("", "_Producto"))

# Conteo de filas sin identificar en tabla dimensiones Descripciones
nulos_descripciones = join_hechos_descripciones["LINEA"].isna().sum()
print("Valores nulos:", nulos_descripciones, "descripciones")

# Eliminación de filas con Decripción ya identificada
join_hechos_descripciones = join_hechos_descripciones[join_hechos_descripciones["LINEA"].isna()]

# Retiro de columnas que no son de interés
descripciones_foco = join_hechos_descripciones[["Competidor", "DESCRIPCION", "FOB", "CANTIDAD", "KG_NETOS"]]

# Agrupación de columnas clave y sumatoria de las numéricas.
descripciones_foco_agg = (
    descripciones_foco
        .groupby(["Competidor", "DESCRIPCION"], as_index=False)
        .agg({
            "FOB": "sum",
            "CANTIDAD": "sum",
            "KG_NETOS": "sum"
        })
)

# Creación de columnas de precio y peso unitario
descripciones_foco_agg["Precio unitario"] = descripciones_foco_agg["FOB"]/descripciones_foco_agg["CANTIDAD"]
descripciones_foco_agg["Peso unitario"] = descripciones_foco_agg["KG_NETOS"]/descripciones_foco_agg["CANTIDAD"]

# Eliminar duplicados de las tablas dimensiones
descripciones_foco_agg = descripciones_foco_agg.drop_duplicates(subset="DESCRIPCION")

descripciones_foco_agg = descripciones_foco_agg[["Competidor", "DESCRIPCION", "Precio unitario", "Peso unitario"]]

# Exportar a Excel
descripciones_foco_agg.to_excel("D:\RIMAX\OneDrive - PLASTICOS RIMAX S.A.S\Documentos\Informes Veritrade\descripciones_exportadores_foco.xlsx", index=False)