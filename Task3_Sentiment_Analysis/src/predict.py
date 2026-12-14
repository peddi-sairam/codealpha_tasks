import joblib
from pathlib import Path

MODEL_PATH = Path("models/final_sentiment_pipeline.joblib")


def predict_sentiment(review_text: str) -> str:
    """Predict the rating-derived sentiment class for one review."""
    if not isinstance(review_text, str) or not review_text.strip():
        raise ValueError("Review text must be a non-empty string.")
    model = joblib.load(MODEL_PATH)
    return str(model.predict([review_text.strip()])[0])


if __name__ == "__main__":
    samples = [
        "Excellent product, very good quality and fast delivery.",
        "Worst product, damaged item and poor service.",
        "Product is okay, not great and not bad.",
    ]
    for sample in samples:
        print(f"{sample} -> {predict_sentiment(sample)}")
