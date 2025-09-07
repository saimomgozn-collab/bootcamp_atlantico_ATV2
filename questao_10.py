import pandas as pd

df = pd.read_csv('dados_com_faltantes.csv')

print("--- DataFrame com valores ausentes (NaN) ---")
print(df)
print("\n")

print("--- Contagem de valores ausentes por coluna ---")
print(df.isnull().sum())
print("\n" + "="*40 + "\n")

# --- Remover linhas com NaN ---
# O .dropna() linhas que continham NaN mas apagau os valores ficou ruim
#df_removido = df.dropna()

#print("--- DataFrame após .dropna() ---")
#print(df_removido)
#print("\n" + "="*40 + "\n")

df_preenchido = df.copy()

df_preenchido['Categoria'] = df_preenchido['Categoria'].fillna('N/A')

media_preco = df_preenchido['Preco'].mean()
df_preenchido['Preco'] = df_preenchido['Preco'].fillna(media_preco)


print("--- DataFrame após .fillna() ---")
print(df_preenchido)