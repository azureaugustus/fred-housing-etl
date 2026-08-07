import os
import requests
from dotenv import load_dotenv

def extract():
    load_dotenv()
    API_KEY = os.getenv("FRED_API_KEY")

    url = "https://api.stlouisfed.org/fred/series/observations"

    params = {
        "series_id": "MEDLISPRIFL",
        "api_key": API_KEY,
        "file_type": "json"
    }

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    data = response.json()

    rows = []
    for observation in data["observations"]:
        rows.append({
            "date": observation["date"],
            "median_listing_price": observation["value"]
        })

    return rows
