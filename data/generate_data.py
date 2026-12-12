
from pathlib import Path

import numpy as np
import pandas as pd


# Reproducible synthetic Duka Electronics dataset
SEED = 77
N_TRANSACTIONS = 8000

rng = np.random.default_rng(SEED)

# Project directories
PROJECT_DIR = Path(__file__).resolve().parent
RAW_DIR = PROJECT_DIR / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# 1. CUSTOMERS TABLE
# --------------------------------------------------

n_customers = 1500

counties = [
    "Nairobi", "Mombasa", "Nakuru",
    "Kisumu", "Kiambu", "Uasin Gishu"
]

customer_channels = ["Online", "Social Media", "Referral", "Walk-in"]

customers = pd.DataFrame({
    "customer_id": [
        f"CUST{i:05d}" for i in range(1, n_customers + 1)
    ],
    "county": rng.choice(
        counties,
        n_customers,
        p=[0.30, 0.16, 0.15, 0.14, 0.13, 0.12]
    ),
    "registration_date": rng.choice(
        pd.date_range("2024-01-01", "2025-12-31"),
        n_customers
    ),
    "acquisition_channel": rng.choice(
        customer_channels,
        n_customers
    )
})


# --------------------------------------------------
# 2. PRODUCTS TABLE
# --------------------------------------------------

products = pd.DataFrame({
    "product_id": [
        f"PROD{i:03d}" for i in range(1, 13)
    ],
    "product_name": [
        "Laptop", "Smartphone", "Tablet",
        "Headphones", "Smartwatch", "Monitor",
        "Keyboard", "Mouse", "Printer",
        "Router", "Speaker", "Power Bank"
    ],
    "category": [
        "Computers", "Phones", "Computers",
        "Accessories", "Accessories", "Computers",
        "Accessories", "Accessories", "Office Equipment",
        "Networking", "Accessories", "Accessories"
    ],
    "unit_price": [
        85000, 45000, 32000,
        6500, 12000, 28000,
        3500, 1800, 22000,
        5500, 8000, 4000
    ]
})


# --------------------------------------------------
# 3. TRANSACTIONS TABLE
# --------------------------------------------------

branches = [
    "Nairobi", "Mombasa", "Nakuru",
    "Kisumu", "Eldoret"
]

sales_channels = ["In-store", "Online", "Phone Order"]
payment_methods = ["M-Pesa", "Card", "Cash", "Bank Transfer"]

product_ids = products["product_id"].to_numpy()
customer_ids = customers["customer_id"].to_numpy()

product_prices = products.set_index(
    "product_id"
)["unit_price"].to_dict()

transaction_products = rng.choice(
    product_ids, N_TRANSACTIONS
)

transaction_customers = rng.choice(
    customer_ids, N_TRANSACTIONS
)

transactions = pd.DataFrame({
    "transaction_id": [
        f"TXN{i:06d}" for i in range(1, N_TRANSACTIONS + 1)
    ],
    "customer_id": transaction_customers,
    "product_id": transaction_products,
    "order_date": rng.choice(
        pd.date_range("2025-01-01", "2026-12-10"),
        N_TRANSACTIONS
    ),
    "quantity": rng.integers(1, 6, N_TRANSACTIONS),
    "unit_price": [
        product_prices[p] for p in transaction_products
    ],
    "discount_pct": rng.choice(
        [0.00, 0.05, 0.10, 0.15],
        N_TRANSACTIONS,
        p=[0.45, 0.30, 0.20, 0.05]
    ),
    "branch": rng.choice(branches, N_TRANSACTIONS),
    "sales_channel": rng.choice(
        sales_channels, N_TRANSACTIONS
    ),
    "payment_method": rng.choice(
        payment_methods, N_TRANSACTIONS
    )
})


# --------------------------------------------------
# 4. INTRODUCE CONTROLLED DATA-QUALITY ISSUES
# --------------------------------------------------

# Missing sales channels
missing_channel = rng.choice(
    transactions.index, 15, replace=False
)
transactions.loc[missing_channel, "sales_channel"] = np.nan

# Missing payment methods
missing_payment = rng.choice(
    transactions.index, 20, replace=False
)
transactions.loc[missing_payment, "payment_method"] = np.nan

# Invalid quantities
invalid_quantity = rng.choice(
    transactions.index, 5, replace=False
)
transactions.loc[invalid_quantity, "quantity"] = 0

# Invalid unit prices
invalid_price = rng.choice(
    transactions.index, 3, replace=False
)
transactions.loc[invalid_price, "unit_price"] = -1

# Add 10 duplicate transaction records
duplicates = transactions.sample(
    n=10, random_state=SEED
)

transactions = pd.concat(
    [transactions, duplicates],
    ignore_index=True
)


# --------------------------------------------------
# 5. SAVE DATASETS
# --------------------------------------------------

customers.to_csv(
    RAW_DIR / "customers.csv", index=False
)

products.to_csv(
    RAW_DIR / "products.csv", index=False
)

transactions.to_csv(
    RAW_DIR / "transactions.csv", index=False
)


# --------------------------------------------------
# 6. DISPLAY GENERATION SUMMARY
# --------------------------------------------------

print("DUKA ELECTRONICS DATA GENERATION COMPLETE")
print("-" * 45)

print(f"Customers: {len(customers):,}")
print(f"Products: {len(products):,}")
print(f"Transactions: {len(transactions):,}")

print("\nFiles saved in:", RAW_DIR)

print("\nTransaction preview:")
print(transactions.head())

print("\nData generation completed successfully!")
