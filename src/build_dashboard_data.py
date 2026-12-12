
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed"

transactions = pd.read_csv(DATA / "transactions_clean.csv")
customers = pd.read_csv(DATA / "customers_clean.csv")
products = pd.read_csv(DATA / "products_clean.csv")
rfm = pd.read_csv(DATA / "customer_rfm_analysis.csv")

# Join transactions with customer information
dashboard = transactions.merge(
    customers[["customer_id", "county", "acquisition_channel"]],
    on="customer_id",
    how="left",
    suffixes=("", "_customer")
)

# Join product information
dashboard = dashboard.merge(
    products[["product_id", "product_name", "category"]],
    on="product_id",
    how="left"
)

# Join customer RFM segments
dashboard = dashboard.merge(
    rfm[["customer_id", "segment", "recency", "frequency", "monetary"]],
    on="customer_id",
    how="left"
)

# Create Looker Studio-friendly date fields
dashboard["order_date"] = pd.to_datetime(
    dashboard["order_date"], errors="coerce"
)
dashboard["order_date_parsed"] = dashboard["order_date"].dt.strftime(
    "%Y-%m-%d"
)
dashboard["year_month"] = dashboard["order_date"].dt.strftime(
    "%Y-%m"
)
dashboard["year"] = dashboard["order_date"].dt.year

# Export dashboard dataset
output = DATA / "dashboard_data.csv"
dashboard.to_csv(output, index=False)

print("DASHBOARD DATA CREATED")
print("Rows:", len(dashboard))
print("Columns:", len(dashboard.columns))
print("Missing product names:", dashboard["product_name"].isna().sum())
print("Missing customer segments:", dashboard["segment"].isna().sum())
print("Date range:",
      dashboard["order_date"].min(),
      "to",
      dashboard["order_date"].max())
print("Output:", output)
print("File exists:", output.exists())
