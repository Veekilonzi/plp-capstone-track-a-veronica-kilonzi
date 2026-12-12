
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

ROOT = Path(__file__).resolve().parent.parent
FIGURES = ROOT / "figures"
REPORTS = ROOT / "reports"
DATA = ROOT / "data" / "processed"

REPORTS.mkdir(exist_ok=True)

output = REPORTS / "visual_report.pdf"

kpis = pd.read_csv(DATA / "kpi_summary.csv")
segments = pd.read_csv(DATA / "rfm_segment_summary.csv")

with PdfPages(output) as pdf:

    # PAGE 1: Executive KPI overview
    fig = plt.figure(figsize=(11.7, 8.3))
    fig.suptitle(
        "DUKA ELECTRONICS\nRETAIL SALES AND CUSTOMER ANALYTICS",
        fontsize=19, fontweight="bold"
    )

    kpi_text = "\n".join(
        f"{row.iloc[0]}: {row.iloc[1]:,.2f}"
        for _, row in kpis.iterrows()
    )

    fig.text(
        0.12, 0.65, kpi_text,
        fontsize=16, linespacing=2
    )

    fig.text(
        0.12, 0.12,
        "Analysis based on synthetic educational data.\n"
        "Not actual Duka Electronics business performance.",
        fontsize=10
    )

    plt.axis("off")
    pdf.savefig(fig, bbox_inches="tight")
    plt.close(fig)

    # PAGE 2-7: Existing analytical charts
    charts = [
        ("monthly_revenue_eda.png", "Monthly Revenue Trends"),
        ("product_revenue_eda.png", "Product Revenue Performance"),
        ("branch_revenue_eda.png", "Branch Revenue Performance"),
        ("acquisition_channel_revenue.png", "Acquisition Channel Revenue"),
        ("rfm_segment_distribution.png", "Customer Segment Distribution"),
        ("rfm_segment_revenue.png", "Revenue by Customer Segment"),
    ]

    for filename, title in charts:
        path = FIGURES / filename

        if not path.exists():
            print(f"Missing chart: {filename}")
            continue

        fig, ax = plt.subplots(figsize=(11.7, 8.3))
        image = plt.imread(path)
        ax.imshow(image)
        ax.axis("off")
        fig.suptitle(title, fontsize=17, fontweight="bold")
        pdf.savefig(fig, bbox_inches="tight")
        plt.close(fig)

    # FINAL PAGE: RFM segment table
    fig, ax = plt.subplots(figsize=(11.7, 8.3))
    ax.axis("off")
    ax.set_title(
        "CUSTOMER SEGMENTATION SUMMARY",
        fontsize=17, fontweight="bold", pad=25
    )

    table_data = segments.copy()
    table_data["average_monetary"] = (
        table_data["average_monetary"].round(2)
    )

    ax.table(
        cellText=table_data.values,
        colLabels=table_data.columns,
        loc="center",
        cellLoc="center"
    )

    pdf.savefig(fig, bbox_inches="tight")
    plt.close(fig)

print(f"Visual report created: {output}")
print(f"File exists: {output.exists()}")
