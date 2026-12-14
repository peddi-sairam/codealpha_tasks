# Model Card — Flipkart Review Sentiment Classifier

## Intended use
Classify customer review text into rating-derived Positive, Neutral, or Negative classes for portfolio demonstration and exploratory feedback analysis.

## Data
- 165,005 cleaned review records.
- Indian e-commerce Flipkart review dataset.
- Labels derived from star ratings: 1–2 Negative, 3 Neutral, 4–5 Positive.

## Evaluation
- Stratified 70/15/15 train/validation/test split (random_state=42).
- Held-out test accuracy: 0.9228
- Held-out test macro F1: 0.8886
- Held-out test weighted F1: 0.9283

## Limitations
- Labels are proxies derived from star ratings, not human annotation.
- Review language may include multilingual, transliterated, and noisy text.
- Product/category and temporal coverage are limited by source schema.
- Predictions should not be treated as definitive customer emotion or as the sole basis for business decisions.
