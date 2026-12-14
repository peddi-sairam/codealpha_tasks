# CodeAlpha Data Analytics Internship — Project Portfolio

**Author:** Sairam Peddi

This repository groups all three CodeAlpha Data Analytics tasks into ordinary folders. Each folder contains its project README and the available source code, notebooks, outputs, charts, reports and supporting material.

## Repository structure

```text
codealpha_tasks/
├── Task1_EDA/
│   ├── README.md
│   ├── notebooks/
│   ├── data/raw/README.md       # dataset source/instructions; raw data not redistributed
│   └── reports/outputs/
├── Task2_DataVisualization/
│   ├── README.md
│   ├── CodeAlpha_DataVisualization.ipynb
│   └── requirements.txt
├── Task3_Sentiment_Analysis/
│   ├── README.md
│   ├── src/                     # cleaning, EDA, model evaluation, prediction
│   ├── outputs/figures/         # charts and confusion matrix (SVG)
│   ├── outputs/reports/         # metrics, summaries, model card
│   └── powerbi/                 # summary tables, DAX, guide and preview
└── README.md
```

## Task 1 — Exploratory Data Analysis
**Project:** Retail Revenue & Customer Intelligence  
**Folder:** `Task1_EDA/`  
**Original project:** https://github.com/peddi-sairam/CodeAlpha_Retail_Revenue_Customer_Intelligence

UCI Online Retail analysis covering data quality, revenue, products, countries, customer behavior, RFM segmentation, KPI summaries and hypothesis testing. The notebook, report, output CSVs, requirements and dataset retrieval instructions are included.

## Task 2 — Data Visualization
**Project:** Indian Retail Sales Visualization  
**Folder:** `Task2_DataVisualization/`  
**Original project:** https://github.com/peddi-sairam/CodeAlpha_DataVisualization

Includes the analysis notebook, project README and requirements. Charts are available in the notebook outputs. The original supplied CSV is not duplicated in this portfolio because it is a large file; consult the linked source project for its dataset context. Dataset provenance caveats are documented in the project README.

## Task 3 — Sentiment Analysis
**Project:** Flipkart Customer Review Sentiment Analysis  
**Folder:** `Task3_Sentiment_Analysis/`  
**Standalone project:** https://github.com/peddi-sairam/CodeAlpha_Sentiment_Analysis

Includes the reproducible cleaning, EDA, modelling/evaluation and prediction scripts; analysis reports; SVG figures; compact Power BI summaries; DAX measures; dashboard build guide and preview.

Key held-out results: **92.28% accuracy**, **92.83% weighted F1**, **88.86% macro F1** on **24,751** test records. Sentiment labels are rating-derived proxy labels (1–2 Negative, 3 Neutral, 4–5 Positive), not human-annotated emotion.

## Data and artifact notes
- Raw source datasets are not included until redistribution rights are confirmed. Each project documents the source/dataset retrieval instructions.
- Large generated row-level exports are excluded from the repository to avoid oversized Git files; they can be regenerated from the supplied scripts/workflows.
- Project 3 includes compact Power BI summary tables, DAX, build instructions and a preview. A finished `.pbix` file is not included.
- Run instructions and project-specific limitations are documented in each task's README.

## Submission readiness
The three task folders have been assembled in this repository. Before submitting, perform a final local run/verification of the scripts against the source datasets and check the internship form's exact file/link requirements.
