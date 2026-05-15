import pandas as pd

df = pd.read_parquet("../data/interim/products.parquet")

df = df.explode("tags")

# 2. Agora o df.info() vai mostrar a coluna limpa
print(df.info())