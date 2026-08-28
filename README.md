# Python Data Pipeline

A small end-to-end data pipeline that fetches live currency exchange rates from a public API, cleans and transforms the data, loads it into a local SQLite database, and backs up supporting files to AWS S3.

Built as a learning project to apply Python fundamentals, pandas, SQL, REST APIs, and cloud basics in a single working system.

## What it does

1. **Extract** — fetches live USD exchange rates from the [Frankfurter API](https://www.frankfurter.app/)
2. **Transform** — filters to a defined list of currencies and reshapes the data
3. **Load** — inserts the data into a local SQLite database (`company.db`), with duplicate protection via a `UNIQUE` constraint
4. **Backup** — uploads supporting CSV data to an AWS S3 bucket

## Project structure

data-pipeline-project/
├── extract.py # fetches data from the exchange rate API
├── transform.py # cleans and reshapes raw API data
├── load.py # loads data into SQLite and uploads to S3
├── main.py # orchestrates the full pipeline
├── requirements.txt
├── .env # AWS credentials (not committed)
└── .gitignore



## Setup

1. Clone this repo
2. Install dependencies:
```bash
   pip install -r requirements.txt
```
3. Create a `.env` file with your AWS credentials:

AWS_ACCESS_KEY_ID=your_key
AWS_SECRET_ACCESS_KEY=your_secret
AWS_REGION=your_region

4. Run the pipeline:
```bash
   python main.py
```

## What I learned building this

- Translating SQL knowledge into Python data manipulation (pandas, `sqlite3`)
- Structuring code into single-responsibility modules instead of one long script
- Handling API failures gracefully with error handling
- Preventing duplicate data on pipeline re-runs (idempotency)
