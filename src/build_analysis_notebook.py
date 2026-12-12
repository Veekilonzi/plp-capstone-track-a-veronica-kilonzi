
from pathlib import Path
import nbformat as nbf

PROJECT_ROOT = Path(__file__).resolve().parent.parent

nb = nbf.v4.new_notebook()
cells = []

cells.append(nbf.v4.new_markdown_cell("""
# 03 — Statistical Analysis and Customer Segmentation
## Duka Electronics: Retail Sales and Customer Analytics

**Stakeholder:** Duka Electronics management team

**Purpose:** Apply statistical techniques to understand customer purchasing behaviour, identify valuable customer segments and develop evidence-based business recommendations.

**Data source:** Synthetic project-generated retail data.
"""))

cells.append(nbf.v4.new_code_cell("""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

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

print("Customers:", len(customers))
print("Products:", len(products))
print("Transactions:", len(transactions))
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 1. Prepare customer-level data

We aggregate transaction records to calculate customer-level spending, purchase frequency and last purchase date.
"""))

cells.append(nbf.v4.new_code_cell("""
analysis_date = transactions["order_date"].max() + pd.Timedelta(days=1)

rfm = transactions.groupby("customer_id").agg(
    recency=("order_date", lambda x: (analysis_date - x.max()).days),
    frequency=("transaction_id", "nunique"),
    monetary=("revenue", "sum")
).reset_index()

rfm = rfm.merge(
    customers[["customer_id", "county", "acquisition_channel"]],
    on="customer_id",
    how="left"
)

display(rfm.head())
display(rfm[["recency", "frequency", "monetary"]].describe())
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 2. RFM scoring

RFM means:

- **Recency:** How recently a customer purchased. Lower values are better.
- **Frequency:** How often a customer purchased. Higher values are better.
- **Monetary:** How much a customer spent. Higher values are better.

Customers are assigned scores from 1 to 4 using quartiles. A score of 4 represents the strongest quartile for each measure.
"""))

cells.append(nbf.v4.new_code_cell("""
rfm["R_score"] = pd.qcut(
    rfm["recency"].rank(method="first"),
    4,
    labels=[4, 3, 2, 1]
).astype(int)

rfm["F_score"] = pd.qcut(
    rfm["frequency"].rank(method="first"),
    4,
    labels=[1, 2, 3, 4]
).astype(int)

rfm["M_score"] = pd.qcut(
    rfm["monetary"].rank(method="first"),
    4,
    labels=[1, 2, 3, 4]
).astype(int)

rfm["RFM_score"] = (
    rfm["R_score"].astype(str)
    + rfm["F_score"].astype(str)
    + rfm["M_score"].astype(str)
)

display(rfm.head(10))
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 3. Create customer segments

We group customers into understandable segments using their RFM scores.

The segment labels are analytical categories based on this dataset, not independently verified customer characteristics.
"""))

cells.append(nbf.v4.new_code_cell("""
def assign_segment(row):
    if row["R_score"] >= 3 and row["F_score"] >= 3 and row["M_score"] >= 3:
        return "Champions"
    elif row["R_score"] >= 3 and row["F_score"] >= 2:
        return "Loyal Customers"
    elif row["R_score"] == 4 and row["F_score"] == 1:
        return "New Customers"
    elif row["R_score"] <= 2 and row["F_score"] >= 3:
        return "At Risk"
    elif row["R_score"] == 1 and row["F_score"] == 1:
        return "Lost Customers"
    else:
        return "Potential Loyalists"

rfm["segment"] = rfm.apply(assign_segment, axis=1)

segment_summary = (
    rfm.groupby("segment")
    .agg(
        customers=("customer_id", "nunique"),
        average_recency=("recency", "mean"),
        average_frequency=("frequency", "mean"),
        average_monetary=("monetary", "mean"),
        total_revenue=("monetary", "sum")
    )
    .reset_index()
    .sort_values("total_revenue", ascending=False)
)

segment_summary["revenue_share_pct"] = (
    segment_summary["total_revenue"]
    / segment_summary["total_revenue"].sum() * 100
).round(2)

display(segment_summary)
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 4. Visualise customer segments

The chart shows how many customers belong to each RFM segment.
"""))

cells.append(nbf.v4.new_code_cell("""
segment_counts = (
    rfm["segment"].value_counts().sort_values(ascending=False)
)

plt.figure(figsize=(10, 5))
plt.bar(segment_counts.index, segment_counts.values)
plt.title("Customer Distribution by RFM Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(FIGURES / "rfm_segment_distribution.png", dpi=300)
plt.show()
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 5. Compare spending across customer segments

We compare total revenue generated by each customer segment.
"""))

cells.append(nbf.v4.new_code_cell("""
plt.figure(figsize=(10, 5))
plt.bar(
    segment_summary["segment"],
    segment_summary["total_revenue"]
)
plt.title("Revenue by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Revenue (KES)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(FIGURES / "rfm_segment_revenue.png", dpi=300)
plt.show()
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 6. Correlation analysis

We calculate correlations between recency, frequency and monetary value.

Correlation identifies associations, not causation.
"""))

