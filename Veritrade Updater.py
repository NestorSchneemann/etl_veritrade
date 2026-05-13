# -*- coding: utf-8 -*-
"""
Created on Tue Jul 22 08:59:29 2025

Este Script sirve para anexar los datos nuevos recién descargados a la Base de Datos Crudos.
Al final se hace distinguen los productos y exportadores nuevos que no se encuentran identificados en los respectivos diccionarios
y se exportan en excel para que se incluyan en estos.

@author: rmxnsc
"""

import pandas as pd
import Veritraidor as soporte
from unidecode import unidecode
   
# Extracción de Dataframes, limpieza y renombre de encabezados particulares
IMPCHI = soporte.extraer_datos("IMPORTACIONES", "CHILE")
IMPCHI = soporte.insertar_columnas(IMPCHI, "IMPORTACIONES", "CHILE")
IMPCHI = IMPCHI.map(lambda x: unidecode(x) if isinstance(x, str) else x)
IMPCHI = IMPCHI[~IMPCHI['Pais de Origen'].isin(['ECUADOR', 'PERU', 'MEXICO'])]
IMPCHI = IMPCHI.rename(columns={'Marca': 'Exportador',
                                'Pais de Origen': 'ORIGEN',
                                'Qty 1': 'Kg Neto',
                                'Qty 2': 'CANTIDAD'})


IMPCOL = soporte.extraer_datos("IMPORTACIONES", "COLOMBIA")
IMPCOL = soporte.elim_filas_metadatos(IMPCOL)
IMPCOL = soporte.insertar_columnas(IMPCOL, "IMPORTACIONES", "COLOMBIA")
IMPCOL = IMPCOL.map(lambda x: unidecode(x) if isinstance(x, str) else x)
IMPCOL = IMPCOL[~IMPCOL['Pais de Origen'].isin(['ECUADOR', 'PERU', 'MEXICO'])]
IMPCOL = IMPCOL.rename(columns={'Qty': 'CANTIDAD',
                                'Pais de Origen': 'ORIGEN'})


IMPECU = soporte.extraer_datos("IMPORTACIONES", "ECUADOR")
IMPECU = soporte.insertar_columnas(IMPECU, "IMPORTACIONES", "ECUADOR")
IMPECU = IMPECU.map(lambda x: unidecode(x) if isinstance(x, str) else x)
IMPECU = IMPECU.rename(columns={'Pais de Origen': 'ORIGEN',
                                'Qty': 'CANTIDAD'})


IMPMEX = soporte.extraer_datos("IMPORTACIONES", "MEXICO")
IMPMEX = soporte.insertar_columnas(IMPMEX, "IMPORTACIONES", "MEXICO")
IMPMEX = IMPMEX.map(lambda x: unidecode(x) if isinstance(x, str) else x)
IMPMEX = IMPMEX[~IMPMEX['País Origen'].isin(['ECUADOR', 'PERU'])]
IMPMEX = IMPMEX.rename(columns={'Qty 2': 'CANTIDAD',
                                'País Origen': 'ORIGEN',
                                'Qty 1': 'Kg Neto',
                                'Descripción Comercial': 'Descripcion Comercial',
                                'U$ Valor Tot': 'U$ FOB Tot'})


IMPMEX2 = soporte.extraer_datos("IMPORTACIONES", "MEXICO2")
IMPMEX2 = soporte.insertar_columnas(IMPMEX2, "IMPORTACIONES", "MEXICO")
IMPMEX2 = IMPMEX2.map(lambda x: unidecode(x) if isinstance(x, str) else x)
IMPMEX2 = IMPMEX2[~IMPMEX2['País Origen'].isin(['ECUADOR', 'PERU'])]
IMPMEX2 = IMPMEX2.rename(columns={'Qty 2': 'CANTIDAD',
                                'País Origen': 'ORIGEN',
                                'Qty 1': 'Kg Neto',
                                'Descripción Comercial': 'Descripcion Comercial',
                                'U$ Valor Tot': 'U$ FOB Tot'})


IMPPER = soporte.extraer_datos("IMPORTACIONES", "PERU")
IMPPER = soporte.insertar_columnas(IMPPER, "IMPORTACIONES", "PERU")
IMPPER = IMPPER.map(lambda x: unidecode(x) if isinstance(x, str) else x)
IMPPER = IMPPER[~IMPPER['Pais de Origen'].isin(['ECUADOR'])]
IMPPER = IMPPER.rename(columns={'Qty 2': 'CANTIDAD',
                                'Pais de Origen': 'ORIGEN',
                                'Embarcador / Exportador': 'Exportador'})



