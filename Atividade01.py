import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
# lesao_corp_morte e hom_doloso
ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

try:
   df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='iso-8859-1')
   df_dor = df_ocorrencias[['cisp', 'lesao_corp_morte', 'hom_doloso']]
   df_dor = df_dor.groupby('cisp', as_index=False)[['lesao_corp_morte', 'hom_doloso']].sum()
   print(df_dor)
   print('Dados de CSV obtidos com sucesso !')
   correlacao = np.corrcoef(df_dor['lesao_corp_morte'], df_dor['hom_doloso'])
   

    # plotando a correlação entre roubo de veículos e recuperação de veículos

   plt.scatter(df_dor['lesao_corp_morte'], df_dor['hom_doloso'])
   plt.title(f'Correlação: {correlacao}')
   plt.xlabel('Lesão Corporal seguida de Morte')
   plt.ylabel('Homicídio Doloso')
   plt.show()  


except Exception as e:
    print(f"Erro ao ler o arquivo CSV: {e}")