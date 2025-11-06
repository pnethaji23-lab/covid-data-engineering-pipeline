# COVID-19 Data Engineering Pipeline & Analytics Dashboard (India)

This project demonstrates an **end-to-end Data Engineering pipeline** to analyze COVID-19 case trends in India using **Python, PostgreSQL, and Power BI**.

---

## 🏗️ Architecture

Public COVID Dataset → Python (ETL) → PostgreSQL Database → Power BI Dashboard

---

## 🧰 Tech Stack

| Component | Technology |
|---------|------------|
| Data Extraction & Cleaning | Python, Pandas |
| Data Storage | PostgreSQL |
| Data Loading | SQLAlchemy & psycopg2 |
| Visualization | Power BI |
| Source Data | Public COVID Dataset |

---
covid-data-engineering-pipeline/
│── extract_data.py
│── transform_data.py
│── load_data.py
│── covid_data_raw.csv
│── covid_data_cleaned.csv
│── dashboard.pbix
│── README.md

---

## 📊 Dashboard Preview

> *Insert your screenshot here once exported from Power BI*

---

## 🔍 Key Insights

- Case trends show strong upward movement in early phases.
- Recovery rate visualization helps understand healthcare progress.
- PostgreSQL enables structured storage and efficient querying.

---

## 🚀 How to Run

```bash
pip install pandas sqlalchemy psycopg2-binary


## 📂 Project Structure

