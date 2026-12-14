# Flipkart Customer Review Sentiment Analysis
### CodeAlpha Data Analytics Internship — Sentiment Analysis

An end-to-end analysis of Indian Flipkart product reviews. This repository includes reproducible Python scripts, a trained TF-IDF + Logistic Regression pipeline, exploratory analysis, evaluation outputs, visualizations, and reports.

> **Label caveat:** Sentiment labels are derived from star ratings (1–2 Negative, 3 Neutral, 4–5 Positive). They are proxy labels, not human-annotated sentiment. Model performance measures agreement with these rating-derived labels, not independently verified human emotion.

## Results

- Raw records: **189,874**
- Rows after deduplication: **165,013**
- Final cleaned records: **165,005**
- Sentiment labels: Positive **126,263**; Negative **24,796**; Neutral **13,946**
- Model: TF-IDF + Logistic Regression
- Held-out test records: **24,751**
- Accuracy: **92.28%**
- Weighted F1: **92.83%**
- Macro F1: **88.86%**

## Repository structure

```text
CodeAlpha_Sentiment_Analysis/
├── src/                         # cleaning, EDA, evaluation and prediction
├── models/                      # generated locally by model evaluation
├── outputs/
│   ├── figures/                 # EDA charts and confusion matrix
│   └── reports/                 # metrics, model card, EDA and prediction outputs
├── data/processed/              # local generated cleaned dataset (not committed)
├── requirements.txt
└── PROJECT_STATUS.md
```

## Run locally

Python 3.10+ recommended.

1. Download the original Flipkart review CSV from the dataset source used for this project and place it at `data/raw/flipkart_product.csv`.
2. Create and activate a virtual environment.
3. Install dependencies: `pip install -r requirements.txt`.
4. Run scripts in order:
   ```bash
   python src/data_cleaning.py
   python src/eda_analysis.py
   python src/evaluate_model.py
   ```

The full cleaned dataset and generated model pipeline are intentionally excluded from Git; both are reproducible from the raw source CSV using the scripts. Compact report tables are committed under `outputs/reports/`.

## Prediction

Running `python src/evaluate_model.py` trains the pipeline and writes `models/final_sentiment_pipeline.joblib` locally. Then you can run the prediction script:

```bash
python src/predict.py
```

## Visual reporting

The project uses Python visualizations (Matplotlib/Seaborn) for sentiment distribution, exploratory patterns, and model evaluation, including a confusion matrix. The charts and compact reports are stored under `outputs/figures/` and `outputs/reports/`. No Power BI, Tableau, or other external dashboard tool is required for this project.

## Responsible use and limitations

- Check the original dataset license/terms before redistributing any source data.
- Rating-derived labels introduce proxy-label bias.
- No review date or explicit product category field is available in the source schema.
- This is an educational portfolio project, not a production customer-decision system.

## Author

**Sairam Peddi**  
CodeAlpha Data Analytics Internship — Sentiment Analysis
