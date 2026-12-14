import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import json
from pathlib import Path

INPUT = Path("data/processed/flipkart_reviews_cleaned.csv")
FIG_DIR = Path("outputs/figures")
REPORT_DIR = Path("outputs/reports")
FIG_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

if not INPUT.exists():
    raise FileNotFoundError("Run python src/data_cleaning.py first.")

df = pd.read_csv(INPUT)
df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
df["price_inr"] = pd.to_numeric(df["price_inr"], errors="coerce")
df["review"] = df["review"].fillna("").astype(str)
df["product_name"] = df["product_name"].fillna("Unknown").astype(str)
df["summary"] = df["summary"].fillna("").astype(str)

rating_counts = df["rating"].value_counts().sort_index()
sentiment_counts = df["sentiment"].value_counts().reindex(["Positive","Neutral","Negative"]).fillna(0).astype(int)
price_bins = pd.cut(df["price_inr"], bins=[-np.inf,500,1000,5000,10000,np.inf],
 labels=["≤ ₹500","₹501–1,000","₹1,001–5,000","₹5,001–10,000","> ₹10,000"])
price_counts = price_bins.value_counts().sort_index()

def save_bar(series, title, xlabel, ylabel, filename):
    plt.figure(figsize=(8,5))
    series.plot(kind="bar")
    plt.title(title); plt.xlabel(xlabel); plt.ylabel(ylabel); plt.tight_layout()
    plt.savefig(FIG_DIR / filename, dpi=180); plt.close()

save_bar(rating_counts,"Customer Review Rating Distribution","Star Rating","Number of Reviews","rating_distribution.png")
save_bar(sentiment_counts,"Sentiment Distribution","Sentiment","Number of Reviews","sentiment_distribution.png")
save_bar(price_counts,"Reviews by Product Price Band","Price Band (INR)","Number of Reviews","price_band_distribution.png")

lengths = df["review"].str.len()
plt.figure(figsize=(8,5)); plt.hist(lengths.clip(upper=500), bins=40)
plt.title("Review Length Distribution (capped at 500 characters)")
plt.xlabel("Review Length (characters)"); plt.ylabel("Number of Reviews")
plt.tight_layout(); plt.savefig(FIG_DIR / "review_length_distribution.png", dpi=180); plt.close()

cross = pd.crosstab(df["rating"],df["sentiment"]).reindex(index=[1,2,3,4,5],columns=["Negative","Neutral","Positive"],fill_value=0)
plt.figure(figsize=(9,5)); cross.plot(kind="bar",stacked=True)
plt.title("Sentiment Labels by Star Rating"); plt.xlabel("Star Rating"); plt.ylabel("Number of Reviews")
plt.tight_layout(); plt.savefig(FIG_DIR / "sentiment_by_rating.png", dpi=180); plt.close()

rating_counts.rename_axis("rating").reset_index(name="review_count").to_csv(REPORT_DIR/"rating_distribution.csv",index=False)
sentiment_counts.rename_axis("sentiment").reset_index(name="review_count").to_csv(REPORT_DIR/"sentiment_distribution.csv",index=False)
price_counts.rename_axis("price_band").reset_index(name="review_count").to_csv(REPORT_DIR/"price_band_distribution.csv",index=False)
df["product_name"].value_counts().head(15).rename_axis("product_name").reset_index(name="review_count").to_csv(REPORT_DIR/"top_15_products_by_review_volume.csv",index=False)

summary = {
 "total_reviews": int(len(df)),
 "average_rating": round(float(df["rating"].mean()),3),
 "median_rating": float(df["rating"].median()),
 "sentiment_counts": {str(k):int(v) for k,v in sentiment_counts.items()},
 "price_missing_count": int(df["price_inr"].isna().sum()),
 "notes": ["No review date or explicit category field in source dataset.",
 "Sentiment is derived from star rating and is proxy ground truth."]
}
(REPORT_DIR/"eda_summary.json").write_text(json.dumps(summary,indent=2),encoding="utf-8")
