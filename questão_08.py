import pandas as pd

# função read_csv do pandas para ler o arquivo
df = pd.read_csv('dados_vendas.csv')

print("As primeiras linhas do DataFrame são:")
print(df.head())