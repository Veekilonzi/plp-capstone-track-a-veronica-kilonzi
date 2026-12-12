
from pathlib import Path
import nbformat as nbf

# Identify the main project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

nb = nbf.v4.new_notebook()
cells = []

cells.append(nbf.v4.new_markdown_cell("""
# 02 — Exploratory Data Analysis (EDA)
## Duka Electronics: Retail Sales and Customer Analytics

**Stakeholder:** Duka Electronics management team

**Purpose:** Explore sales trends, product performance, branch performance, sales channels and customer purchasing patterns to identify useful business insights.

**Data source:** Synthetic project-generated retail data.
"""))

cells.append(nbf.v4.new_code_cell("""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import sqlite3

PROJECT_ROOT = Path.cwd()
if PROJECT_ROOT.name == "notebooks":
    PROJECT_ROOT = PROJECT_ROOT.parent

DATA = PROJECT_ROOT / "data" / "processed"
FIGURES = PROJECT_ROOT / "figures"
FIGURES.mkdir(parents=True, exist_ok=True)

customers = pd.read_csv(DATA / "customers_clean.csv")
products = pd.read_csv(DATA / "products_clean.csv")
transactions = pd.read_csv(DATA / "transactions_clean.csv")

transactions["order_date"] = pd.to_datetime(transactions["order_date"])

print("Customers:", customers.shape)
print("Products:", products.shape)
print("Transactions:", transactions.shape)
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 1. Understand the cleaned datasets

We inspect the first records, column types and summary statistics to understand the structure of the data.
"""))

cells.append(nbf.v4.new_code_cell("""
display(customers.head())
display(products.head())
display(transactions.head())

print("\\\\nTransaction summary:")
display(transactions.describe(include="all").T)
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 2. Overall sales performance

We calculate key performance indicators (KPIs):

- Total revenue
- Number of orders
- Units sold
- Average order value
- Number of unique customers
"""))

cells.append(nbf.v4.new_code_cell("""
total_revenue = transactions["revenue"].sum()
total_orders = transactions["transaction_id"].nunique()
total_units = transactions["quantity"].sum()
average_order_value = total_revenue / total_orders
active_customers = transactions["customer_id"].nunique()

kpi_summary = pd.DataFrame({
    "Metric": [
        "Total Revenue (KES)",
        "Total Orders",
        "Units Sold",
        "Average Order Value (KES)",
        "Active Customers"
    ],
    "Value": [
        round(total_revenue, 2),
        total_orders,
        total_units,
        round(average_order_value, 2),
        active_customers
    ]
})

display(kpi_summary)
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 3. Monthly revenue trends

Monthly revenue analysis helps management understand changes in sales performance over time.
"""))

cells.append(nbf.v4.new_code_cell("""
transactions["year_month"] = (
    transactions["order_date"].dt.to_period("M").astype(str)
)

monthly_revenue = (
    transactions.groupby("year_month")["revenue"]
    .sum()
    .reset_index()
)

monthly_revenue = monthly_revenue.sort_values("year_month")

display(monthly_revenue)

plt.figure(figsize=(12, 5))
plt.plot(
    monthly_revenue["year_month"],
    monthly_revenue["revenue"],
    marker="o"
)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (KES)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig(FIGURES / "monthly_revenue_eda.png", dpi=300)
plt.show()
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 4. Product performance

We compare products based on revenue, quantity sold and number of transactions.
"""))

cells.append(nbf.v4.new_code_cell("""
product_sales = (
    transactions.groupby("product_id")
    .agg(
        revenue=("revenue", "sum"),
        units_sold=("quantity", "sum"),
        orders=("transaction_id", "nunique")
    )
    .reset_index()
    .merge(products[["product_id", "product_name", "category"]],
           on="product_id", how="left")
    .sort_values("revenue", ascending=False)
)

display(product_sales)

plt.figure(figsize=(11, 6))
plt.barh(product_sales["product_name"], product_sales["revenue"])
plt.title("Revenue by Product")
plt.xlabel("Revenue (KES)")
plt.ylabel("Product")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig(FIGURES / "product_revenue_eda.png", dpi=300)
plt.show()
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 5. Branch performance

This analysis identifies which branches contribute the most revenue and sales volume.
"""))

cells.append(nbf.v4.new_code_cell("""
branch_sales = (
    transactions.groupby("branch")
    .agg(
        revenue=("revenue", "sum"),
        orders=("transaction_id", "nunique"),
        units_sold=("quantity", "sum")
    )
    .reset_index()
    .sort_values("revenue", ascending=False)
)

display(branch_sales)

plt.figure(figsize=(9, 5))
plt.bar(branch_sales["branch"], branch_sales["revenue"])
plt.title("Revenue by Branch")
plt.xlabel("Branch")
plt.ylabel("Revenue (KES)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(FIGURES / "branch_revenue_eda.png", dpi=300)
plt.show()
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 6. Sales channel performance

We compare revenue and order volumes across sales channels.
"""))

cells.append(nbf.v4.new_code_cell("""
channel_sales = (
    transactions.groupby("sales_channel")
    .agg(
        revenue=("revenue", "sum"),
        orders=("transaction_id", "nunique"),
        units_sold=("quantity", "sum")
    )
    .reset_index()
    .sort_values("revenue", ascending=False)
)

display(channel_sales)

plt.figure(figsize=(8, 5))
plt.bar(channel_sales["sales_channel"], channel_sales["revenue"])
plt.title("Revenue by Sales Channel")
plt.xlabel("Sales Channel")
plt.ylabel("Revenue (KES)")
plt.xticks(rotation=25)
plt.tight_layout()
plt.savefig(FIGURES / "channel_revenue_eda.png", dpi=300)
plt.show()
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 7. Customer purchasing patterns

We examine customer revenue contributions and compare customer activity across counties.
"""))

