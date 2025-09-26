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
columnas_descripciones =[]

# Append a tabla de PostgreSQL
bd.get_engine()
bd.insertar_sin_duplicados(df_exportadores, "dim_exportadores", columnas_clave)
bd.insertar_sin_duplicados(df_descripciones, "dim_productos", columnas_descripciones)