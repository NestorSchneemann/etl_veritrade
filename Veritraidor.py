# -*- coding: utf-8 -*-
"""
Created on Mon Jul 21 14:27:59 2025

Script soporte con funciones ETL para Veritrade:
    1. Extracción de datos nuevos recién descargados.
    2. insertar_columnas: se agregan columnas necesarias para mantener el standard de la BD.
    3. elim_filas_metadatos: Los archivos xlsx descargados de Veritrade traen las primeras 4 filas de resumen de filtros. Se deben quitar.

@author: rmxnsc
"""

import pandas as pd

def extraer_datos(sentido, pais):
    df = pd.read_excel("D:\Documentos\_Informes\BD Veritrade\Datos Nuevos\\"+sentido+" "+pais+".xlsx")
    return df 


def insertar_columnas(df, sentido, pais):
    # Insertar columna BASE al principio. Para trazabilidad
    df.insert(0, 'BASE', sentido[:3]+pais[:3])
    
    # Insertar columna ORIGEN para exportaciones y DESTINO para importaciones. Para estandarizar
    if sentido == "IMPORTACIONES":
        df.insert(1, 'DESTINO', pais)
    else:
        df.insert(1, 'ORIGEN', pais)
    return df


def elim_filas_metadatos (df):
    # Eliminar las primeras 4 filas que son basura
    df = df.iloc[4:].reset_index(drop=True)
    # Convertir primera fila en encabezado
    df.columns = df.iloc[0]
    df = df.iloc[1:].reset_index(drop=True)
    return df

EJEMPLO = extraer_datos("EXPORTACIONES", "MEXICO")
