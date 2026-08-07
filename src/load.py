from dotenv import load_dotenv
import os
from sqlalchemy import create_engine

def load(clean_df):
    load_dotenv()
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

    engine.dispose()
    print("ETL pipeline completed successfully!")