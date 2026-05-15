import pandas as pd
from pathlib import Path

INTERIM_DIR = Path("../data/interim")
EXPORT_DIR = Path("../data/export")
EXPORT_DIR.mkdir(parents=True, exist_ok=True)

df_categories = pd.read_parquet(INTERIM_DIR/"categories.parquet")

df_categories = df_categories.drop('url', axis=1)

print(df_categories.info())
print(df_categories.head())

df_categories.to_excel(EXPORT_DIR/"categories.xlsx", index=False)