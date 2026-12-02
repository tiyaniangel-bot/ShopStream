# ShopStream – Real-Time E-Commerce Data Engineering

## Project Overview

ShopStream is a real-time e-commerce data engineering project that extracts product, customer and cart data from the DummyJSON REST API.

The project will use Python, Azure Event Hubs (Kafka protocol), Databricks, Delta Lake and Power BI to build an end-to-end data pipeline.

## Current Technology Stack

- Python 3.13
- Requests – REST API integration
- Confluent Kafka – Kafka messaging
- Python-dotenv – Environment configuration
- Pandas – Data processing
- Pytest – Automated testing

## Data Sources

| Dataset | API Endpoint | Records Retrieved |
|---|---|---:|
| Products | /products | 194 |
| Customers | /users | 208 |
| Carts | /carts | 208 |

Base URL: https://dummyjson.com

## Current Project Features

- Reusable REST API client
- API pagination support
- JSON data extraction
- Customer data field filtering
- Automated tests using pytest

## Project Structure

```text
ShopStream/
├── config/
├── data/
│   ├── raw/
│   └── samples/
├── logs/
├── src/
│   ├── api/
│   ├── producers/
│   └── utils/
├── tests/
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Running the Project

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Run extraction:

```powershell
python -m src.api.extract_data
```

Run tests:

```powershell
python -m pytest tests/ -v
```

## Data Privacy

Customer records are filtered to exclude unnecessary sensitive-looking fields, including passwords, SSNs and banking details.

## Future Development

1. Improve API error handling and logging.
2. Build additional data quality tests.
3. Implement Kafka producers.
4. Integrate Azure Event Hubs.
5. Build a Databricks Delta Lakehouse.
6. Develop Power BI dashboards.

## Important Note

DummyJSON provides synthetic sample data. Cart records are used as order-like examples, while order lifecycle events will be simulated separately.
