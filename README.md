# CodeAlpha Data Analytics Internship — Task Portfolio

**Author:** Sairam Peddi  
**Repository:** `codealpha_tasks`

This is the unified portfolio repository intended to organize all three completed CodeAlpha Data Analytics internship tasks under one repository.

## Folder structure

```text
codealpha_tasks/
├── Task1_EDA/                 # Git submodule: full Task 1 repository
├── Task2_DataVisualization/    # Git submodule: full Task 2 repository
├── Task3_Sentiment_Analysis/   # Task 3 project folder
├── README.md
└── PORTFOLIO_STATUS.md
```

**Important:** Task 1 and Task 2 are currently linked as Git submodules to their existing repositories. To clone the project contents into the folders locally, use:

```bash
git clone --recurse-submodules https://github.com/peddi-sairam/codealpha_tasks.git
```

If already cloned:
```bash
git submodule update --init --recursive
```

## Task 1 — Exploratory Data Analysis (EDA)
**Project:** Retail Revenue & Customer Intelligence  
**Folder:** `Task1_EDA/`  
**Original repository:** https://github.com/peddi-sairam/CodeAlpha_Retail_Revenue_Customer_Intelligence

Analyzes the UCI Online Retail transactional dataset (541,909 original records) for revenue, product, country, customer behavior, RFM segmentation, data quality, and a monthly invoice-revenue hypothesis test.

- Dataset source: [UCI Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail)
- The linked repository contains its reproducible notebook, requirements, reports, KPI summaries, and instructions for obtaining the dataset.

## Task 2 — Data Visualization
**Project:** Indian Retail Sales Dashboard  
**Folder:** `Task2_DataVisualization/`  
**Original repository:** https://github.com/peddi-sairam/CodeAlpha_DataVisualization

Explores 100,000 rows with charts for sales trends, category and regional performance, profit, product rankings, and discount–profit association.

**Dataset limitation:** The project README notes that dataset provenance is not established and that patterns may indicate generated or constructed data. Interpret results as specific to the supplied dataset, not independently verified real-world retail facts.

## Task 3 — Sentiment Analysis
**Project:** Flipkart Customer Review Sentiment Analysis  
**Folder:** `Task3_Sentiment_Analysis/`

The project package was prepared with cleaning, EDA, TF-IDF model comparison, held-out evaluation, prediction pipeline, reports, charts, and Power BI-ready data. The full package still needs all files transferred into this folder in GitHub; the folder presently contains its project overview and supporting starter files.

### Key results
- Raw records: **189,874**
- Cleaned records: **165,005**
- Rating-derived sentiment proxy labels: 1–2 Negative, 3 Neutral, 4–5 Positive (not human-annotated)
- Selected model: **TF-IDF + Logistic Regression**
- Held-out test records: **24,751**
- Test accuracy: **92.28%**
- Weighted F1: **92.83%**
- Macro F1: **88.86%**

### Power BI status
Power BI-ready data, DAX measures, build instructions and preview were prepared. A finished Power BI Desktop `.pbix` file is not included.

## Submission readiness
- [x] Unified repository `codealpha_tasks` created and public
- [x] Task 1 folder linked to existing project repository
- [x] Task 2 folder linked to existing project repository
- [ ] Task 3 complete package transferred into GitHub
- [ ] Final cross-task source/code/data/README verification
- [ ] Internship submission form (complete only after verification)

Deadline noted from the internship submission context: **10 January 2027**.
