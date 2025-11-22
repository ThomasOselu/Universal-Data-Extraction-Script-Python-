"""
Universal Data Extraction Script
Author: Thomas

Supports:
- API extraction
- CSV extraction
- Excel extraction
- SQL database extraction

Outputs all extracted data into the /data/raw/ folder.
"""

import requests
import pandas as pd
import sqlite3
from pathlib import Path


# -----------------------------
# 1. Setup Output Folder
# -----------------------------
RAW = Path("data/raw")
RAW.mkdir(parents=True, exist_ok=True)


# -----------------------------
# 2. API Extraction
# -----------------------------
def extract_api(name: str, url: str):
    print(f"📡 Extracting API: {name}")

    try:
        resp = requests.get(url, timeout=30)
        resp.raise_for_status()

        data = resp.json()
        output = RAW / f"{name}.json"

        output.write_text(
            json.dumps(data, indent=2),
            encoding="utf-8"
        )

        print(f"✅ API data saved to {output}")

    except Exception as e:
        print(f"❌ Error extracting API {name}: {e}")


# -----------------------------
# 3. CSV Extraction
# -----------------------------
def extract_csv(name: str, file_path: str):
    print(f"📄 Extracting CSV: {name}")

    try:
        df = pd.read_csv(file_path)
        output = RAW / f"{name}.csv"

        df.to_csv(output, index=False)
        print(f"✅ CSV copied to {output}")
    except Exception as e:
        print(f"❌ Error reading CSV: {e}")


# -----------------------------
# 4. Excel Extraction
# -----------------------------
def extract_excel(name: str, file_path: str):
    print(f"📘 Extracting Excel: {name}")

    try:
        df = pd.read_excel(file_path)
        output = RAW / f"{name}.xlsx"

        df.to_excel(output, index=False)
        print(f"✅ Excel copied to {output}")
    except Exception as e:
        print(f"❌ Excel extraction error: {e}")


# -----------------------------
# 5. SQL Extraction
# -----------------------------
def extract_sql(name: str, query: str, db_path: str):
    print(f"🛢️ Extracting SQL: {name}")

    try:
        conn = sqlite3.connect(db_path)
        df = pd.read_sql_query(query, conn)
        conn.close()

        output = RAW / f"{name}.csv"
        df.to_csv(output, index=False)

        print(f"✅ SQL result saved to {output}")

    except Exception as e:
        print(f"❌ SQL extraction error: {e}")


# -----------------------------
# 6. Run Extract Jobs
# -----------------------------
if __name__ == "__main__":

    # Sample API
    extract_api("sample_users", "https://dummyjson.com/users")

    # Sample CSV
    extract_csv("sales_data", "input/sales.csv")

    # Sample Excel
    extract_excel("customers", "input/customers.xlsx")

    # Sample SQL
    extract_sql(
        name="db_users",
        query="SELECT * FROM users LIMIT 100;",
        db_path="input/app.db"
    )

    print("🎉 Extraction completed!")
