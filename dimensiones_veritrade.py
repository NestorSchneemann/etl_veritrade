# -*- coding: utf-8 -*-
"""
Created on Fri Sep 26 14:54:13 2025

Para actualizar las BD Dimensiones una vez se hayan revisado los diccionarios.

@author: rmxnsc
"""

import pandas as pd
import conexiones_bd as bd

# Cargar archivos de diccionarios
df_exportadores = pd.read_excel("D:\RIMAX\OneDrive - PLASTICOS RIMAX S.A.S\Documentos\Informes Veritrade\exportadores_nuevos_veritrade.xlsx")
columnas_clave = ["EXPORTADOR", "Competidor", "País Origen"]

df_descripciones = pd.read_excel("D:\RIMAX\OneDrive - PLASTICOS RIMAX S.A.S\Documentos\Informes Veritrade\descripciones_nuevas_veritrade.xlsx")
df_descripciones_final = df_descripciones[["DESCRIPCION", "LINEA", "FAMILIA", "CATEGORIA", "SUBCATEGORIA", "GRUPO"]]
columnas_descripciones = ["DESCRIPCION", "LINEA", "FAMILIA", "CATEGORIA", "SUBCATEGORIA", "GRUPO", "NOMBRE DE MARCA"]

# Append a tabla de PostgreSQL
bd.get_engine()
bd.insertar_sin_duplicados(df_exportadores, "dim_exportadores", columnas_clave)
bd.insertar_sin_duplicados(df_descripciones_final, "dim_productos", columnas_descripciones)


# FIN


""" Script para actualizar columnas en registros que ya se encuentren en la tabla dimensión productos de PostgreSQL """
""" Primero se eliminan los registros anteriores """

df_desc_actualizada = pd.read_excel("D:\Documentos\descripciones_exportadores_foco.xlsx")
tabla_desc = bd.carga_bd("dim_productos")
# columnas_actualizar = ["LINEA", "FAMILIA", "GRUPO"]
id_col = "DESCRIPCION"

import Veritraidor as soporte

df_desc_actualizada["NOMBRE DE MARCA"] = df_desc_actualizada["NOMBRE DE MARCA"].astype(str)
print(df_desc_actualizada.dtypes)

bd.get_engine()
soporte.eliminar_por_ids(df_desc_actualizada, 'dim_productos', id_col)

""" Ahora se ingresan nuevamente esos registros """
columnas_descripciones = ["DESCRIPCION", "LINEA", "FAMILIA", "CATEGORIA", "SUBCATEGORIA", "NOMBRE DE MARCA", "GRUPO"]
bd.insertar_sin_duplicados(df_desc_actualizada, "dim_productos", columnas_descripciones)
