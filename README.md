# 📈 Sales Analytics Dashboard

Análise completa de vendas com KPIs estratégicos, segmentação RFM e forecasting.

## 🎯 Objetivo

Transformar dados brutos de vendas em **insights acionáveis** para a equipe comercial,
respondendo perguntas como:
- Quais produtos/regiões geram mais receita?
- Como segmentar clientes por valor (RFM)?
- Qual a previsão de vendas para o próximo trimestre?

## 📊 Análises Realizadas

- **KPIs de Vendas** — Receita, ticket médio, taxa de conversão
- **Segmentação RFM** — Recência, Frequência e Valor monetário
- **Cohort Analysis** — Retenção de clientes por coorte de aquisição
- **Forecasting** — Previsão com Prophet
- **Dashboard Power BI** — Painel executivo interativo

## 🛠️ Tecnologias

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=flat&logo=mysql&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=flat&logo=powerbi&logoColor=black)

## 📁 Estrutura

```
sales-analytics-dashboard/
├── notebooks/
│   ├── 01_eda_vendas.ipynb
│   ├── 02_rfm_segmentation.ipynb
│   ├── 03_cohort_analysis.ipynb
│   └── 04_forecasting.ipynb
├── sql/
│   ├── kpis_vendas.sql
│   ├── rfm_query.sql
│   └── cohort_query.sql
├── src/
│   ├── rfm.py
│   └── forecasting.py
├── requirements.txt
└── README.md
```

## 🚀 Como executar

```bash
git clone https://github.com/carlosmateowall/sales-analytics-dashboard
cd sales-analytics-dashboard
pip install -r requirements.txt
jupyter notebook notebooks/01_eda_vendas.ipynb
```