EXPCHI = soporte.extraer_datos("EXPORTACIONES", "CHILE")
EXPCHI = soporte.elim_filas_metadatos(EXPCHI)
EXPCHI = soporte.insertar_columnas(EXPCHI, "EXPORTACIONES", "CHILE")
EXPCHI = EXPCHI.map(lambda x: unidecode(x) if isinstance(x, str) else x)
EXPCHI = EXPCHI[~EXPCHI['Pais de Destino'].isin(['ECUADOR', 'PERU', 'MEXICO', 'COLOMBIA'])]
EXPCHI = EXPCHI.rename(columns={'Qty': 'Kg Neto',
                                'Pais de Destino': 'DESTINO'})


EXPCOL = soporte.extraer_datos("EXPORTACIONES", "COLOMBIA")
EXPCOL = soporte.elim_filas_metadatos(EXPCOL)
EXPCOL = soporte.insertar_columnas(EXPCOL, "EXPORTACIONES", "COLOMBIA")
EXPCOL = EXPCOL.map(lambda x: unidecode(x) if isinstance(x, str) else x)
EXPCOL = EXPCOL[~EXPCOL['Pais de Destino'].isin(['ECUADOR', 'PERU', 'MEXICO', 'CHILE'])]
EXPCOL = EXPCOL.rename(columns={'Qty': 'CANTIDAD',
                                'Pais de Destino': 'DESTINO'})


EXPECU = soporte.extraer_datos("EXPORTACIONES", "ECUADOR")
EXPECU = soporte.elim_filas_metadatos(EXPECU)
EXPECU = soporte.insertar_columnas(EXPECU, "EXPORTACIONES", "ECUADOR")
EXPECU = EXPECU.map(lambda x: unidecode(x) if isinstance(x, str) else x)
EXPECU = EXPECU.rename(columns={'Qty': 'CANTIDAD',
                                'Pais de Destino': 'DESTINO'})



EXPMEX = soporte.extraer_datos("EXPORTACIONES", "MEXICO")
EXPMEX = soporte.insertar_columnas(EXPMEX, "EXPORTACIONES", "MEXICO")
EXPMEX = EXPMEX.map(lambda x: unidecode(x) if isinstance(x, str) else x)
EXPMEX = EXPMEX[~EXPMEX['País Destino'].isin(['ECUADOR', 'PERU'])]
EXPMEX = EXPMEX.rename(columns={'Qty 1': 'Kg Neto',
                                'Qty 2': 'CANTIDAD',
                                'País Destino': 'DESTINO',
                                'Descripción Comercial': 'Descripcion Comercial',
                                'U$ Valor Tot': 'U$ FOB Tot'})


"""
# EXPMEX2 se utiliza cuando la descarga de partidas menores sale en formato con metadatos. Cuando no haya, se debe comentar las líneas 99-108
EXPMEX2 = soporte.extraer_datos("EXPORTACIONES", "MEXICO2")
EXPMEX2 = soporte.elim_filas_metadatos(EXPMEX2)
EXPMEX2 = soporte.insertar_columnas(EXPMEX2, "EXPORTACIONES", "MEXICO")
EXPMEX2 = EXPMEX2[~EXPMEX2['País Destino'].isin(['ECUADOR', 'PERU'])]
EXPMEX2 = EXPMEX2.rename(columns={'Qty 1': 'Kg Neto',
                                  'Qty 2': 'CANTIDAD',
                                  'País Destino': 'DESTINO',
                                  'Descripción Comercial': 'Descripcion Comercial',
                                  'U$ Valor Tot': 'U$ FOB Tot'})
"""


EXPPER = soporte.extraer_datos("EXPORTACIONES", "PERU")
EXPPER = soporte.elim_filas_metadatos(EXPPER)
EXPPER = soporte.insertar_columnas(EXPPER, "EXPORTACIONES", "PERU")
EXPPER = EXPPER.map(lambda x: unidecode(x) if isinstance(x, str) else x)
EXPPER = EXPPER[~EXPPER['Pais de Destino'].isin(['ECUADOR'])]
EXPPER = EXPPER.rename(columns={'Qty 1': 'CANTIDAD',
                                'Pais de Destino': 'DESTINO'})



# Unir Dataframes // Si no hay IMPEX2 o EXPMEX2, hay que quitar esta df de la línea 104
dfs = [IMPCHI, IMPCOL, IMPECU, IMPMEX, IMPMEX2, IMPPER, EXPCHI, EXPCOL, EXPECU, EXPMEX, EXPPER]
df_consolidado = pd.concat(dfs, ignore_index=True, sort=False)

