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


import conexiones_bd as bd
from psycopg2.extras import execute_values

def actualizar_tabla_dimension(df, tabla, columnas_actualizar, id_col, schema='public'):
    """
    Actualiza columnas específicas de una tabla en PostgreSQL usando los IDs del DataFrame.
    Usa SQLAlchemy engine y psycopg2 debajo del capó.

    :param df: DataFrame con la columna ID y las columnas a actualizar
    :param tabla: Nombre de la tabla en la BD
    :param columnas_actualizar: Lista de columnas a actualizar (no incluye el ID)
    :param id_col: Nombre de la columna que es el identificador
    :param schema: Esquema donde se encuentra la tabla
    """
    # Obtener engine desde función
    engine = bd.get_engine()
    conn = engine.raw_connection()
    cursor = conn.cursor()

    # Columnas a usar
    columnas_set = ", ".join([f"{col} = data.{col}" for col in columnas_actualizar])
    all_cols = [id_col] + columnas_actualizar

    # SQL con FROM (VALUES)
    sql = f"""
    UPDATE {schema}.{tabla} AS target
    SET {columnas_set}
    FROM (VALUES %s) AS data({', '.join(all_cols)})
    WHERE target.{id_col} = data.{id_col}
    """

    # Datos como lista de tuplas
    values = [tuple(row[col] for col in all_cols) for _, row in df.iterrows()]

    # Ejecutar
    execute_values(cursor, sql, values)
    conn.commit()
    cursor.close()
    conn.close()
    print("✅ Actualización completada con SQLAlchemy engine.")