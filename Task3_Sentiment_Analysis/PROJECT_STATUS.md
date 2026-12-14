# Project 3 — Publication Status

## Analysis deliverables
- Dataset cleaning, EDA, TF-IDF modelling and held-out evaluation are completed.
- The best fitted pipeline is supplied at `models/final_sentiment_pipeline.joblib`.
- Charts and compact metrics/report tables are included.
- Power BI supporting material includes compact summary CSVs, DAX measures, build guide and preview.

## Evaluation
- Cleaned reviews: 165,005
- Held-out test rows: 24,751
- Accuracy: 92.28%
- Weighted F1: 92.83%
- Macro F1: 88.86%

## Files intentionally not committed
- The original raw Flipkart CSV is excluded until redistribution rights are confirmed.
- Large generated row-level cleaned/Power BI CSV exports are excluded to keep Git history manageable. Recreate them locally with the project scripts/workflow.
- No Power BI Desktop `.pbix` file was generated; this repository contains the supporting data summaries, DAX, build guide and preview.

## Important
Sentiment classes are rating-derived proxy labels: 1–2 Negative, 3 Neutral, 4–5 Positive. They are not human-annotated sentiment.
