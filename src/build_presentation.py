
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

ROOT = Path(__file__).resolve().parent.parent
FIGURES = ROOT / "figures"
REPORTS = ROOT / "reports"
REPORTS.mkdir(exist_ok=True)

OUTPUT = REPORTS / "capstone_presentation.pptx"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

NAVY = RGBColor(24, 39, 75)
BLUE = RGBColor(55, 105, 190)
LIGHT = RGBColor(242, 246, 252)
WHITE = RGBColor(255, 255, 255)
DARK = RGBColor(40, 48, 60)
GREY = RGBColor(110, 120, 135)
TEAL = RGBColor(35, 160, 150)


def add_background(slide, color=LIGHT):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0,
        prs.slide_width, prs.slide_height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    slide.shapes._spTree.remove(shape._element)
    slide.shapes._spTree.insert(2, shape._element)


def add_text(slide, text, x, y, w, h, size=20,
             color=DARK, bold=False, align=None):
    box = slide.shapes.add_textbox(
        Inches(x), Inches(y), Inches(w), Inches(h)
    )
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.08)
    tf.margin_right = Inches(0.08)
    tf.margin_top = Inches(0.04)
    tf.margin_bottom = Inches(0.04)

    p = tf.paragraphs[0]
    p.text = text
    p.font.name = "Aptos"
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color
    if align is not None:
        p.alignment = align
    return box


def add_title(slide, title, subtitle=None):
    add_text(slide, title, 0.65, 0.35, 12, 0.65,
             size=29, color=NAVY, bold=True)
    if subtitle:
        add_text(slide, subtitle, 0.7, 1.05, 12, 0.4,
                 size=13, color=GREY)


def add_bullets(slide, items, x=0.9, y=1.7, w=11.5,
                font_size=21, gap=0.75):
    for i, item in enumerate(items):
        add_text(slide, "• " + item, x, y + i * gap,
                 w, 0.6, size=font_size, color=DARK)


def add_footer(slide, number):
    add_text(
        slide,
        f"Duka Electronics | Synthetic educational dataset | {number}",
        0.65, 7.12, 12, 0.2, size=9, color=GREY
    )


def new_slide(title, subtitle=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide)
    add_title(slide, title, subtitle)
    add_footer(slide, len(prs.slides))
    return slide


def add_chart(slide, filename, x, y, w, h):
    path = FIGURES / filename
    if path.exists():
        slide.shapes.add_picture(
            str(path), Inches(x), Inches(y),
            width=Inches(w), height=Inches(h)
        )
        return True
    return False


# SLIDE 1: TITLE
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, NAVY)
add_text(slide, "DUKA ELECTRONICS", 0.9, 1.2, 11.5, 0.6,
         size=24, color=TEAL, bold=True)
add_text(slide, "Retail Sales and\nCustomer Analytics",
         0.9, 2.0, 11.5, 1.8, size=38, color=WHITE, bold=True)
add_text(slide, "PLP Data Analytics Capstone Project | Track A",
         0.95, 4.25, 11, 0.5, size=19, color=WHITE)
add_text(slide, "Prepared by: Veronica Kilonzi",
         0.95, 5.0, 11, 0.4, size=17, color=WHITE)
add_text(slide, "Stakeholder: Duka Electronics Management Team",
         0.95, 5.55, 11, 0.4, size=15, color=WHITE)
add_text(slide, "All results use synthetic educational data.",
         0.95, 6.65, 11, 0.3, size=12, color=RGBColor(210, 220, 235))


# SLIDE 2: BUSINESS PROBLEM
slide = new_slide(
    "1. Business Problem and Decision",
    "Understanding sales performance and customer purchasing behaviour"
)
add_bullets(slide, [
    "Management needs a clearer view of revenue trends and sales performance.",
    "Product and branch performance can guide resource allocation.",
    "Customer purchasing patterns can help improve retention.",
    "Main decision: where should sales and marketing resources be focused?"
], y=1.8, font_size=21, gap=0.9)


# SLIDE 3: DATA AND METHOD
slide = new_slide(
    "2. Data and Analytical Approach",
    "A reproducible Python, SQL and Excel analytics workflow"
)
add_bullets(slide, [
    "8,010 raw transaction records; 7,992 retained after cleaning.",
    "1,500 synthetic customers and 12 products.",
    "Data quality checks addressed duplicates, invalid values and missing categories.",
    "Tools: Python, pandas, SQLite, SQL, statistical testing and Excel.",
    "Analysis: KPIs, trends, product and branch performance, and RFM segmentation."
], y=1.65, font_size=19, gap=0.82)


