# Flipkart Customer Review Sentiment Analysis
### CodeAlpha Data Analytics Internship — Project 3

An end-to-end analysis of Indian Flipkart product reviews. This repository includes reproducible Python scripts, a trained TF-IDF + Logistic Regression pipeline, EDA and evaluation outputs, charts, and Power BI supporting materials.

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
├── models/                      # fitted model pipeline
├── outputs/
│   ├── figures/                 # EDA charts and confusion matrix
│   └── reports/                 # metrics, model card, EDA and prediction outputs
├── powerbi/
│   ├── data/                    # compact dashboard summary tables
│   ├── reports/                 # DAX measures and build guide
│   └── preview/                 # dashboard preview image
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

The full cleaned and Power BI row-level exports are intentionally excluded from Git because they are large generated files. They are reproducible from the raw source CSV using the scripts. Compact report tables are committed under `outputs/reports/` and `powerbi/data/`.

## Prediction
The fitted pipeline is `models/final_sentiment_pipeline.joblib`. Example:
```bash
python src/predict.py
```

## Power BI supporting files
The repository includes compact summary tables, DAX measures, a dashboard build guide, and a preview. The large row-level Power BI CSV is generated locally by the Power BI preparation workflow and is not committed here. A finished `.pbix` file is **not** included; dashboard assembly is a Power BI Desktop step.

## Responsible use and limitations
- Check the original dataset license/terms before redistributing any source data.
- Rating-derived labels introduce proxy-label bias.
- No review date or explicit product category field is available in the source schema.
- This is an educational portfolio project, not a production customer-decision system.

## Author
**Sairam Peddi**  
CodeAlpha Data Analytics Internship — Project 3
