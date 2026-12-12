# Data Documentation

## Project

**Duka Electronics: Retail Sales and Customer Analytics**

## 1. Data Source

The datasets used in this project are synthetic datasets generated specifically for educational and analytical purposes using the Python script `generate_data.py`.

No real customer or business transaction records were collected or used.

## 2. Dataset Description

The project contains three related datasets:

| Dataset          | Description                                                                                                                                 |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| customers.csv    | Customer identifiers, counties, registration dates and acquisition channels.                                                                |
| products.csv     | Product identifiers, names, categories and unit prices.                                                                                     |
| transactions.csv | Transaction identifiers, customer and product references, order dates, quantities, discounts, branches, sales channels and payment methods. |

The generated raw datasets contain:

- 1,500 customers
- 12 products
- 8,010 transaction records, including deliberately introduced duplicate records.

After cleaning, 7,992 valid transactions remained.

## 3. Data Generation

- Generator: `generate_data.py`
- Random seed: 77
- Generation date: 12 December 2026
- Format: CSV
- Storage: `data/raw/`
- Processed datasets: `data/processed/`

The fixed random seed supports reproducibility.

## 4. Data Quality

The raw data intentionally includes selected quality issues, including:

- Duplicate transaction records.
- Missing sales channel values.
- Missing payment method values.
- Invalid quantities.
- Invalid unit prices.

These issues are addressed using the reusable cleaning functions in `src/cleaning.py`.

Missing categorical values are labelled as `Unknown`, while invalid transactions and duplicate records are handled during cleaning.

## 5. Licence and Usage

There is no external dataset licence because the data was generated internally for this educational project.

The datasets are intended for academic analysis, demonstration and learning. They should not be interpreted as actual business records or used to make claims about real customer behaviour.

## 6. Ethics and Privacy

- All customer identifiers are synthetic.
- No personally identifiable information is included.
- No real customer financial or payment details are stored.
- Findings are based on generated data.
- Results are presented for educational and analytical purposes only.

## 7. Limitations

Because the data is synthetic, it may not fully represent real retail purchasing patterns, customer preferences, seasonal behaviour or business performance. Recommendations should therefore be treated as analytical demonstrations rather than operational decisions.