# SLIDE 4: KPI SCORECARD
slide = new_slide(
    "3. Overall Business Performance",
    "Key performance indicators from the cleaned synthetic dataset"
)
kpis = [
    ("Total Revenue", "KES 482.61M"),
    ("Orders", "7,992"),
    ("Units Sold", "23,754"),
    ("Average Order Value", "KES 60,387"),
    ("Active Customers", "1,494")
]
for i, (label, value) in enumerate(kpis):
    x = 0.65 + (i % 3) * 4.15
    y = 1.8 + (i // 3) * 2.0
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(x), Inches(y), Inches(3.65), Inches(1.35)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = WHITE
    shape.line.color.rgb = BLUE
    add_text(slide, label, x + 0.15, y + 0.18, 3.35, 0.35,
             size=15, color=GREY, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, value, x + 0.12, y + 0.62, 3.4, 0.48,
             size=23, color=NAVY, bold=True, align=PP_ALIGN.CENTER)


# SLIDE 5: PRODUCT AND BRANCH PERFORMANCE
slide = new_slide(
    "4. Product and Branch Performance",
    "Identifying leading contributors to revenue"
)
add_text(slide, "PRODUCT PERFORMANCE", 0.9, 1.55, 5.4, 0.4,
         size=17, color=BLUE, bold=True)
add_bullets(slide, [
    "Laptop was the highest-revenue product.",
    "Laptop contributed approximately KES 164.74M."
], x=0.9, y=2.15, w=5.2, font_size=19, gap=1.0)
add_text(slide, "BRANCH PERFORMANCE", 6.8, 1.55, 5.4, 0.4,
         size=17, color=BLUE, bold=True)
add_bullets(slide, [
    "Nakuru recorded the highest branch revenue.",
    "Nakuru branch revenue was approximately KES 99.57M."
], x=6.8, y=2.15, w=5.3, font_size=19, gap=1.0)
add_chart(slide, "product_revenue_eda.png",
          0.8, 4.2, 5.7, 2.45)
add_chart(slide, "branch_revenue_eda.png",
          6.8, 4.2, 5.7, 2.45)


# SLIDE 6: REVENUE TREND
slide = new_slide(
    "5. Monthly Revenue Trend",
    "Revenue varied across the six months represented in the dataset"
)
add_chart(slide, "monthly_revenue_eda.png",
          1.0, 1.55, 11.2, 4.9)
add_text(slide,
         "The monthly trend helps management monitor changes and plan stock and resources.",
         1.0, 6.45, 11.2, 0.4, size=16, color=DARK)


# SLIDE 7: CUSTOMER SEGMENTS
slide = new_slide(
    "6. Customer Segmentation",
    "RFM analysis groups customers by recency, frequency and monetary value"
)
add_chart(slide, "rfm_segment_revenue.png",
          0.7, 1.55, 6.1, 4.8)
add_bullets(slide, [
    "Champions: 337 customers, 37.69% of revenue.",
    "At Risk: 293 customers, 24.76% of revenue.",
    "Potential Loyalists: 346 customers.",
    "At-risk customers represent an opportunity for retention campaigns."
], x=7.0, y=1.8, w=5.5, font_size=17, gap=0.95)


# SLIDE 8: HYPOTHESIS TEST
slide = new_slide(
    "7. Statistical Test: Online vs Social Media",
    "Comparing average customer spending across two channels"
)
add_bullets(slide, [
    "Mean spending — Online: KES 323,061.27.",
    "Mean spending — Social Media: KES 319,638.64.",
    "P-value: 0.834711; significance level: 0.05.",
    "The result is not statistically significant at the 5% level.",
    "There is insufficient evidence of a difference in average spending."
], y=1.65, font_size=20, gap=0.9)
add_text(slide,
         "This test does not prove the channels perform identically and does not establish causation.",
         0.95, 6.35, 11.5, 0.5, size=15, color=BLUE, bold=True)


# SLIDE 9: RECOMMENDATIONS AND LIMITATIONS
slide = new_slide(
    "8. Recommendations and Conclusion",
    "Turning analysis into practical management decisions"
)
add_bullets(slide, [
    "Prioritise retention campaigns for At Risk customers.",
    "Maintain engagement with Champions and develop Potential Loyalists.",
    "Monitor laptop inventory and investigate the strong Nakuru branch performance.",
    "Review monthly revenue patterns when planning stock and resources.",
    "Limitations: synthetic data, simulated purchasing behaviour and no causal conclusions."
], y=1.55, font_size=18, gap=0.9)
add_text(slide,
         "Thank you | Questions and Discussion",
         1.0, 6.35, 11.2, 0.45, size=22, color=BLUE, bold=True,
         align=PP_ALIGN.CENTER)


prs.save(OUTPUT)

print("Presentation created:", OUTPUT)
print("File exists:", OUTPUT.exists())
print("Number of slides:", len(prs.slides))