cells.append(nbf.v4.new_code_cell("""
customer_sales = (
    transactions.groupby("customer_id")
    .agg(
        total_spend=("revenue", "sum"),
        orders=("transaction_id", "nunique"),
        units_purchased=("quantity", "sum")
    )
    .reset_index()
    .merge(
        customers[["customer_id", "county", "acquisition_channel"]],
        on="customer_id",
        how="left"
    )
    .sort_values("total_spend", ascending=False)
)

print("Top 10 customers by revenue:")
display(customer_sales.head(10))

county_sales = (
    customer_sales.groupby("county")
    .agg(
        customers=("customer_id", "nunique"),
        revenue=("total_spend", "sum"),
        orders=("orders", "sum")
    )
    .reset_index()
    .sort_values("revenue", ascending=False)
)

print("Customer revenue by county:")
display(county_sales)
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 8. Revenue by customer acquisition channel

We explore whether customer acquisition channels are associated with different revenue contributions.
"""))

cells.append(nbf.v4.new_code_cell("""
acquisition_sales = (
    customer_sales.groupby("acquisition_channel")
    .agg(
        customers=("customer_id", "nunique"),
        revenue=("total_spend", "sum"),
        average_customer_spend=("total_spend", "mean")
    )
    .reset_index()
    .sort_values("revenue", ascending=False)
)

display(acquisition_sales)

plt.figure(figsize=(8, 5))
plt.bar(
    acquisition_sales["acquisition_channel"],
    acquisition_sales["revenue"]
)
plt.title("Revenue by Customer Acquisition Channel")
plt.xlabel("Acquisition Channel")
plt.ylabel("Revenue (KES)")
plt.xticks(rotation=25)
plt.tight_layout()
plt.savefig(FIGURES / "acquisition_channel_revenue.png", dpi=300)
plt.show()
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 9. Discount and revenue analysis

We examine how discounts vary and their relationship with transaction revenue. This is descriptive analysis and does not establish that discounts cause higher or lower sales.
"""))

cells.append(nbf.v4.new_code_cell("""
discount_summary = transactions[["discount_pct", "revenue"]].describe()
display(discount_summary)

plt.figure(figsize=(8, 5))
plt.scatter(
    transactions["discount_pct"] * 100,
    transactions["revenue"],
    alpha=0.5
)
plt.title("Discount Percentage and Transaction Revenue")
plt.xlabel("Discount (%)")
plt.ylabel("Revenue (KES)")
plt.tight_layout()
plt.savefig(FIGURES / "discount_revenue_eda.png", dpi=300)
plt.show()

print(
    "Correlation between discount percentage and revenue:",
    round(transactions["discount_pct"].corr(transactions["revenue"]), 3)
)
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 10. Key exploratory findings

The following code identifies the highest-performing product, branch, sales channel and month. These findings describe the synthetic dataset only.
"""))

cells.append(nbf.v4.new_code_cell("""
top_product = product_sales.iloc[0]
top_branch = branch_sales.iloc[0]
top_channel = channel_sales.iloc[0]
best_month = monthly_revenue.loc[monthly_revenue["revenue"].idxmax()]

print("KEY FINDINGS")
print("Highest-revenue product:", top_product["product_name"])
print("Highest-revenue branch:", top_branch["branch"])
print("Highest-revenue sales channel:", top_channel["sales_channel"])
print("Highest-revenue month:", best_month["year_month"])
print("Total revenue (KES):", round(total_revenue, 2))
print("Total orders:", total_orders)
print("Active customers:", active_customers)
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 11. Export analytical summary tables

We save the summary tables for use in the executive report and dashboard.
"""))

cells.append(nbf.v4.new_code_cell("""
product_sales.to_csv(DATA / "product_sales_summary.csv", index=False)
branch_sales.to_csv(DATA / "branch_sales_summary.csv", index=False)
channel_sales.to_csv(DATA / "channel_sales_summary.csv", index=False)
monthly_revenue.to_csv(DATA / "monthly_revenue_summary.csv", index=False)
customer_sales.to_csv(DATA / "customer_sales_summary.csv", index=False)
county_sales.to_csv(DATA / "county_sales_summary.csv", index=False)
kpi_summary.to_csv(DATA / "kpi_summary.csv", index=False)

print("EDA summary tables saved in data/processed/.")
print("Charts saved in figures/.")
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 12. Conclusion

This notebook explored overall sales, monthly trends, product performance, branch performance, sales channels and customer purchasing patterns.

The findings will help guide further statistical analysis and customer segmentation in Notebook 03.

**Limitation:** All results describe synthetic educational data and must not be presented as verified real-world business performance.
"""))

nb["cells"] = cells
nb["metadata"] = {
    "kernelspec": {
        "display_name": "Python 3",
        "language": "python",
        "name": "python3"
    },
    "language_info": {"name": "python"}
}

output = PROJECT_ROOT / "notebooks" / "02_eda.ipynb"
nbf.write(nb, output)

print("EDA notebook created successfully:", output)
print("Total cells:", len(cells))
