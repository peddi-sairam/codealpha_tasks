# Project 3 — Publication Status

## Analysis deliverables
- Data cleaning and deduplication completed.
- Exploratory data analysis and sentiment distribution analysis completed.
- TF-IDF + Logistic Regression model trained and evaluated on a held-out test split.
- Reproducible Python scripts for cleaning, analysis, evaluation, and prediction are included.
- Charts, confusion matrix, compact metrics, and analysis reports are included under `outputs/`.

## Evaluation
- Cleaned reviews: 165,005
- Held-out test rows: 24,751
- Accuracy: 92.28%
- Weighted F1: 92.83%
- Macro F1: 88.86%

## Files intentionally not committed
- The original raw Flipkart CSV is excluded until redistribution rights are confirmed.
- Large generated row-level cleaned data is excluded to keep Git history manageable. Recreate it locally with the project scripts.

## Important
Sentiment classes are rating-derived proxy labels: 1–2 Negative, 3 Neutral, 4–5 Positive. They are not human-annotated sentiment.
