# End-to-End E-Commerce Data Engineering & Analytics Platform

A production-grade, local data architecture platform that ingests, cleans, cleanses, and visualizes e-commerce transactional metrics using a structured Medallion Framework.

## 🛠️ Tech Stack & Infrastructure
* **Language:** Python 3.x
* **Database Engine:** MySQL Server (OLAP Data Warehouse layer)
* **Libraries:** `mysql-connector-python`, `faker` (Synthetic Data Generation)
* **Business Intelligence Layer:** Microsoft Power BI Desktop

## 📐 Data Pipeline Architecture (Medallion Layout)

1. **Bronze Layer (Raw):** Ingests randomized raw streams of unstructured transaction entries into staging tables (`bronze_raw_orders`).
2. **Silver Layer (Cleaned/Modeled):** Cleanses data types, removes transactional redundancies, enforces unique dimensional integrity, and maps data into a normalized Star Schema (`dim_products` & `fct_orders`).
3. **Gold Layer (Aggregated Business KPI Views):** Leverages advanced optimized queries to provide instant analytics tracking metrics such as Average Order Value (AOV) and categorical breakdown metrics (`gold_category_performance`).

## 🚀 How to Run the Infrastructure Local Environment

1. **Database Setup:** Run the initialization schemas found in `metrics.sql` inside your MySQL workbench instance.
2. **Execute Python Pipeline Engine:** Run the automated processing script:
   ```bash
   python pipeline.py