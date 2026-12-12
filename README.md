# Duka Electronics: Retail Sales and Customer Analytics

## 1. Project Overview

This project analyses retail sales and customer purchasing patterns for a simulated electronics retailer, Duka Electronics. It uses Python, SQL and data visualisation to demonstrate how data analytics can support business decision-making.

The project uses synthetic data generated specifically for educational purposes. The results do not represent actual Duka Electronics business transactions.

## 2. Business Problem

Retail businesses need reliable information about sales performance, product demand, branch contribution and customer purchasing behaviour.

Duka Electronics management requires insights that can help identify revenue opportunities, understand customer purchasing patterns and improve the allocation of sales and marketing resources.

## 3. Main Business Question

How can Duka Electronics use retail sales and customer analytics to improve revenue performance and customer retention?

## 4. Project Objectives

- Analyse overall sales performance and revenue trends.
- Identify high-performing products and branches.
- Examine customer purchasing behaviour.
- Segment customers using RFM analysis.
- Use statistical analysis to investigate customer spending patterns.
- Develop evidence-based recommendations for management.

## 5. Analytical Questions

1. What is the overall revenue and sales performance?
2. Which products generate the highest revenue?
3. Which branches contribute most to total sales?
4. How do customer purchasing patterns differ?
5. Which customer segments can be identified using RFM analysis?
6. How does revenue change over time?

## 6. Dataset Description

The project uses three related synthetic datasets:

| Dataset      |   Records | Description                                  |
| ------------ | --------: | -------------------------------------------- |
| Customers    |     1,500 | Customer information and acquisition details |
| Products     |        12 | Product names, categories and prices         |
| Transactions | 8,010 raw | Retail transaction records before cleaning   |

After data cleaning, 7,992 valid transaction records remained.

The data was generated using Python with a fixed random seed of 77.

See `data/README.md` for further information about data generation, quality and ethical considerations.

## 7. Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- SciPy
- SQLite
- SQL
- Jupyter Notebook
- Git and GitHub

## 8. Project Methodology

### Data Generation

Synthetic customer, product and transaction datasets were generated using `data/generate_data.py`.

### Data Cleaning

The datasets were inspected and cleaned using reusable functions in `src/cleaning.py`.

### Exploratory Data Analysis

Exploratory analysis examined revenue, monthly trends, product performance, branch performance and customer purchasing patterns.

### Customer and Statistical Analysis

RFM analysis was used to group customers according to recency, frequency and monetary value. Statistical testing was also performed to investigate differences in customer spending.

### SQL Analysis

SQLite queries were used to calculate business KPIs, analyse product and branch performance, join related tables, filter grouped results and compare monthly revenue using window functions.

## 9. Key Findings

The following findings were obtained from the cleaned synthetic transaction dataset:

| Metric                          |          Result |
| ------------------------------- | --------------: |
| Total revenue                   | KES 482,614,965 |
| Total orders                    |           7,992 |
| Units sold                      |          23,754 |
| Average order value             |   KES 60,387.26 |
| Highest-revenue product         |          Laptop |
| Highest-revenue branch          |          Nakuru |
| Highest-revenue customer county |         Nairobi |

### Product Performance

Laptops generated the highest product revenue, followed by smartphones and tablets.

### Branch Performance

Nakuru recorded the highest branch revenue in the analysed dataset.

### Customer Distribution

Nairobi recorded the highest customer-related revenue among the counties shown in the SQL analysis.

## 10. Recommendations

Based on the synthetic analysis:

1. **Product planning:** Give attention to high-revenue products such as laptops while monitoring demand across other product categories.
2. **Branch performance:** Investigate practices contributing to Nakuru's leading branch revenue and identify lessons that could be applied elsewhere.
3. **Customer retention:** Use RFM segments to guide customer engagement and retention strategies.
4. **Marketing:** Use customer purchasing patterns and acquisition information to inform targeted marketing campaigns.
5. **Performance monitoring:** Track monthly revenue and business KPIs to identify changes in sales performance.

These recommendations are analytical suggestions based on generated data and should be validated against real business information before implementation.

## 11. Repository Structure

```text
plp-capstone-track-a-veronica-kilonzi/
│
├── data/
│   ├── README.md
│   ├── generate_data.py
│   ├── raw/
│   └── processed/
│
├── figures/
│
├── notebooks/
│   ├── 01_cleaning.ipynb
│   ├── 02_eda.ipynb
│   └── 03_analysis.ipynb
│
├── reports/
│
├── sql/
│   └── queries.sql
│
├── src/
│   ├── cleaning.py
│   ├── build_cleaning_notebook.py
│   ├── build_eda_notebook.py
│   ├── build_analysis_notebook.py
│   └── run_sql_checks.py
│
├── requirements.txt
└── README.md
```

## 12. How to Reproduce the Analysis

Clone the repository:

```bash
git clone https://github.com/Veekilonzi/plp-capstone-track-a-veronica-kilonzi.git
```

Move into the project directory:

```bash
cd plp-capstone-track-a-veronica-kilonzi
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Generate the synthetic datasets:

```bash
python data/generate_data.py
```

Execute the notebooks in this order:

1. `notebooks/01_cleaning.ipynb`
2. `notebooks/02_eda.ipynb`
3. `notebooks/03_analysis.ipynb`

Run the SQL checks:

```bash
python src/run_sql_checks.py
```

## 13. Interactive Dashboard

The interactive Duka Electronics dashboard was developed using Google Looker Studio.

[View the Duka Electronics Dashboard](https://datastudio.google.com/reporting/ed1c41ec-fa73-45dc-a4eb-21ea32457703)

The dashboard includes:

- Revenue, orders, active customers, units sold and average order value KPIs.
- Monthly revenue trends.
- Product, branch and county performance.
- RFM customer segmentation.
- Interactive date, branch and sales channel filters.

**Data disclosure:** This project uses synthetic educational data and does not represent actual Duka Electronics transactions.

## 14. Limitations

- The datasets are synthetic and may not represent actual retail behaviour.
- Results depend on the assumptions used during data generation.
- Statistical findings should not be interpreted as proof of real-world business relationships.
- Recommendations require validation using actual business data.

## 15. Conclusion

This project demonstrates how Python, SQL, statistical analysis and data visualisation can be combined to investigate retail sales and customer behaviour.

The analysis provides a structured approach to understanding business performance and identifying opportunities for improved decision-making.

---

**Project:** Duka Electronics: Retail Sales and Customer Analytics  
**Track:** Track A – Retail and E-commerce  
**Author:** Veronica Kilonzi  
**Repository:** [GitHub – PLP Capstone Track A](https://github.com/Veekilonzi/plp-capstone-track-a-veronica-kilonzi)
