import pandas as pd
from pathlib import Path
import pyarrow as pa
import json

RAW_DIR = Path("../data/raw")
INTERIM_DIR = Path("../data/interim")

pd.set_option('display.max_colwidth', None)
pd.set_option('display.width', None)


def json_to_parquet(filename):
    df = pd.read_json(RAW_DIR / filename)
    colunas_object = [
        col
        for col in df.columns
        if df[col].dtype == "object"
        and df[col].apply(lambda x: isinstance(x, (dict, list))).any()
    ]
    for col in colunas_object:
        df[col] = df[col].apply(
            lambda x: json.dumps(x) if isinstance(x, (dict, list)) else x
        )

    parquet_name = filename.replace(".json", ".parquet")
    df.to_parquet(INTERIM_DIR / parquet_name, index=False, engine="pyarrow")

    print(f"parquet {parquet_name} created")

json_to_parquet("products.json")
json_to_parquet("categories.json")
json_to_parquet("carts.json")

df_product = pd.read_parquet(INTERIM_DIR/"products.parquet")
df_categories = pd.read_parquet(INTERIM_DIR/"categories.parquet")
df_cart = pd.read_parquet(INTERIM_DIR/"carts.parquet")

if "meta" in df_product.columns:

    df_product["meta"] = df_product["meta"].apply(json.loads)
    df_meta = pd.json_normalize(df_product["meta"])
    df_meta = df_meta.add_prefix("meta_")
    df_product = pd.concat([df_product, df_meta], axis=1).drop(columns=["meta"])
    df_product.to_parquet(INTERIM_DIR / "products.parquet", index=False)

print(df_product.info())
print(df_categories.info())
print(df_cart.info())