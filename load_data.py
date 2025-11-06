import pandas as pd
from sqlalchemy import create_engine

# ✅ Update your PostgreSQL password here
DATABASE_PASSWORD = "123456"

# Create connection engine
engine = create_engine(f"postgresql+psycopg2://postgres:{DATABASE_PASSWORD}@localhost:5432/covid_project")

print("⏳ Loading cleaned data into PostgreSQL...")

# Read cleaned CSV
df = pd.read_csv("covid_data_cleaned.csv")

# Load into PostgreSQL table
df.to_sql("covid_stats_india", engine, if_exists="replace", index=False)

print("✅ Data successfully loaded into table: covid_stats_india")
