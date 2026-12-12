
import pandas as pd


def clean_dataset(customers, products, transactions):
    """
    Clean the Duka Electronics customer, product and transaction tables.

    Returns:
        clean_tables: Dictionary containing the three cleaned tables.
        cleaning_log: DataFrame describing every cleaning action.
    """

    cleaning_records = []

    def record(table, issue, affected, action):
        cleaning_records.append({
            "table": table,
            "issue": issue,
            "rows_affected": int(affected),
            "action_taken": action
        })

    # Work on copies to preserve the original raw data
    customers = customers.copy()
    products = products.copy()
    transactions = transactions.copy()

    # ------------------------------------------
    # 1. CLEAN CUSTOMERS
    # ------------------------------------------

    before = len(customers)
    customers = customers.dropna(subset=["customer_id"])
    record(
        "customers",
        "Missing customer IDs",
        before - len(customers),
        "Removed records without customer IDs"
    )

    before = len(customers)
    customers = customers.drop_duplicates(subset=["customer_id"])
    record(
        "customers",
        "Duplicate customer IDs",
        before - len(customers),
        "Kept the first occurrence of each customer"
    )

    customers["county"] = (
        customers["county"].fillna("Unknown").astype(str).str.strip()
    )

    customers["acquisition_channel"] = (
        customers["acquisition_channel"]
        .fillna("Unknown").astype(str).str.strip()
    )

    customers["registration_date"] = pd.to_datetime(
        customers["registration_date"], errors="coerce"
    )

    before = len(customers)
    customers = customers.dropna(subset=["registration_date"])
    record(
        "customers",
        "Invalid registration dates",
        before - len(customers),
        "Removed records with invalid registration dates"
    )

    # ------------------------------------------
    # 2. CLEAN PRODUCTS
    # ------------------------------------------

    before = len(products)
    products = products.dropna(subset=["product_id"])
    record(
        "products",
        "Missing product IDs",
        before - len(products),
        "Removed records without product IDs"
    )

    before = len(products)
    products = products.drop_duplicates(subset=["product_id"])
    record(
        "products",
        "Duplicate product IDs",
        before - len(products),
        "Kept the first occurrence of each product"
    )

    products["product_name"] = (
        products["product_name"].fillna("Unknown").astype(str).str.strip()
    )

    products["category"] = (
        products["category"].fillna("Unknown").astype(str).str.strip()
    )

    products["unit_price"] = pd.to_numeric(
        products["unit_price"], errors="coerce"
    )

    before = len(products)
    products = products[
        products["unit_price"].notna() &
        (products["unit_price"] > 0)
    ]
    record(
        "products",
        "Missing or invalid product prices",
        before - len(products),
        "Removed records with missing or non-positive prices"
    )

    # ------------------------------------------
    # 3. CLEAN TRANSACTIONS
    # ------------------------------------------

    before = len(transactions)
    transactions = transactions.dropna(subset=["transaction_id"])
    record(
        "transactions",
        "Missing transaction IDs",
        before - len(transactions),
        "Removed records without transaction IDs"
    )

    before = len(transactions)
    transactions = transactions.drop_duplicates(
        subset=["transaction_id"]
    )
    record(
        "transactions",
        "Duplicate transaction IDs",
        before - len(transactions),
        "Kept the first occurrence of each transaction"
    )

    transactions["order_date"] = pd.to_datetime(
        transactions["order_date"], errors="coerce"
    )

    before = len(transactions)
    transactions = transactions.dropna(subset=["order_date"])
    record(
        "transactions",
        "Missing or invalid order dates",
        before - len(transactions),
        "Removed records with invalid order dates"
    )

    transactions["quantity"] = pd.to_numeric(
        transactions["quantity"], errors="coerce"
    )

    transactions["unit_price"] = pd.to_numeric(
        transactions["unit_price"], errors="coerce"
    )

    before = len(transactions)
    transactions = transactions[
        transactions["quantity"].notna() &
        (transactions["quantity"] > 0)
    ]
    record(
        "transactions",
        "Missing or non-positive quantities",
        before - len(transactions),
        "Removed records with invalid quantities"
    )

    before = len(transactions)
    transactions = transactions[
        transactions["unit_price"].notna() &
        (transactions["unit_price"] > 0)
    ]
    record(
        "transactions",
        "Missing or non-positive unit prices",
        before - len(transactions),
        "Removed records with invalid prices"
    )

    # Fill missing categorical values
    for column in ["branch", "sales_channel", "payment_method"]:
        before = transactions[column].isna().sum()

        transactions[column] = (
            transactions[column].fillna("Unknown").astype(str).str.strip()
        )

        record(
            "transactions",
            f"Missing {column}",
            before,
            f"Replaced missing {column} values with Unknown"
        )

    # ------------------------------------------
    # 4. CHECK REFERENTIAL INTEGRITY
    # ------------------------------------------

    valid_customers = set(customers["customer_id"])
    valid_products = set(products["product_id"])

    before = len(transactions)

    transactions = transactions[
        transactions["customer_id"].isin(valid_customers) &
        transactions["product_id"].isin(valid_products)
    ]

    record(
        "transactions",
        "Invalid customer or product references",
        before - len(transactions),
        "Removed transactions without matching customer and product records"
    )

    # ------------------------------------------
    # 5. CREATE REVENUE FIELD
    # ------------------------------------------

    transactions["revenue"] = (
        transactions["quantity"] *
        transactions["unit_price"] *
        (1 - transactions["discount_pct"])
    ).round(2)

    # Reset indexes
    customers = customers.reset_index(drop=True)
    products = products.reset_index(drop=True)
    transactions = transactions.reset_index(drop=True)

    clean_tables = {
        "customers": customers,
        "products": products,
        "transactions": transactions
    }

    cleaning_log = pd.DataFrame(cleaning_records)

    return clean_tables, cleaning_log
