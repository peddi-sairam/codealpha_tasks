import json
import joblib
import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, classification_report, confusion_matrix

DATA = Path("data/processed/flipkart_reviews_cleaned.csv")
MODEL_DIR = Path("models")
REPORT_DIR = Path("outputs/reports")
MODEL_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)
if not DATA.exists():
    raise FileNotFoundError("Run python src/data_cleaning.py first.")

df = pd.read_csv(DATA)
df = df[df["review"].fillna("").str.strip().ne("")]
X, y = df["review"].astype(str), df["sentiment"].astype(str)
X_train, X_temp, y_train, y_temp = train_test_split(X,y,test_size=.30,random_state=42,stratify=y)
X_val, X_test, y_val, y_test = train_test_split(X_temp,y_temp,test_size=.50,random_state=42,stratify=y_temp)

model = Pipeline([
    ("tfidf", TfidfVectorizer(lowercase=True, strip_accents="unicode", ngram_range=(1,2), min_df=2, max_features=150000)),
    ("classifier", LogisticRegression(max_iter=1000, class_weight="balanced", solver="lbfgs"))
])
model.fit(X_train, y_train)
pred = model.predict(X_test)

report = classification_report(y_test, pred, output_dict=True, zero_division=0)
metrics = {
    "test_rows": int(len(y_test)),
    "accuracy": float(accuracy_score(y_test, pred)),
    "macro_f1": float(precision_recall_fscore_support(y_test,pred,average="macro",zero_division=0)[2]),
    "weighted_f1": float(precision_recall_fscore_support(y_test,pred,average="weighted",zero_division=0)[2]),
    "label_note": "Labels are rating-derived proxy classes, not human-annotated sentiment."
}
(REPORT_DIR/"evaluation_summary.json").write_text(json.dumps(metrics,indent=2),encoding="utf-8")
(REPORT_DIR/"classification_report.txt").write_text(classification_report(y_test,pred,zero_division=0),encoding="utf-8")
labels = ["Negative","Neutral","Positive"]
pd.DataFrame(confusion_matrix(y_test,pred,labels=labels),index=labels,columns=labels).to_csv(REPORT_DIR/"confusion_matrix.csv")
joblib.dump(model, MODEL_DIR/"final_sentiment_pipeline.joblib")
print(json.dumps(metrics,indent=2))
