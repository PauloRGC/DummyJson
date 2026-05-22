# DummyJSON Products API

Projeto de tratamento e preparação de dados utilizando Python + Pandas com dados da API DummyJSON.

## Objetivo

O objetivo deste projeto é realizar o processo de ETL (Extract, Transform and Load) em dados de e-commerce obtidos pela API DummyJSON.

Os dados foram tratados e preparados no Pandas para posterior análise exploratória e criação de dashboards no Power BI.

## Fonte dos Dados

API utilizada:

* DummyJSON Products API
* DummyJSON Carts API
* DummyJSON Categories API

## Estrutura do Projeto

```text
DummyJSON Products API/
│
├── data/
│   ├── raw/         # Dados originais da API
│   ├── interim/     # Dados tratados em parquet
│   └── export/      # Exportações finais (xlsx/csv)
│
├── notebook/
│   ├── notebook_product.py
│   ├── notebook_cart.py
│   └── notebook_categories.py
│
├── src/
│   ├── config.py
│   └── transform.py
│
├── test/
│   └── test.py
│
├── main.py
├── requirements.txt
└── README.md
```

## Tecnologias Utilizadas

* Python
* Pandas
* PyArrow
* OpenPyXL
* Power BI

## Processo Realizado

### Extração

Os dados foram obtidos através da API DummyJSON e salvos inicialmente em formato JSON.

### Transformação

Durante a etapa de transformação foram realizados:

* Tratamento de valores nulos
* Conversão de tipos de dados
* Normalização de colunas com listas e dicionários
* Separação de estruturas JSON aninhadas
* Criação de colunas derivadas
* Ajustes de datas e timezones
* Exportação para formato parquet

### Carga

Os dados tratados foram exportados para:

* Parquet
* Excel
* CSV

## Dataset Products

Tratamentos realizados:

* Normalização da coluna `dimensions`
* Tratamento da coluna `reviews`
* Criação da coluna `priceRange`
* Tratamento de valores nulos em `brand`
* Conversão de datas

## Dataset Carts

Tratamentos realizados:

* Explode da coluna `products`
* Extração de `product_id`
* Extração de `quantity`
* Estruturação tabular para análise no Power BI

## Power Bi

<img width="1484" height="832" alt="image" src="https://github.com/user-attachments/assets/a927924e-1c69-4fd3-aec2-ff0708260a0d" />


As análises exploratórias e dashboards serão desenvolvidos no Power BI.

* Produtos mais vendidos
* Ticket médio
* Distribuição de preços
* Análise de estoque
* Categorias mais populares
* Faixa de preço dos produtos
* Quantidade de produtos por carrinho

## Como Executar

### Instalar dependências

```bash
pip install -r requirements.txt
```

### Executar notebooks/scripts

```bash
python notebook/notebook_product.py
python notebook/notebook_cart.py
python notebook/notebook_categories.py
```

## Autor

Projeto desenvolvido para estudos de Engenharia/Análise de Dados utilizando Python, Pandas e Power BI.
