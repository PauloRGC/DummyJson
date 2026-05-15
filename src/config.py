import pandas as pd
import requests
from pathlib import Path

BASE_URL = "https://dummyjson.com/"
RAW_DIR = Path('../data/raw')
RAW_DIR.mkdir(parents=True, exist_ok=True)

pd.set_option('display.max_colwidth', None)
pd.set_option('display.width', None)


def buscar_dados(chave):
    response = requests.get(BASE_URL + chave)

    if response.status_code == 200:
        dados = response.json()
        chave_base = chave.split('?')[0]  # Remove parâmetros da URL
        if chave_base in dados:
            return pd.DataFrame(dados[chave_base])

        return pd.DataFrame(dados)
    else:
        print(f"Erro: {response.status_code}")
        return pd.DataFrame()


# === PRODUCTS ===
df_products = buscar_dados("products?limit=200")
print("=====PRODUCTS======")
print(df_products.head())
df_products.to_json(
    RAW_DIR / "products.json",
    orient="records",
    indent=4,
    force_ascii=False
)

# === CATEGORIES ===
df_categories = buscar_dados("products/categories")
print("=====CATEGORIES======")
print(df_categories.head())
df_categories.to_json(
    RAW_DIR / "categories.json",
    orient="records",
    indent=4,
    force_ascii=False
)

# === CARTS ===
df_carts = buscar_dados("carts?limit=200")
print("=====CARTS======")
print(df_carts.head())
df_carts.to_json(
    RAW_DIR / "carts.json",
    orient="records",
    indent=4,
    force_ascii=False
)
