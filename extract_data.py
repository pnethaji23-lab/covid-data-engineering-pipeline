import pandas as pd

url = "https://covid.ourworldindata.org/data/owid-covid-data.csv"

print("⏳ Downloading data...")
df = pd.read_csv(url)

# Filter only India data
df_india = df[df["iso_code"] == "IND"]

df_india.to_csv("covid_data_raw.csv", index=False)

print("✅ Data Extracted Successfully and saved as covid_data_raw.csv")
