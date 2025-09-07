import pandas as pd

df = pd.read_csv('dados_vendas.csv')

print("--- DataFrame Original ---")
print(df)
print("\n" + "="*40 + "\n")


coluna_produto = df['Produto']
print("--- Apenas a Coluna 'Produto' ---")
print(coluna_produto)
print("\n" + "="*40 + "\n")


condicao = df['Vendas'] > 100
print("--- Condição (Filtro True/False) ---")
print(condicao)
print("\n")

produtos_mais_vendidos = df[condicao]
print("--- DataFrame Filtrado (Vendas > 100) ---")
print(produtos_mais_vendidos)

#funciona tambem em uma linha
#produtos_mais_vendidos = df[df['Vendas'] > 100]