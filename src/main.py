import os
import requests
import pandas as pd
import matplotlib.pyplot as plt
from dotenv import load_dotenv
from sqlalchemy import create_engine

# -----------------------------
# EXTRACT
# -----------------------------
load_dotenv()
API_KEY = os.getenv("FRED_API_KEY")

url = "https://api.stlouisfed.org/fred/series/observations"

params = {
    "series_id": "MEDLISPRIFL",
    "api_key": API_KEY,
    "file_type": "json"
}

response = requests.get(url, params=params)
response.raise_for_status()

data = response.json()

rows = []
for observation in data["observations"]:
    row = {
        "date": observation["date"],
        "median_listing_price": observation["value"]
    }
    rows.append(row)

# -----------------------------
# TRANSFORM
# -----------------------------
raw_df = pd.DataFrame(rows)

clean_df = raw_df.copy()
clean_df["date"] = pd.to_datetime(clean_df["date"])
clean_df["median_listing_price"] = pd.to_numeric(clean_df["median_listing_price"], errors="coerce")

# -----------------------------
# VALIDATE
# -----------------------------
print(clean_df.isna().sum())
print(f"Duplicate rows: {clean_df.duplicated().sum()}")
print(clean_df["date"].min())
print(clean_df["date"].max())
print(clean_df["median_listing_price"].min())
print(clean_df["median_listing_price"].max())

clean_df["series_id"] = "MEDLISPRIFL"
clean_df["state"] = "Florida"
clean_df["metric"] = "Median Listing Price"
clean_df["source"] = "FRED / Realtor.com"

# -----------------------------
# VISUALIZE
# -----------------------------
plt.figure(figsize=(10,6))

# Plot monthly Florida medium listing prices
plt.plot(
    clean_df["date"],
    clean_df["median_listing_price"]
)

plt.title("Florida Median Listing Price Over Time")
plt.xlabel("Date")
plt.ylabel("Median Listing Price (USD)")

plt.grid(True)
plt.tight_layout()

plt.savefig(
    "img/florida_median_listing_price.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# -----------------------------
# LOAD
# -----------------------------
POSTGRES_HOST = os.getenv("POSTGRES_HOST")
POSTGRES_PORT = os.getenv("POSTGRES_PORT")
POSTGRES_DB = os.getenv("POSTGRES_DB")
POSTGRES_USER = os.getenv("POSTGRES_USER")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")

engine = create_engine(
    f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"
)

clean_df.to_sql(
    "housing_prices",
    engine,
    if_exists="replace",
    index=False
)

print("Data loaded successfully!")
