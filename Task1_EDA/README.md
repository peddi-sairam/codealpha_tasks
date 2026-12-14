# Retail Revenue & Customer Intelligence

**CodeAlpha Data Analytics Internship — Task 2: Exploratory Data Analysis (EDA)**

This project analyzes the UCI Online Retail transactional dataset to understand revenue performance, product sales, customer purchasing behaviour, and cancellation impact. The analysis is implemented in a reproducible Jupyter Notebook.

## Project objectives

- Ask business questions before analysis.
- Inspect dataset dimensions, fields, data types, and quality.
- Identify missing values, duplicates, invalid quantities/prices, and cancelled invoices.
- Explore revenue trends, product performance, country contribution, and customer behaviour.
- Apply RFM (Recency, Frequency, Monetary) customer segmentation.
- Use descriptive statistics and visualizations to investigate distributions, relationships, and outliers.
- Perform a formal non-parametric hypothesis test comparing invoice-level revenue distributions across months.
- Export summarized business findings for reporting.

## Technology stack

Python, Pandas, NumPy, Matplotlib, Seaborn, Jupyter Notebook, and openpyxl.

## Repository structure

```text
CodeAlpha_Retail_Revenue_Customer_Intelligence/
├── data/
│   └── raw/
│       └── README.md                 # Dataset download and placement instructions
├── notebooks/
│   └── 01_Retail_Revenue_Customer_Intelligence.ipynb
├── reports/
│   ├── outputs/
│   │   ├── business_insights.csv
│   │   ├── country_revenue.csv
│   │   ├── customer_segment_summary.csv
│   │   ├── final_kpi_summary.csv
│   │   ├── monthly_revenue.csv
│   │   ├── purchase_frequency_summary.csv
│   │   └── top_products_by_revenue.csv
│   └── Retail_Revenue_Customer_Intelligence_Report.md
├── .gitignore
├── README.md
└── requirements.txt
```

## Dataset

**UCI Machine Learning Repository — Online Retail**  
Official dataset page: https://archive.ics.uci.edu/dataset/352/online+retail  
Dataset DOI: https://doi.org/10.24432/C5BW33

The original workbook contains 541,909 transaction records. The data covers a UK-based online retailer from 1 December 2010 to 9 December 2011. The dataset is licensed under Creative Commons Attribution 4.0 (CC BY 4.0).

The raw workbook is not stored in this Git repository. Download `Online Retail.xlsx` from the official UCI page and place it at:

```text
data/raw/Online Retail.xlsx
```

See `data/raw/README.md` for the same instructions. The raw workbook and generated cleaned dataset are excluded from Git by `.gitignore`; this keeps the repository lighter while making the data source and required path explicit.

## Setup and run

1. Clone or download this repository.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Download the UCI workbook and place it at `data/raw/Online Retail.xlsx`.
4. Start Jupyter:

   ```bash
   jupyter notebook
   ```

5. Open `notebooks/01_Retail_Revenue_Customer_Intelligence.ipynb` and run all cells from top to bottom.

The notebook reads the raw workbook using a path relative to the notebook location. It creates the processed dataset under `data/processed/` and exports analysis summaries under `reports/outputs/`.

## Key results from the analyzed dataset

| Metric | Result |
|---|---:|
| Original records | 541,909 |
| Records after duplicate removal | 536,641 |
| Completed-sales records | 524,878 |
| Total completed-sales revenue | £10,642,110.80 |
| Completed-sales invoices | 19,960 |
| Average order value | £533.17 |
| Customers represented in completed sales | 4,338 |
| Highest revenue country | United Kingdom |
| Highest-revenue product description | DOTCOM POSTAGE |
| Highest-revenue RFM segment | Champions |
| Cancellation revenue impact | −£893,979.73 |

**Interpretation note:** DOTCOM POSTAGE is the highest-revenue product description in the transaction data; it represents a postage-related line item rather than a conventional physical merchandise product.

## Analysis coverage

- Dataset profiling and data-quality checks
- Duplicate and missing-value analysis
- Cancellation and invalid transaction analysis
- Revenue creation and completed-sales filtering
- Monthly revenue and month-over-month trends
- Product and country revenue analysis
- Customer purchase frequency and RFM segmentation
- Correlation, descriptive statistics, revenue distributions, and outlier analysis
- Kruskal–Wallis hypothesis test comparing monthly invoice-revenue distributions (H ≈ 112.55; p ≈ 1.87e-18; reject H₀ at α = 0.05). This observational result indicates monthly distributions are not all identical; it does not establish causation.
- Exported KPI summaries and business insights

## Business recommendations

- Prioritize retention initiatives for Champions and Loyal customers.
- Design targeted re-engagement campaigns for At Risk customers.
- Investigate cancellation drivers and monitor cancellation value over time.
- Use product and country performance to inform assortment and market planning.
- Tailor customer communication using RFM segments.

## Author

**Sairam Peddi**  
Data Analytics | Python | SQL | Power BI

**Internship:** CodeAlpha — Data Analytics
