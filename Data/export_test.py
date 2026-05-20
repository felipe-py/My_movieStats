import pandas as pd

# Carregar o arquivo CSV original
df = pd.read_csv("newer_diary.csv")

# Selecionar as linhas de 10 a 20 (lembrando que o índice começa em 0)
df_recorte = df.iloc[10:21]  # O índice 21 não é incluído, então pega até a linha 20

# Salvar no novo arquivo CSV com os nomes das colunas
df_recorte.to_csv("DiaryTest.csv", index=False)