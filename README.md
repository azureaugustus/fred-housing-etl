# Florida Housing ETL Pipeline

## Overview

This project demonstrates an end-to-end ETL pipeline that extracts Florida housing market data from the Federal Reserve Economic Data (FRED) API, transforms the data into an analytics-ready format using pandas, validates data quality, and loads the results into a PostgreSQL database.

The project was built to strengthen practical data engineering skills including REST APIs, JSON parsing, Python ETL development, and database integration.

---

## Tech Stack

- Python
- Requests
- Pandas
- PostgreSQL
- SQLAlchemy
- python-dotenv
- FRED API

---

## Florida Housing Price Trend

![Florida Median Listing Price Over Time](img/florida_median_listing_price.png)

## Project Architecture

```
FRED API
    │
    ▼
HTTP GET Request
    │
    ▼
JSON Response
    │
    ▼
Python Dictionaries / Lists
    │
    ▼
Pandas DataFrame
    │
    ▼
Data Cleaning & Validation
    │
    ▼
PostgreSQL
```

---

## ETL Process

### Extract

- Connected to the FRED API using a secure API key stored in a `.env` file.
- Retrieved monthly Florida median listing price observations.
- Parsed the JSON response into Python dictionaries and lists.

### Transform

- Flattened nested JSON into a pandas DataFrame.
- Converted dates to datetime format.
- Converted listing prices to numeric values.
- Added descriptive metadata including:
  - Series ID
  - State
  - Metric
  - Data source

### Validate

Performed basic data quality checks including:

- Missing value detection
- Duplicate record detection
- Date range validation
- Price range validation

### Load

Loaded the cleaned dataset into PostgreSQL using SQLAlchemy and pandas `to_sql()`.

---

## Database Schema

| Column | Description |
|---------|-------------|
| date | Observation month |
| median_listing_price | Median Florida listing price |
| series_id | FRED series identifier |
| state | Florida |
| metric | Median Listing Price |
| source | FRED / Realtor.com |

---

## Project Structure

```
fred-housing-etl/
│
├── src/
│   └── main.py
│
├── img/
│   └── florida_median_listing_price.png
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Future Improvements

• Exception handling
• Logging
• Incremental loads
• Automated scheduling with Dagster
• Loading directly into Snowflake
• Docker containerization

---

## Skills Demonstrated

- Python
- REST APIs
- JSON Parsing
- Pandas
- SQLAlchemy
- PostgreSQL
- ETL Development
- Data Validation
- HTTP Requests
- Environment Variable Management