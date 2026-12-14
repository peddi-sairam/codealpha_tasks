# CodeAlpha Data Visualization – Indian Retail Sales Dashboard

## Project Overview
This project explores 100,000 retail sales records with Python to examine sales trends, product performance, regional patterns, and the relationship between discounts and profit.

## Objective
- Analyze retail sales data.
- Create clear visualizations.
- Identify top categories, regions, states, and products.
- Explore discount–profit relationships and support data-informed decisions.

## Tools
Python · Pandas · NumPy · Matplotlib · Seaborn · Jupyter Notebook

## Visualizations
1. Monthly Sales Analysis
2. Sales by Product Category
3. Sales Performance by Region
4. Profit by Product Category
5. Top 10 States by Sales
6. Top 10 Products by Sales
7. Discount vs Profit Analysis
8. Combined Retail Sales Dashboard

## Key Findings
- Sessional Fruits & Vegetables had the highest sales among categories.
- Household Items had the highest profit among categories.
- East was the highest-sales region.
- Rajasthan was the top state by sales.
- Beds - 120 was the top product by sales.
- Discount and profit showed a negative association in this dataset. This is correlation, not evidence of causation.

## Summary Metrics
- **Total Sales:** 2,508,441,014.18
- **Total Profit:** 375,530,511.43
- **Records Analyzed:** 100,000

## Data Quality & Limitations
This dataset contains 100,000 records with India as the country for all rows. Several identifiers (Customer ID, Order ID, and Product ID) are unique across all rows, and every record has positive profit. In addition, 49,890 records have a Sales Date earlier than the Order Date. These traits may indicate generated or constructed data and should be considered when interpreting the results. The dataset's provenance is not established in this repository; do not describe it as a verified real-world source.

## Project Structure
```text
CodeAlpha_DataVisualization/
├── CodeAlpha_DataVisualization.ipynb
├── README.md
└── store_sales_data (2).csv
```

## Conclusion
The notebook demonstrates Python visualization techniques for examining retail sales, product performance, and regional differences. Insights are specific to the provided dataset and its limitations.

## Internship
Completed as part of the **CodeAlpha Data Analytics Internship – Project 2: Data Visualization**.
