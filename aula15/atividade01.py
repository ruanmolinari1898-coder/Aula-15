import polars as pl  
from datetime import datetime
import os

pl.Config.set_fmt_float("full")

ENDERECO_DADOS = r'./../dados2/'

try:
    print('Obtendo os dados')
    inicio = datetime.now()


    lista_arquivos = []

    df_auxilio_brasil = None


    lista_dir_arquivos = os.listdir(ENDERECO_DADOS)

    for arquivo in lista_dir_arquivos:
        if arquivo.endswith('.csv'):
            lista_arquivos.append(arquivo)

    # print(lista_arquivos)

    for arquivo in lista_arquivos:
        df = pl.read_csv(ENDERECO_DADOS + arquivo, separator=';',  encoding='iso-8859-1')
    
        print(df.head())

        if df_auxilio_brasil is None:
            df_auxilio_brasil = df
        else:
            df_auxilio_brasil = pl.concat([df_auxilio_brasil, df])  # Polars
            
        del df
        
        print(f'\nArquivo {arquivo} processado com sucesso!')
        print(df_auxilio_brasil.shape)

    
    df_auxilio_brasil = df_auxilio_brasil.with_columns(
        pl.col('VALOR PARCELA').str.replace(',', '.').cast(pl.Float64)
    )

 
    print('\nIniciando a Gravação do Arquivo Parquet...')
    df_auxilio_brasil.write_parquet(ENDERECO_DADOS + 'auxilio_brasil.parquet')

    print('\nArquivo Parquet Salvo com sucesso...')
    final = datetime.now()
    print(f'\nTotal do tempo gasto {final - inicio}')

except Exception as e:
    print(f'Erro ao obter os dados {e}')

try:
    print('Lendo arquivo Parquet')
    inicio = datetime.now()

    df_plano_execucao = (
        pl.scan_parquet(ENDERECO_DADOS + 'auxilio_brasil.parquet') 
            
            .select(['NOME MUNICÍPIO', 'VALOR PARCELA']) 
            .with_columns([
              
                pl.col('NOME MUNICÍPIO').cast(pl.Categorical)  
            ])
            .group_by('NOME MUNICÍPIO')              
            .agg(pl.col('VALOR PARCELA').sum())             
            .sort('VALOR PARCELA', descending=True)  
          )
    
    print('\nPlano de Execução')
    

    df_auxilio_brasil = df_plano_execucao.collect() 
    print(df_auxilio_brasil.head(10))
   

    final = datetime.now()
    print(f'Tempo de execução {final - inicio}')
except Exception as e:
    print(f'Erro ao ler arquivo parquert {e}')