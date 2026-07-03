# import pandas as pd 
import polars as pl  
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime


ENDERECO_DADOS = r'./../dados/'

try:
    print('Lendo arquivo Parquet')
    inicio = datetime.now()

    # Leitura Preguiçosa
    df_plano_execucao = (
        pl.scan_parquet(ENDERECO_DADOS + 'bolsa_familia.parquet') # dados
            # Delimitar as Séries 
            .select(['NOME MUNICÍPIO', 'VALOR PARCELA'])
           
            .with_columns([
                # Cria uma Tabela de números, substituindo os nomes das cidades
                pl.col('NOME MUNICÍPIO').cast(pl.Categorical)
            ])
            
            .group_by(['NOME MUNICÍPIO']) # Agrupar
            .agg(pl.col('VALOR PARCELA').sum()) # Soma
            .sort('VALOR PARCELA', descending=True) # Ordenar
        )  
   

    df_bolsa_familia = df_plano_execucao.collect()
    print(df_bolsa_familia.head(10))
    # print(df_bolsa_familia.columns)
    final = datetime.now()
    print(f'Tempo de execução {final - inicio}')
except Exception as e:
    print(f'Erro ao ler arquivo parquert {e}')