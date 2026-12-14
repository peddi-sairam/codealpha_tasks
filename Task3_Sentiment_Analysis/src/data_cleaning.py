import pandas as pd
import re, json
from pathlib import Path

INPUT = Path("data/raw/flipkart_product.csv")
OUT_DIR = Path("data/processed")
REPORT_DIR = Path("outputs/reports")
OUT_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

if not INPUT.exists():
    raise FileNotFoundError(
        f"Dataset not found: {INPUT}. Download the licensed source CSV and place it there."
    )

raw = pd.read_csv(INPUT, encoding="latin1")
raw_rows = len(raw)
raw_missing = raw.isna().sum().to_dict()
duplicates = int(raw.duplicated().sum())

df = raw.rename(columns={"ProductName":"product_name","Price":"price_raw","Rate":"rating_raw","Review":"review","Summary":"summary"}).copy()
for col in ["product_name","price_raw","rating_raw","review","summary"]:
    df[col] = df[col].astype("string").str.strip().replace({"":pd.NA,"nan":pd.NA,"None":pd.NA})
df = df.drop_duplicates()
after_dedup = len(df)

df["rating"] = pd.to_numeric(df["rating_raw"], errors="coerce")
invalid_ratings = int((df["rating"].isna() | ~df["rating"].between(1,5)).sum())
df = df[df["rating"].between(1,5)].copy()
df["rating"] = df["rating"].astype("int8")

def parse_price(value):
    if pd.isna(value): return pd.NA
    match = re.search(r"(\d+(?:\.\d+)?)", str(value).replace(",", ""))
    return float(match.group(1)) if match else pd.NA

def clean_text(value):
    if pd.isna(value): return ""
    s = str(value).replace("\x83", "₹")
    s = re.sub(r"\?ÿ\?", " ", s)
    s = re.sub(r"ÿ", " ", s)
    s = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", " ", s)
    return re.sub(r"\s+", " ", s).strip()

df["price_inr"] = df["price_raw"].map(parse_price).astype("Float64")
for col in ["product_name","review","summary"]:
    df[col] = df[col].map(clean_text)
df = df[df["review"].str.len() > 0].copy()
df["summary"] = df["summary"].fillna("")
df["sentiment"] = pd.cut(df["rating"], bins=[0,2,3,5], labels=["Negative","Neutral","Positive"], include_lowest=True).astype("string")

cleaned = df[["product_name","price_inr","rating","review","summary","sentiment"]].copy()
cleaned["price_inr"] = cleaned["price_inr"].round(2)
cleaned.to_csv(OUT_DIR / "flipkart_reviews_cleaned.csv", index=False, encoding="utf-8")

report = {
  "raw_rows": int(raw_rows),
  "raw_missing_values": {k:int(v) for k,v in raw_missing.items()},
  "exact_duplicate_rows_removed": duplicates,
  "rows_after_deduplication": int(after_dedup),
  "invalid_ratings_removed": invalid_ratings,
  "final_rows": int(len(cleaned)),
  "final_missing_values": {k:int(v) for k,v in cleaned.isna().sum().to_dict().items()},
  "sentiment_counts": {k:int(v) for k,v in cleaned["sentiment"].value_counts().to_dict().items()},
  "rating_counts": {str(k):int(v) for k,v in cleaned["rating"].value_counts().sort_index().to_dict().items()},
  "sentiment_rule": "1-2 Negative; 3 Neutral; 4-5 Positive",
  "limitation": "Sentiment labels are derived from star ratings, not manually annotated text."
}
(REPORT_DIR / "data_quality_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
