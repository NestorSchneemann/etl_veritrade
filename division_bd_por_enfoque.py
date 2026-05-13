# -*- coding: utf-8 -*-
"""
Created on Mon Jul 28 15:16:59 2025

SCRIPT PARA CREACIÓN DE BBDD HIJAS. NO SE DEBE UTILIZAR MÁS

Dado el tamaño de la BD, se hace necesario crear 2 BD hijas donde solo consideremos la información conocida, para informes puntuales:
    1. Productos: Se filtran y cargan únicamente los registros de comercio relacionado con productos identificados.
    2. Competencia: Se filtran y cargan solo los registros de Exportadores identificados.

@author: rmxnsc
"""

import pandas as pd
import conexiones_bd as bd

# Cargar BD actualizada
df_hechos = bd.carga_bd("veritrade")

# Cargar lista de importadores y exportadores
generalidades = "D:\RIMAX\OneDrive - PLASTICOS RIMAX S.A.S\Documentos\Informes Veritrade\Generalidades Veritrade.xlsx"
df_dim_importadores = pd.read_excel(generalidades, sheet_name="Importadores")
df_dim_exportadores =  bd.carga_bd("dim_exportadores")

# Cargar descripciones comerciales actuales
df_dim_descripciones = bd.carga_bd("dim_productos")

# Límite de caracteres para la columna DESCRIPCION
df_dim_descripciones['DESCRIPCION'] = df_dim_descripciones['DESCRIPCION'].str[:254]

# Renombrar columnas de tablas dimensiones
df_dim_importadores = df_dim_importadores.rename(columns={'Importador': 'IMPORTADOR'})

# Limpieza de espacios duplicados, iniciales y finales de columnas de texto
df_dim_importadores["IMPORTADOR"] = df_dim_importadores["IMPORTADOR"].map(lambda x: ' '.join(x.split()) if isinstance(x, str) else x)
df_dim_exportadores["EXPORTADOR"] = df_dim_exportadores["EXPORTADOR"].map(lambda x: ' '.join(x.split()) if isinstance(x, str) else x)
df_dim_descripciones["DESCRIPCION"] = df_dim_descripciones["DESCRIPCION"].map(lambda x: ' '.join(x.split()) if isinstance(x, str) else x)

# Eliminar duplicados de las tablas dimensiones
df_dim_exportadores = df_dim_exportadores.drop_duplicates(subset="EXPORTADOR")
df_dim_importadores = df_dim_importadores.drop_duplicates(subset="IMPORTADOR")
df_dim_descripciones = df_dim_descripciones.drop_duplicates(subset="DESCRIPCION")

# Validación de duplicados
duplicados_importadores = df_dim_importadores["IMPORTADOR"].duplicated().sum()
duplicados_exportadores = df_dim_exportadores["EXPORTADOR"].duplicated().sum()
duplicados_descripciones = df_dim_descripciones["DESCRIPCION"].duplicated().sum()
print("Duplicados:", duplicados_exportadores, "exportadores,", duplicados_importadores, "importadores y", duplicados_descripciones, "descripciones")

# Join con dimensión Importadores
df_hechos = df_hechos.merge(df_dim_importadores, on="IMPORTADOR", how="left")
# Join con dimensión Exportadores
df_hechos = df_hechos.merge(df_dim_exportadores, on="EXPORTADOR", how="left")
# Join con dimensión Descripciones
df_hechos = df_hechos.merge(df_dim_descripciones, on="DESCRIPCION", how="left", suffixes=("", "_Producto"))

# Conteo de valores nulos
nulos_exportador = df_hechos["Competidor"].isna().sum()
nulos_descripciones = df_hechos["LINEA"].isna().sum()
print("Valores nulos:", nulos_exportador, "exportadores y", nulos_descripciones, "descripciones")

# Filtro de nulos en Exportador para construcción de nueva BD
df_hechos_exportadores = df_hechos.copy()
df_hechos_exportadores = df_hechos_exportadores.dropna(subset=["Competidor"])

# Exportación de lista de Importadores nuevos para diccionario
importadores_nuevos = df_hechos_exportadores.copy()
importadores_nuevos = importadores_nuevos[importadores_nuevos["Nombre Importador"].isna()]
importadores_nuevos.to_excel("D:\RIMAX\OneDrive - PLASTICOS RIMAX S.A.S\Documentos\Informes Veritrade\importadores_nuevos_veritrade.xlsx", index=False)

"""
Carga a BD hijas (segmentadas para informes)

OJO! Solo se puede cargar una vez se haya actualizado la hoja de importadores (¿Esto aun aplica?)
 
"""

columnas_clave = ["BASE", "ORIGEN", "DESTINO", "EXPORTADOR", "Competidor", "IMPORTADOR", "FOB", "CANTIDAD",
                  "KG_NETOS", "PARTIDA", "ADUANA", "DESCRIPCION", "FECHA", "MARCA", "Nombre Importador",
                  "País Origen", "LINEA", "FAMILIA", "CATEGORIA", "SUBCATEGORIA", "GRUPO"]

# Append a BD transformada y filtrada por marcas identificadas
bd.get_engine()
df_a_insertar = df_hechos_exportadores.drop(columns=["AÑO", "MES"], errors="ignore")
bd.insertar_sin_duplicados(df_a_insertar, "veritrade_competencia", columnas_clave)

# Filtro de nulos en Descripcion para construcción de nueva BD
df_hechos_productos = df_hechos.dropna(subset=["LINEA"])

# Append a BD transformada y filtrada por productos identificados
df_prod_a_insertar = df_hechos_productos.drop(columns=["AÑO", "MES"], errors="ignore")
       
