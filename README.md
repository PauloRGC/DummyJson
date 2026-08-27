````markdown
# 🛒 DummyJSON Products API

Projeto desenvolvido para praticar o processo de **extração, tratamento e preparação de dados** utilizando Python e Pandas.

Os dados utilizados vêm da API pública **DummyJSON**, que simula informações de um e-commerce, como produtos, categorias e carrinhos de compra.

A ideia do projeto foi trabalhar esses dados desde a coleta até uma estrutura mais adequada para análise e construção de dashboards no Power BI.

---

## 🎯 Objetivo

O principal objetivo foi montar um fluxo de ETL simples:

**Extract → Transform → Load**

A partir dos dados brutos da API, foram realizados tratamentos para transformar estruturas JSON em tabelas mais organizadas e fáceis de analisar.

Depois do tratamento, os dados foram exportados em formatos como Parquet, CSV e Excel para utilização no Power BI.

---

## 📥 Fonte dos Dados

Foram utilizados dados de três endpoints da API DummyJSON:

- Products API
- Carts API
- Categories API

Cada endpoint possui estruturas diferentes, o que permitiu trabalhar com alguns problemas comuns no tratamento de dados, principalmente listas, dicionários e estruturas JSON aninhadas.

---

## 📁 Estrutura do Projeto

```text
DummyJSON Products API/
│
├── data/
│   ├── raw/         # Dados originais recebidos da API
│   ├── interim/     # Dados tratados e salvos em Parquet
│   └── export/      # Arquivos finais em Excel e CSV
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
````

---

## 🔄 Processo Realizado

### Extração

Os dados foram coletados diretamente da API DummyJSON e armazenados inicialmente em formato JSON.

Essa etapa mantém os dados mais próximos possível da resposta original da API antes de qualquer alteração.

### Transformação

A maior parte do trabalho do projeto ficou nessa etapa.

Foram realizados tratamentos como:

* tratamento de valores nulos;
* conversão de tipos de dados;
* normalização de colunas;
* tratamento de listas e dicionários;
* separação de estruturas JSON aninhadas;
* criação de novas colunas;
* ajustes de datas e timezones;
* preparação dos dados para análise.

Depois do tratamento, os arquivos foram salvos em formato Parquet para manter uma versão intermediária já estruturada.

### Carga

Os dados finais foram exportados para diferentes formatos:

* Parquet
* Excel
* CSV

Esses arquivos foram utilizados posteriormente como fonte para o Power BI.

---

## 📦 Dataset Products

No conjunto de produtos foram realizados alguns tratamentos específicos.

Entre eles:

* normalização da coluna `dimensions`;
* tratamento da estrutura presente em `reviews`;
* criação da coluna `priceRange`;
* tratamento de valores nulos na coluna `brand`;
* conversão e padronização de datas.

A ideia foi deixar cada informação em uma estrutura mais simples para futuras análises.

---

## 🛒 Dataset Carts

O dataset de carrinhos possui uma estrutura um pouco diferente, já que cada carrinho contém uma lista de produtos.

Para transformar essa estrutura em dados tabulares, foram realizados:

* `explode` da coluna `products`;
* extração do `product_id`;
* extração da `quantity`;
* reorganização dos dados para que cada produto do carrinho possa ser analisado individualmente.

Isso facilita análises como quantidade de produtos vendidos, produtos mais presentes nos carrinhos e comportamento das compras.

---

## 📊 Power BI

<img width="1484" height="832" alt="Dashboard Power BI" src="https://github.com/user-attachments/assets/a927924e-1c69-4fd3-aec2-ff0708260a0d" />

Depois do tratamento dos dados em Python, o Power BI foi utilizado para explorar as informações e desenvolver as visualizações.

Entre as análises trabalhadas estão:

* produtos mais vendidos;
* ticket médio;
* distribuição de preços;
* análise de estoque;
* categorias mais populares;
* faixa de preço dos produtos;
* quantidade de produtos por carrinho.

---

## 🛠️ Tecnologias Utilizadas

* Python
* Pandas
* PyArrow
* OpenPyXL
* Power BI

---

## ▶️ Como Executar

Instale as dependências do projeto:

```bash
pip install -r requirements.txt
```

Depois, os scripts podem ser executados individualmente:

```bash
python notebook/notebook_product.py
python notebook/notebook_cart.py
python notebook/notebook_categories.py
```

---

## 💡 Sobre o Projeto

Esse projeto foi desenvolvido como exercício de **Engenharia e Análise de Dados**, utilizando uma API de e-commerce para trabalhar situações que aparecem com frequência em dados reais.

Mesmo sendo uma API utilizada para testes, ela possui estruturas interessantes para praticar transformação de JSON, organização de dados, criação de datasets analíticos e integração entre Python e Power BI.

O fluxo trabalhado no projeto foi:

**API → JSON → Pandas → Parquet/CSV/Excel → Power BI**

```
```
