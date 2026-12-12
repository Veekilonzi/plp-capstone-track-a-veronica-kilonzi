
import nbformat as nbf
from pathlib import Path

nb = nbf.v4.new_notebook()
cells = []

cells.append(nbf.v4.new_markdown_cell("""
# 01 — Data Cleaning and Quality Assessment
## Duka Electronics: Retail Sales and Customer Analytics

**Stakeholder:** Duka Electronics management team  
**Purpose:** Prepare reliable customer, product and transaction data for analysis.

This notebook assesses six data-quality dimensions: completeness, uniqueness, validity, consistency, accuracy and timeliness. The dataset is synthetic and generated for educational purposes.
"""))

cells.append(nbf.v4.new_code_cell("""
from pathlib import Path
import sys
import sqlite3
import pandas as pd
import numpy as np

PROJECT_ROOT = Path.cwd()
if PROJECT_ROOT.name == "notebooks":
    PROJECT_ROOT = PROJECT_ROOT.parent

sys.path.insert(0, str(PROJECT_ROOT))

from src.cleaning import clean_dataset

RAW = PROJECT_ROOT / "data" / "raw"
PROCESSED = PROJECT_ROOT / "data" / "processed"
PROCESSED.mkdir(parents=True, exist_ok=True)

print("Project folder:", PROJECT_ROOT)
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 1. Load the raw datasets

We load the three related CSV files and inspect their dimensions and structure before cleaning.
"""))

cells.append(nbf.v4.new_code_cell("""
customers_raw = pd.read_csv(RAW / "customers.csv")
products_raw = pd.read_csv(RAW / "products.csv")
transactions_raw = pd.read_csv(RAW / "transactions.csv")

for name, df in {
    "Customers": customers_raw,
    "Products": products_raw,
    "Transactions": transactions_raw
}.items():
    print(f"\\\\n{name}: {df.shape[0]} rows and {df.shape[1]} columns")
    display(df.head())
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 2. Before-cleaning data quality assessment

We inspect missing values, duplicate records, invalid values, date ranges and relationships between tables.
"""))

cells.append(nbf.v4.new_code_cell("""
def quality_snapshot(df, name):
    return pd.DataFrame({
        "table": name,
        "column": df.columns,
        "missing_values": [df[c].isna().sum() for c in df.columns],
        "missing_percent": [
            round(df[c].isna().mean() * 100, 2) for c in df.columns
        ],
        "data_type": [str(df[c].dtype) for c in df.columns]
    })

before_quality = pd.concat([
    quality_snapshot(customers_raw, "customers"),
    quality_snapshot(products_raw, "products"),
    quality_snapshot(transactions_raw, "transactions")
], ignore_index=True)

display(before_quality)
"""))

cells.append(nbf.v4.new_code_cell("""
print("Duplicate customer IDs:", customers_raw["customer_id"].duplicated().sum())
print("Duplicate product IDs:", products_raw["product_id"].duplicated().sum())
print("Duplicate transaction IDs:", transactions_raw["transaction_id"].duplicated().sum())

print("\\\\nInvalid transaction quantities:",
      (transactions_raw["quantity"] <= 0).sum())

print("Invalid transaction unit prices:",
      (transactions_raw["unit_price"] <= 0).sum())

print("\\\\nTransaction date range:")
print("Earliest:", pd.to_datetime(transactions_raw["order_date"], errors="coerce").min())
print("Latest:", pd.to_datetime(transactions_raw["order_date"], errors="coerce").max())
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 3. Assessment of the six data-quality dimensions

| Dimension | Assessment |
|---|---|
| Completeness | Check missing values in required and optional fields. |
| Uniqueness | Check duplicate customer, product and transaction identifiers. |
| Validity | Check dates, quantities, prices and discount values against valid rules. |
| Consistency | Check customer/product references and price agreement with the product table. |
| Accuracy | Independently verify calculated revenue. Real-world accuracy cannot be established because the data is synthetic. |
| Timeliness | Inspect the transaction date range and confirm the period covered by the generated dataset. |

The accuracy assessment is limited: synthetic records cannot establish whether transactions reflect real customer purchases.
"""))

cells.append(nbf.v4.new_code_cell("""
print("Discount values outside the valid 0–1 range:",
      ((transactions_raw["discount_pct"] < 0) |
       (transactions_raw["discount_pct"] > 1)).sum())

print("Missing customer references:",
      (~transactions_raw["customer_id"].isin(customers_raw["customer_id"])).sum())

print("Missing product references:",
      (~transactions_raw["product_id"].isin(products_raw["product_id"])).sum())

price_check = transactions_raw.merge(
    products_raw[["product_id", "unit_price"]],
    on="product_id",
    how="left",
    suffixes=("_transaction", "_product")
)

print("Transaction/product price mismatches:",
      (price_check["unit_price_transaction"] !=
       price_check["unit_price_product"]).sum())
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 4. Clean the datasets

We use the reusable cleaning function in `src/cleaning.py`. It removes duplicate and invalid records, handles missing categorical values, checks relationships and calculates revenue.
"""))