cells.append(nbf.v4.new_code_cell("""
correlation_matrix = rfm[
    ["recency", "frequency", "monetary"]
].corr()

display(correlation_matrix)

plt.figure(figsize=(7, 5))
plt.imshow(correlation_matrix, aspect="auto")
plt.colorbar(label="Correlation")
plt.xticks(range(3), correlation_matrix.columns)
plt.yticks(range(3), correlation_matrix.index)
plt.title("RFM Correlation Matrix")
plt.tight_layout()
plt.savefig(FIGURES / "rfm_correlation.png", dpi=300)
plt.show()
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 7. Statistical hypothesis test: spending by acquisition channel

We test whether average customer spending differs between the two largest acquisition channels.

**Null hypothesis (H0):** The mean customer spending is equal between the two largest acquisition channels.

**Alternative hypothesis (H1):** The mean customer spending differs between the two largest acquisition channels.

We use Welch's independent samples t-test, which does not assume equal variances.
"""))

cells.append(nbf.v4.new_code_cell("""
channel_counts = customers["acquisition_channel"].value_counts()
selected_channels = channel_counts.head(2).index.tolist()

print("Selected channels:", selected_channels)

spending_by_channel = []

for channel in selected_channels:
    customer_ids = customers.loc[
        customers["acquisition_channel"] == channel,
        "customer_id"
    ]

    values = rfm.loc[
        rfm["customer_id"].isin(customer_ids),
        "monetary"
    ].dropna()

    spending_by_channel.append(values)

group_a, group_b = spending_by_channel

t_statistic, p_value = stats.ttest_ind(
    group_a,
    group_b,
    equal_var=False
)

print("Mean spending -", selected_channels[0], ":", round(group_a.mean(), 2))
print("Mean spending -", selected_channels[1], ":", round(group_b.mean(), 2))
print("T-statistic:", round(t_statistic, 4))
print("P-value:", round(p_value, 6))

alpha = 0.05

if p_value < alpha:
    print("Decision: Reject the null hypothesis.")
else:
    print("Decision: Fail to reject the null hypothesis.")
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 8. Interpret the hypothesis test

A p-value below 0.05 provides evidence of a difference in average spending between the selected channels under the test assumptions.

A p-value at or above 0.05 means there is insufficient evidence to establish a difference.

The test does not prove that acquisition channel causes spending differences. Customer characteristics and other factors may influence the results.
"""))

cells.append(nbf.v4.new_code_cell("""
test_results = pd.DataFrame({
    "metric": [
        "Channel A",
        "Channel B",
        "Mean spending A",
        "Mean spending B",
        "T-statistic",
        "P-value",
        "Significance level"
    ],
    "value": [
        selected_channels[0],
        selected_channels[1],
        round(group_a.mean(), 2),
        round(group_b.mean(), 2),
        round(t_statistic, 4),
        round(p_value, 6),
        alpha
    ]
})

display(test_results)
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 9. Compare customer spending by county

We compare the number of customers and average customer spending across counties.
"""))

cells.append(nbf.v4.new_code_cell("""
county_summary = (
    rfm.groupby("county")
    .agg(
        customers=("customer_id", "nunique"),
        average_spending=("monetary", "mean"),
        total_spending=("monetary", "sum")
    )
    .reset_index()
    .sort_values("total_spending", ascending=False)
)

display(county_summary)

plt.figure(figsize=(9, 5))
plt.bar(county_summary["county"], county_summary["total_spending"])
plt.title("Customer Spending by County")
plt.xlabel("County")
plt.ylabel("Revenue (KES)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(FIGURES / "county_customer_spending.png", dpi=300)
plt.show()
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 10. Business recommendations

The recommendations below are linked to the measured customer segments and should be treated as proposed actions for management to evaluate.

1. **Champions:** Consider loyalty rewards and early access to relevant offers.
2. **Loyal Customers:** Encourage repeat purchases through relevant product bundles.
3. **Potential Loyalists:** Test follow-up campaigns and monitor repeat purchases.
4. **At Risk:** Test customer re-engagement campaigns and track response rates.
5. **New Customers:** Improve onboarding and encourage a second purchase.
6. **Lost Customers:** Test carefully targeted win-back campaigns before allocating substantial resources.

Campaign effectiveness should be evaluated through controlled experiments.
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 11. Export analytical results

We save RFM scores, segment summaries, county summaries and hypothesis test results for reporting and dashboard development.
"""))

cells.append(nbf.v4.new_code_cell("""
rfm.to_csv(DATA / "customer_rfm_analysis.csv", index=False)
segment_summary.to_csv(DATA / "rfm_segment_summary.csv", index=False)
county_summary.to_csv(DATA / "rfm_county_summary.csv", index=False)
test_results.to_csv(DATA / "hypothesis_test_results.csv", index=False)

print("Analysis outputs saved successfully.")
print("RFM customers:", len(rfm))
print("Segments:", rfm["segment"].nunique())
print("Charts saved in:", FIGURES)
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 12. Conclusion and limitations

This notebook applied RFM analysis, customer segmentation, correlation analysis and a Welch independent samples t-test.

The outputs can help management prioritise customer engagement and further investigate differences in purchasing behaviour.

**Limitations:**
- The dataset is synthetic and does not represent verified real-world transactions.
- Correlation does not establish causation.
- Statistical tests depend on assumptions and sample characteristics.
- RFM segment boundaries are based on quartiles within this dataset.
- Proposed campaigns require further testing before implementation.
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

output = PROJECT_ROOT / "notebooks" / "03_analysis.ipynb"
nbf.write(nb, output)

print("Analysis notebook created successfully:", output)
print("Total cells:", len(cells))
