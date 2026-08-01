# Olist Sales Dashboard

Interactive sales dashboard built with Streamlit on the Brazilian e-commerce (Olist) dataset.

## Live Demo
(https://umutcan-olist-dashboard.streamlit.app/)

## Features
- KPI cards: total orders, revenue, avg order value
- Monthly revenue trend
- Top 10 product categories by revenue
- Top 10 sellers by revenue
- Filters: order status, date range

## Tech Stack
- Python, Streamlit, SQLite, Pandas

## Data
[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) via Kaggle.
The raw data was processed through an ETL pipeline ([olist-etl](https://github.com/umutcanyagmur/olist-etl)) into a star schema SQLite database.

## How to Run
```bash
pip install -r requirements.txt
streamlit run app.py
```
