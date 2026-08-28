import sqlite3
import boto3
from dotenv import load_dotenv
import os

def load_to_sqlite(rows):
    conn = sqlite3.connect("company.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS exchange_rates (
            currency TEXT,
            rate REAL,
            date TEXT,
            UNIQUE(currency, date)
        )
    """)
    cursor.executemany("INSERT OR REPLACE INTO exchange_rates VALUES (?, ?, ?)", rows)
    conn.commit()
    conn.close()

def upload_to_s3(filename, bucket_name):
    load_dotenv()
    s3 = boto3.client(
        "s3",
        aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
        region_name=os.getenv("AWS_REGION")
    )
    s3.upload_file(filename, bucket_name, filename)

if __name__ == "__main__":
    test_rows = [("EUR", 0.858, "2026-08-27")]
    load_to_sqlite(test_rows)
    upload_to_s3("clean_employees.csv", "santu-de-practice-2026")
    print("Load and upload complete.")