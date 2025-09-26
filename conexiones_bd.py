# -*- coding: utf-8 -*-
"""
Created on Mon Jul 28 10:28:50 2025

Este script de soporte contiene funciones relacionadas con la base de datos:
    1. Credenciales básicos y conexiones.
    2. "insertar_sin_duplicados": Left Joint para actualizxar Base de Datos crudos. Crea la tabla si esta no existe.
    3. carga_bd: Para abrir la BD en otros módulos.

@author: rmxnsc
"""

import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

# ============================
# 1. Cargar variables de entorno
# ============================
load_dotenv()  # Lee el archivo .env

DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

# ============================
# 2. Función para conexión
# ============================
def get_engine():
    db_url = f"postgresql+psycopg2://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    return create_engine(db_url)

# ============================
# 3. Función principal
# ============================
def insertar_sin_duplicados(df, tabla, columnas_clave, schema=None):
    """
    Inserta datos en una tabla PostgreSQL evitando duplicados.
    
    :param df: DataFrame con los datos nuevos
    :param tabla: Nombre de la tabla en la BD
    :param columnas_clave: Lista de columnas que definen un registro único
    :param schema: Schema donde está la tabla (por defecto None = public)
    """
    engine = get_engine()
    
    # Construir referencia completa a la tabla con el esquema si aplica
    if schema:
        full_table = f'{schema}."{tabla}"'
    else:
        full_table = f'"{tabla}"'
    
    # Leer la tabla existente
    try:
        df_existente = pd.read_sql(f"SELECT * FROM {full_table}", engine)
        print(f"Registros existentes: {len(df_existente)}")
    except Exception as e:
        print(f"La tabla no existe o está vacía: {e}")
        df_existente = pd.DataFrame()
    
    # Si hay datos existentes, hacemos merge para filtrar duplicados
    if not df_existente.empty:
        # Asegurar compatibilidad de tipos en las columnas clave
        for col in columnas_clave:
            if col in df.columns and df[col].dtype == 'object':
                try:
                    df[col] = pd.to_datetime(df[col], errors='ignore')
                except Exception:
                    pass
            if col in df_existente.columns and df_existente[col].dtype == 'object':
                try:
                    df_existente[col] = pd.to_datetime(df_existente[col], errors='ignore')
                except Exception:
                    pass
        df_merge = df.merge(df_existente, on=columnas_clave, how='left', indicator=True)
        df_para_insertar = df_merge[df_merge['_merge'] == 'left_only']
        df_para_insertar = df_para_insertar[df.columns]  # Mantener solo columnas originales
    else:
        df_para_insertar = df
    
    print(f"Registros a insertar: {len(df_para_insertar)}")
    
    if not df_para_insertar.empty:
        df_para_insertar.to_sql(tabla, engine, schema=schema, if_exists='append', index=False)
        print("✅ Datos insertados correctamente.")
    else:
        print("⚠ No hay registros nuevos para insertar.")
        
        
def carga_bd(tabla):
    engine = get_engine()
    
    # Leer la tabla existente
    try:
        df_existente = pd.read_sql(f"SELECT * FROM {tabla}", engine)
        print(f"Registros existentes: {len(df_existente)}")
    except Exception as e:
        print(f"La tabla no existe o está vacía: {e}")
        df_existente = pd.DataFrame()
    
    return df_existente