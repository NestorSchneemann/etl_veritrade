# -*- coding: utf-8 -*-
"""
Created on Mon Jul 21 14:27:59 2025

@author: rmxnsc
"""

import pandas as pd

def extraer_datos(sentido, pais):
    df = pd.read_excel("D:\Documentos\_Informes\BD Veritrade\Datos Nuevos\\"+sentido+" "+pais+".xlsx")
    df.insert(0, 'BASE', sentido[:3]+pais[:3])
    return df


def elim_filas_metadatos (df):
    # Eliminar las primeras 4 filas que son basura
    df = df.iloc[4:].reset_index(drop=True)
    # Convertir primera fila en encabezado
    df.columns = df.iloc[0]
    df = df.iloc[1:].reset_index(drop=True)
    return df

EJEMPLO = extraer_datos("IMPORTACIONES", "ECUADOR")
