# Power BI Dashboard — Customer Review Sentiment Analysis

## Data import
The original row-level Power BI export is generated locally by the supporting workflow and is not checked into Git due to its size. Summary tables are provided in `powerbi/data/`.

For a full row-level report, import the locally generated `flipkart_reviews_powerbi.csv` and rename the table to `flipkart_reviews_powerbi`. Set `price_inr` to Decimal Number, `rating` and flags to Whole Number, and review/text fields to Text. Sort `sentiment` by `SentimentSort`.

## Recommended one-page dashboard (16:9)
### KPI cards
- Total Reviews
- Average Rating
- Positive Sentiment %
- Negative Sentiment %
- Distinct Products

### Visuals
1. Donut: sentiment split.
2. Column chart: review count by star rating.
3. Bar chart: top products by review count.
4. Bar chart: negative share by product.
5. Column chart: reviews by price band.
6. Product summary table: product name, review count, average rating, positive/negative share and median price.

### Slicers
Sentiment, rating, price band and product name.

## Suggested theme
Premium green-and-white, white canvas, dark green titles, restrained green accents, readable labels and ₹ currency.

## Analytical caveat
Sentiment labels are derived from ratings (1–2 Negative, 3 Neutral, 4–5 Positive); they are a rating-associated proxy, not human-annotated sentiment. No review date or explicit category is available in the dataset.