# Renombrar encabezados comunes
df_consolidado = df_consolidado.rename(columns={'Importador': 'IMPORTADOR',
                                'Exportador': 'EXPORTADOR',
                                'U$ FOB Tot': 'FOB',
                                'Kg Neto': 'KG_NETOS',
                                'Fecha': 'FECHA',
                                'Partida Aduanera': 'PARTIDA',
                                'Descripcion de la Partida Aduanera': 'ADUANA',
                                'Descripcion Comercial': 'DESCRIPCION'})

# Selección de columnas requeridas
df_final = df_consolidado[['BASE', 'ORIGEN', 'DESTINO', 'EXPORTADOR', 'IMPORTADOR',
                          'FOB', 'CANTIDAD', 'KG_NETOS', 'PARTIDA', 'ADUANA', 'DESCRIPCION', 'FECHA']]

# Limpieza de tildes, se usa en líneas anteriores por el filtro de precedencia ORIGEN/DESTINO.
df_final = df_final.map(lambda x: unidecode(x) if isinstance(x, str) else x)

# Límite de caracteres para la columna DESCRIPCION
df_final['DESCRIPCION'] = df_final['DESCRIPCION'].str[:254]
df_final['PARTIDA'] = df_final['PARTIDA'].astype(str)

# Limpieza de espacios duplicados, iniciales y finales de columnas de texto
columnas_texto = ['ORIGEN', 'DESTINO', 'EXPORTADOR', 'IMPORTADOR', 'ADUANA', 'PARTIDA', 'DESCRIPCION']
for columna in columnas_texto:
    df_final[columna] = df_final[columna].map(lambda x: ' '.join(x.split()) if isinstance(x, str) else x)
    
# Convierte 'Cantidad' a numérico; los no válidos se vuelven NaN
columnas_numericas = ['CANTIDAD', 'FOB', 'KG_NETOS']

for col in columnas_numericas:
    df_final[col] = pd.to_numeric(df_final[col], errors='coerce')

# errores → NaT
df_final['FECHA'] = pd.to_datetime(df_final['FECHA'], errors='coerce')

# Elimina filas con fechas inválidas
df_final = df_final.dropna(subset=['FECHA'])

"""

Actualizar a la Base de Datos PostgreSQL

"""

columnas_clave = ["BASE", "PARTIDA", "ORIGEN", "DESTINO", "EXPORTADOR", "IMPORTADOR",
                  "DESCRIPCION", "FECHA", "ADUANA", "CANTIDAD", "FOB", "KG_NETOS"]

import conexiones_bd as bd

bd.get_engine()

bd.insertar_sin_duplicados(df_final, "veritrade", columnas_clave)


"""

Extracción de libros de Excel para actualización de diccionarios y posteriormente, tablas Dimensión

"""

# Creación columnas Precio Unitario y Peso Unitario
df_final["PESO UNITARIO"] = df_final["KG_NETOS"] / df_final["CANTIDAD"]
df_final["PRECIO UNITARIO"] = df_final["FOB"] / df_final["CANTIDAD"]

# Cargar tablas Dimensiones
df_dim_productos = bd.carga_bd("dim_productos")
df_dim_exportadores = bd.carga_bd("dim_exportadores")

# Creación de Listas de Dimensiones nuevas a partir de los Datos Nuevos
productos_df_nueva = df_final[["DESCRIPCION", "EXPORTADOR", "PESO UNITARIO", "PRECIO UNITARIO"]].copy()
exportadores_df_nueva = df_final["EXPORTADOR"].copy()

# Eliminar duplicados de las tablas nuevas
productos_df_nueva = productos_df_nueva.drop_duplicates(subset=["DESCRIPCION"])
exportadores_df_nueva = exportadores_df_nueva.drop_duplicates()

# Validación de duplicados
duplicados_productos = productos_df_nueva["DESCRIPCION"].duplicated().sum()
duplicados_exportadores = exportadores_df_nueva.duplicated().sum()
print("Duplicados:", duplicados_exportadores, "exportadores y", duplicados_productos, "descripciones")

# registros no encontrados en la BD
productos_nuevos = productos_df_nueva[~productos_df_nueva.isin(df_dim_productos['DESCRIPCION'])].copy()
exportadores_nuevos = exportadores_df_nueva[~exportadores_df_nueva.isin(df_dim_exportadores['EXPORTADOR'])].copy()

# Exportar a Excel
productos_nuevos.to_excel("D:\RIMAX\OneDrive - PLASTICOS RIMAX S.A.S\Documentos\Informes Veritrade\descripciones_nuevas_veritrade.xlsx", index=False)
exportadores_nuevos.to_excel("D:\RIMAX\OneDrive - PLASTICOS RIMAX S.A.S\Documentos\Informes Veritrade\exportadores_nuevos_veritrade.xlsx", index=False)