cells.append(nbf.v4.new_code_cell("""
clean_tables, cleaning_log = clean_dataset(
    customers_raw.copy(),
    products_raw.copy(),
    transactions_raw.copy()
)

customers = clean_tables["customers"]
products = clean_tables["products"]
transactions = clean_tables["transactions"]

print("CLEANING RESULTS")
print("Customers:", len(customers))
print("Products:", len(products))
print("Transactions:", len(transactions))

display(cleaning_log)
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 5. After-cleaning verification

We confirm that identifiers are unique, required numeric values are valid and transaction references point to existing customers and products.
"""))

cells.append(nbf.v4.new_code_cell("""
print("Duplicate customer IDs:", customers["customer_id"].duplicated().sum())
print("Duplicate product IDs:", products["product_id"].duplicated().sum())
print("Duplicate transaction IDs:", transactions["transaction_id"].duplicated().sum())

print("Invalid quantities:", (transactions["quantity"] <= 0).sum())
print("Invalid unit prices:", (transactions["unit_price"] <= 0).sum())

print("Invalid customer references:",
      (~transactions["customer_id"].isin(customers["customer_id"])).sum())

print("Invalid product references:",
      (~transactions["product_id"].isin(products["product_id"])).sum())

display(transactions.head())
"""))

cells.append(nbf.v4.new_code_cell("""
after_quality = pd.concat([
    quality_snapshot(customers, "customers"),
    quality_snapshot(products, "products"),
    quality_snapshot(transactions, "transactions")
], ignore_index=True)

display(after_quality)
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 6. Verify revenue calculations

Revenue is calculated as quantity multiplied by unit price after applying the discount percentage.
"""))

cells.append(nbf.v4.new_code_cell("""
expected_revenue = (
    transactions["quantity"]
    * transactions["unit_price"]
    * (1 - transactions["discount_pct"])
).round(2)

print("Revenue calculation matches:",
      np.allclose(transactions["revenue"], expected_revenue))

print("Total cleaned revenue (KES):",
      round(transactions["revenue"].sum(), 2))
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 7. Save cleaned data and cleaning log

The cleaned datasets are saved as CSV files in `data/processed/` for reuse in later analysis.
"""))

cells.append(nbf.v4.new_code_cell("""
customers.to_csv(PROCESSED / "customers_clean.csv", index=False)
products.to_csv(PROCESSED / "products_clean.csv", index=False)
transactions.to_csv(PROCESSED / "transactions_clean.csv", index=False)
cleaning_log.to_csv(PROCESSED / "cleaning_log.csv", index=False)

print("Cleaned CSV files and cleaning log saved.")
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 8. Create and verify the SQLite database

We store the three cleaned tables in a SQLite database. This database will support SQL queries in the project.
"""))

cells.append(nbf.v4.new_code_cell("""
db_path = PROCESSED / "duka_electronics.db"

with sqlite3.connect(db_path) as conn:
    customers.to_sql("customers", conn, if_exists="replace", index=False)
    products.to_sql("products", conn, if_exists="replace", index=False)
    transactions.to_sql("transactions", conn, if_exists="replace", index=False)

    for table in ["customers", "products", "transactions"]:
        count = pd.read_sql_query(
            f"SELECT COUNT(*) AS row_count FROM {table}", conn
        )
        print(table, ":", count.loc[0, "row_count"], "rows")

print("\\\\nSQLite database saved to:", db_path)
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 9. Conclusion

The raw data was inspected across six quality dimensions, cleaned using a reusable Python function, and stored in CSV and SQLite formats.

**Important limitation:** The dataset is synthetic. Its structure and internal consistency can be tested, but it does not represent verified real-world Duka Electronics transactions.

The cleaned data is now ready for exploratory data analysis.
"""))

nb["cells"] = cells
nb["metadata"] = {
    "kernelspec": {
        "display_name": "Python 3",
        "language": "python",
        "name": "python3"
    },
    "language_info": {
        "name": "python"
    }
}

PROJECT_ROOT = Path(__file__).resolve().parent.parent
output = PROJECT_ROOT / "notebooks" / "01_cleaning.ipynb"
nbf.write(nb, output)

print("Notebook created successfully:", output)
print("Total cells:", len(cells))
