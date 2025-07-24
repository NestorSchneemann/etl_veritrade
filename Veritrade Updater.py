# -*- coding: utf-8 -*-
"""
Created on Tue Jul 22 08:59:29 2025

@author: rmxnsc
"""

import pandas as pd
import Veritraidor as soporte
from unidecode import unidecode
   
# Extracción de Dataframes
IMPCHI = soporte.extraer_datos("IMPORTACIONES", "CHILE")
IMPCHI = soporte.elim_filas_metadatos(IMPCHI)
IMPCHI = IMPCHI[~IMPCHI['Pais de Origen'].isin(['ECUADOR', 'PERU', 'MEXICO'])]
IMPCHI = IMPCHI.rename(columns={'Marca': 'EXPORTADOR',
                                'Pais de Origen': 'ORIGEN',
                                'Qty 1': 'Kg Neto',
                                'Qty 2': 'CANTIDAD'})

IMPCOL = soporte.extraer_datos("IMPORTACIONES", "COLOMBIA")
IMPCOL = soporte.elim_filas_metadatos(IMPCOL)
IMPCOL = IMPCOL[~IMPCOL['Pais de Origen'].isin(['ECUADOR', 'PERU', 'MEXICO'])]
IMPCOL = IMPCOL.rename(columns={'Qty': 'CANTIDAD',
                                'Pais de Origen': 'ORIGEN'})

IMPECU = soporte.extraer_datos("IMPORTACIONES", "ECUADOR")
IMPECU = IMPECU.rename(columns={'Qty': 'CANTIDAD'})

IMPMEX = soporte.extraer_datos("IMPORTACIONES", "MEXICO")
IMPMEX = IMPMEX[~IMPMEX['Pais de Origen'].isin(['ECUADOR', 'PERU'])]
IMPMEX = IMPMEX.rename(columns={'Qty 2': 'CANTIDAD',
                                'Pais de Origen': 'ORIGEN',
                                'Qty 1': 'Kg Neto'})

IMPPER = soporte.extraer_datos("IMPORTACIONES", "PERU")
IMPPER = IMPPER[~IMPPER['Pais de Origen'].isin(['ECUADOR'])]
IMPPER = IMPPER.rename(columns={'Qty 1': 'CANTIDAD',
                                'Pais de Origen': 'ORIGEN',
                                'Embarcador / Exportador': 'Exportador'})

EXPCHI = soporte.extraer_datos("EXPORTACIONES", "CHILE")
EXPCHI = soporte.elim_filas_metadatos(EXPCHI)
EXPCHI = EXPCHI[~EXPCHI['Pais de Destino'].isin(['ECUADOR', 'PERU', 'MEXICO', 'COLOMBIA'])]
EXPCHI = EXPCHI.rename(columns={'Qty': 'Kg Neto',
                                'Pais de Destino': 'DESTINO'})

EXPCOL = soporte.extraer_datos("EXPORTACIONES", "COLOMBIA")
EXPCOL = soporte.elim_filas_metadatos(EXPCOL)
EXPCOL = EXPCOL[~EXPCOL['Pais de Destino'].isin(['ECUADOR', 'PERU', 'MEXICO', 'CHILE'])]
EXPCOL = EXPCOL.rename(columns={'Qty': 'CANTIDAD',
                                'Pais de Destino': 'DESTINO'})

EXPECU = soporte.extraer_datos("EXPORTACIONES", "ECUADOR")
EXPECU = soporte.elim_filas_metadatos(EXPECU)
EXPECU = EXPECU.rename(columns={'Qty': 'CANTIDAD',
                                'Pais de Destino': 'DESTINO'})

EXPMEX = soporte.extraer_datos("EXPORTACIONES", "MEXICO")
EXPMEX = EXPMEX[~EXPMEX['Pais de Destino'].isin(['ECUADOR', 'PERU'])]
EXPMEX = EXPMEX.rename(columns={'Qty 1': 'Kg Neto',
                                'Qty 2': 'CANTIDAD',
                                'Pais de Destino': 'DESTINO'})

EXPPER = soporte.extraer_datos("EXPORTACIONES", "PERU")
EXPPER = soporte.elim_filas_metadatos(EXPPER)
EXPPER = EXPPER[~EXPPER['Pais de Destino'].isin(['ECUADOR'])]
EXPPER = EXPPER.rename(columns={'Qty 1': 'CANTIDAD',
                                'Pais de Destino': 'DESTINO'})

dfs = [IMPCHI, IMPCOL, IMPECU, IMPMEX, IMPPER, EXPCHI, EXPCOL, EXPECU, EXPMEX, EXPPER]

df_consolidado = pd.concat(dfs, ignore_index=True, sort=False)

df_consolidado = df_consolidado.rename(columns={'Importador': 'IMPORTADOR',
                                'Exportador': 'EXPORTADOR',
                                'U$ FOB Tot': 'FOB',
                                'Kg Neto': 'KG NETOS',
                                'Fecha': 'FECHA',
                                'Partida Aduanera': 'PARTIDA',
                                'Descripcion de la Partida Aduanera': 'ADUANA',
                                'Descripcion Comercial': 'DESCRIPCION'})

df_final = df_consolidado[['BASE', 'ORIGEN', 'DESTINO', 'EXPORTADOR', 'IMPORTADOR',
                          'FOB', 'CANTIDAD', 'KG NETOS', 'PARTIDA', 'ADUANA', 'DESCRIPCION', 'FECHA']]

df_final = df_final.map(lambda x: unidecode(x) if isinstance(x, str) else x)

df_final['DESCRIPCION'] = df_final['DESCRIPCION'].str[:254]