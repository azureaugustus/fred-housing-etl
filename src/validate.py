def validate(clean_df):
    assert clean_df["date"].notna().all(), "Missing or invalid dates detected"
    assert clean_df["median_listing_price"].notna().all(), "Missing or invalid prices detected"
    assert not clean_df.duplicated().any(), "Duplicate rows detected"
    assert (clean_df["median_listing_price"] > 0). all(), "Listing prices must be greater than zero"

    print(f"Validated {len(clean_df)} records from {clean_df["date"].min().date()} to {clean_df["date"].max().date()}")