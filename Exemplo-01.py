# importar pandas
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

# Obtendo os dados do arquivo CSV

try:
    print("Lendo o arquivo CSV...")

    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='iso-8859-1')
    
    # delimitando por cisp , roubo_veiculo e recuperacao_veiculos
    df_veiculos = df_ocorrencias[['cisp', 'roubo_veiculo', 'recuperacao_veiculos']]
    
    df_veiculos = df_veiculos.groupby('cisp', as_index=False)[['roubo_veiculo', 'recuperacao_veiculos']].sum()
    
    print(df_veiculos)
    print('Dados de CSV obtidos com sucesso !')





except Exception as e:
    print(f"Erro ao ler o arquivo CSV: {e}")

# Calculando a correlação entre roubo de veículos e recuperação de veículos
    
try: 
    correlacao = np.corrcoef(df_veiculos['roubo_veiculo'], df_veiculos['recuperacao_veiculos'])
    print(correlacao)

    # plotando a correlação entre roubo de veículos e recuperação de veículos

    plt.scatter(df_veiculos['roubo_veiculo'], df_veiculos['recuperacao_veiculos'])
    plt.title(f'Correlação: {correlacao}')
    plt.xlabel('Roubo de Veículos')
    plt.ylabel('Recuperação de Veículos')

    plt.show()


except Exception as e:
    print(f"Erro ao ler a correlação : {e}")













