# -*- coding: utf-8 -*-
"""
Created on Mon Jul 28 15:16:59 2025

@author: rmxnsc
"""

import pandas as pd
import conexiones_bd as bd

df = bd.carga_bd("Veritrade", "VeritradeBD")

Importadores = pd.read_excel("D:\RIMAX\OneDrive - PLASTICOS RIMAX S.A.S\Documentos\Informes Veritrade\Generalidades Veritrade.xlsx")