# RETAIL REVENUE & CUSTOMER INTELLIGENCE
## CodeAlpha Data Analytics Internship — Project 1

**Project Domain:** Data Analytics  
**Dataset:** UCI Online Retail Dataset  
**Tools Used:** Python, Pandas, NumPy, Matplotlib, Seaborn, Jupyter Notebook

---

## 1. Project Overview

This project focuses on analyzing retail transactional data to understand revenue performance, customer purchasing behavior, product sales, and business trends.

The objective is to transform raw retail data into meaningful business insights that can support data-driven decision-making.

## 2. Project Objectives

- Analyze overall retail revenue and sales performance.
- Identify top-performing products and countries.
- Understand customer purchasing frequency.
- Segment customers using RFM analysis.
- Analyze cancellations and their financial impact.
- Identify trends and patterns through exploratory data analysis.
- Generate actionable business recommendations.

## 3. Dataset Description

The Online Retail dataset contains transactions from a UK-based online retail business.

The dataset includes the following columns:

| Column | Description |
|---|---|
| InvoiceNo | Invoice number |
| StockCode | Product code |
| Description | Product description |
| Quantity | Quantity purchased |
| InvoiceDate | Transaction date |
| UnitPrice | Price per unit |
| CustomerID | Customer identification number |
| Country | Customer's country |

Original dataset size: **541,909 records**

After duplicate removal: **536,641 records**

## 4. Data Cleaning and Preparation

The following data preprocessing steps were performed:

- Removed duplicate records.
- Created a Revenue column using Quantity × UnitPrice.
- Excluded cancelled invoices from completed-sales analysis.
- Removed transactions with non-positive quantities and unit prices from completed-sales analysis.
- Prepared the cleaned dataset for exploratory analysis.

Final completed-sales dataset: **524,878 records**

## 5. Exploratory Data Analysis

The following analyses were conducted:

### Revenue Analysis
Analyzed total revenue, monthly revenue trends, and month-over-month performance.

### Product Analysis
Identified products with the highest revenue and sales quantities.

### Country Analysis
Compared revenue contribution and average order value across countries.

### Customer Analysis
Analyzed customer purchasing frequency and customer segments using RFM methodology.

### Cancellation Analysis
Examined cancelled invoices and their impact on revenue.

### Statistical Analysis
Explored descriptive statistics, correlations, and revenue distributions.

## 6. Key Performance Indicators

| Business Metric | Value |
|---|---:|
| Total Revenue | £10,642,110.80 |
| Total Orders | 19,960 |
| Average Order Value | £533.17 |
| Unique Customers | 4,338 |
| Top Revenue Country | United Kingdom |
| Top Revenue Product | DOTCOM POSTAGE |
| Highest Revenue Customer Segment | Champions |
| Cancellation Impact | −£893,979.73 |

## 7. Customer Segmentation

RFM analysis was used to segment customers based on Recency, Frequency, and Monetary value.

| Customer Segment | Customers | Total Revenue |
|---|---:|---:|
| Champions | 942 | £5,737,952.12 |
| Loyal | 1,000 | £1,500,694.33 |
| At Risk | 661 | £823,912.44 |
| Needs Attention | 1,425 | £682,410.56 |
| Recent | 310 | £142,239.44 |

Champions contributed the highest revenue among the identified customer segments.

## 8. Major Business Insights

- The United Kingdom is the largest revenue-contributing country.
- DOTCOM POSTAGE generated the highest product-level revenue.
- Champions represent the highest-revenue customer segment.
- Customer purchasing frequency varies significantly across customer groups.
- Cancellation analysis indicates a negative revenue impact of approximately £893,979.73.
- Revenue and quantity show a strong positive correlation in the analyzed dataset.

## 9. Business Recommendations

- Focus customer retention campaigns on Champions and Loyal customers.
- Develop targeted re-engagement campaigns for At Risk customers.
- Investigate cancellation reasons to reduce revenue loss.
- Optimize product offerings based on revenue and quantity performance.
- Explore opportunities to expand sales in high-performing international markets.
- Use customer segmentation to personalize marketing strategies.

## 10. Conclusion

This project demonstrates the application of Python-based data analytics to a real-world retail dataset.

Through data cleaning, exploratory data analysis, revenue analysis, customer segmentation, and cancellation analysis, meaningful insights were extracted to support business decision-making.

The project strengthened practical skills in Python, Pandas, NumPy, data visualization, and business analytics.

---

**Project Status:** Completed Analysis Phase  
**Prepared for:** CodeAlpha Data Analytics Internship
