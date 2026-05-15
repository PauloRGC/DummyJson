import pandas as pd
from pathlib import Path

INTERIM_DIR = Path("../data/interim")
EXPORT_DIR = Path("../data/export")
EXPORT_DIR.mkdir(parents=True, exist_ok=True)

pd.set_option('display.max_colwidth', None)
pd.set_option('display.width', None)

df_product = pd.read_parquet(INTERIM_DIR / "products.parquet")
colunas_para_deletar = [
            'description', 'tags', 'dimensions', 'warrantyInformation',
            'shippingInformation', 'reviews', 'images', 'thumbnail', 'meta_barcode',
            'meta_qrCode', 'sku'
        ]

colunas_datas = ['meta_createdAt', 'meta_updatedAt']
for col in colunas_datas:
    if col in df_product.columns:
        df_product[col] = pd.to_datetime(df_product[col], 'coerce')

for col in df_product.select_dtypes(include=['datetimetz']):
    df_product[col] = (
        df_product[col]
        .dt.tz_localize(None)
        .dt.date
    )

df_product['price_range'] = df_product['price'].apply(
    lambda x: 'Expensive' if x >= 800 else 'Medium'if x >= 300 else 'Cheap')

df_product['brand'] = df_product['brand'].fillna('Other')

df_product['lv_rating'] = df_product['rating'].apply(
    lambda x: 'Good' if x >= 4 else 'Average' if x >= 2.5 else 'Bad'
)

df_product = df_product.drop(colunas_para_deletar, axis=1)
print(df_product.info())
print(df_product.head())

df_product.to_excel(EXPORT_DIR/"products.xlsx", index=False)