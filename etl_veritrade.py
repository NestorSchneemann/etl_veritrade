# -*- coding: utf-8 -*-
"""
Created on Mon Jul 28 15:16:59 2025

@author: rmxnsc
"""

import pandas as pd
import conexiones_bd as bd

# Cargar BD actualizada
df_hechos = bd.carga_bd("veritrade")

# Cargar lista de importadores y exportadores
generalidades = "D:\RIMAX\OneDrive - PLASTICOS RIMAX S.A.S\Documentos\Informes Veritrade\Generalidades Veritrade.xlsx"
df_dim_importadores = pd.read_excel(generalidades, sheet_name="Importadores")
df_dim_exportadores = pd.read_excel(generalidades, sheet_name="Exportadores")
df_dim_exportadores = df_dim_exportadores[['Embarcador / Exportador', 'Competidor', 'País Origen']]

# Cargar descripciones comerciales actuales
descripciones_comerciales = "D:\RIMAX\OneDrive - PLASTICOS RIMAX S.A.S\Documentos\Informes Veritrade\Descripciones Comerciales.xlsx"
desc1 = pd.read_excel(descripciones_comerciales, sheet_name="Descripciones Comerciales")
desc2 = pd.read_excel(descripciones_comerciales, sheet_name="Más Descripciones")
df_dim_descripciones = pd.concat([desc1, desc2], ignore_index=True, sort=False)
df_dim_descripciones = df_dim_descripciones[['DESCRIPCION', 'LINEA', 'FAMILIA', 'CATEGORIA', 'SUBCATEGORIA', 'GRUPO']]

# Límite de caracteres para la columna DESCRIPCION
df_dim_descripciones['DESCRIPCION'] = df_dim_descripciones['DESCRIPCION'].str[:254]
# Renombrar columnas de tablas dimensiones
df_dim_exportadores = df_dim_exportadores.rename(columns={'Embarcador / Exportador': 'EXPORTADOR'})
df_dim_importadores = df_dim_importadores.rename(columns={'Importador': 'IMPORTADOR'})

# Limpieza de espacios duplicados, iniciales y finales de columnas de texto
df_dim_importadores["IMPORTADOR"] = df_dim_importadores["IMPORTADOR"].map(lambda x: ' '.join(x.split()) if isinstance(x, str) else x)
df_dim_exportadores["EXPORTADOR"] = df_dim_exportadores["EXPORTADOR"].map(lambda x: ' '.join(x.split()) if isinstance(x, str) else x)
df_dim_descripciones["DESCRIPCION"] = df_dim_descripciones["DESCRIPCION"].map(lambda x: ' '.join(x.split()) if isinstance(x, str) else x)

# Eliminar duplicados de las tablas dimensiones
df_dim_exportadores = df_dim_exportadores.drop_duplicates(subset="EXPORTADOR")
df_dim_importadores = df_dim_importadores.drop_duplicates(subset="IMPORTADOR")
df_dim_descripciones = df_dim_descripciones.drop_duplicates(subset="DESCRIPCION")

# Validaición de duplicados
duplicados_importadores = df_dim_importadores["IMPORTADOR"].duplicated().sum()
duplicados_exportadores = df_dim_exportadores["EXPORTADOR"].duplicated().sum()
duplicados_descripciones = df_dim_descripciones["DESCRIPCION"].duplicated().sum()
print("Duplicados: ", duplicados_exportadores, " exportadores, ", duplicados_importadores, " importadores y ", duplicados_descripciones, " descripciones")

# Join con dimensión Importadores
df_hechos = df_hechos.merge(df_dim_importadores, on="IMPORTADOR", how="left")

# Join con dimensión Exportadores
df_hechos = df_hechos.merge(df_dim_exportadores, on="EXPORTADOR", how="left")

# Join con dimensión Descripciones
df_hechos = df_hechos.merge(df_dim_descripciones, on="DESCRIPCION", how="left", suffixes=("", "_Producto"))

