import pandas as pd
from pathlib import Path
import ast

INTERIM_DIR = Path("../data/interim")
EXPORT_DIR = Path("../data/export")
EXPORT_DIR.mkdir(parents=True, exist_ok=True)

df_carts = pd.read_parquet(INTERIM_DIR/"carts.parquet")

df_carts['products'] = df_carts['products'].apply(
    ast.literal_eval
)

df_carts = df_carts.explode('products')

products = pd.json_normalize(df_carts['products'])[['id', 'quantity']]

products.columns = [
    f'product_{c}'
    for c in products.columns
]

df_carts = pd.concat([df_carts.drop(columns='products'),products],axis=1)

print(df_carts.info())
print(df_carts.head())

df_carts.to_excel(EXPORT_DIR/"carts.xlsx", index=False)