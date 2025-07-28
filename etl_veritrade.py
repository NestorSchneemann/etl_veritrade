# -*- coding: utf-8 -*-
"""
Created on Mon Jul 28 15:16:59 2025

@author: rmxnsc
"""

import pandas as pd
import conexiones_bd as bd

# Cargar BD actualizada
df = bd.carga_bd("Veritrade", "VeritradeBD")

# Cargar lista de importadores y exportadores
generalidades = "D:\RIMAX\OneDrive - PLASTICOS RIMAX S.A.S\Documentos\Informes Veritrade\Generalidades Veritrade.xlsx"
Importadores = pd.read_excel(generalidades, sheet_name="Importadores")
Exportadores = pd.read_excel(generalidades, sheet_name="Exportadores")

# Cargar descripciones comerciales actuales
descripciones_comerciales = "D:\RIMAX\OneDrive - PLASTICOS RIMAX S.A.S\Documentos\Informes Veritrade\Descripciones Comerciales.xlsx"
desc1 = pd.read_excel(descripciones_comerciales, sheet_name="Descripciones Comerciales")
desc2 = pd.read_excel(descripciones_comerciales, sheet_name="Más Descripciones")
descripciones = pd.concat([desc1, desc2], ignore_index=True, sort=False)