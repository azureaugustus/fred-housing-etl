import pandas as pd

def transform(rows):
    raw_df = pd.DataFrame(rows)

    clean_df = raw_df.copy()
    clean_df["date"] = pd.to_datetime(clean_df["date"])
    clean_df["median_listing_price"] = pd.to_numeric(clean_df["median_listing_price"], errors="coerce")

    clean_df["series_id"] = "MEDLISPRIFL"
    clean_df["state"] = "Florida"
    clean_df["metric"] = "Median Listing Price"
    clean_df["source"] = "FRED / Realtor.com"

    return clean_df