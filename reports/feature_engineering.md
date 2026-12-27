# Feature Engineering Observations

## Dataset Overview
- Original dataset: 50,000 rows × 18 columns
- Featured dataset: 50,000 rows × 26 columns
- New features created: 8

## Key Findings

1. Evening is the busiest ordering period, with 21,348 orders.
2. Weekday orders (32,635) are higher than weekend orders (17,365).
3. Short-distance deliveries account for 22,500 orders.
4. Moderate delivery time is the most common category, with 20,766 orders.
5. Sunday has the highest order volume, with 8,721 orders.
6. There are 3,034 Unknown delivery categories, corresponding to cancelled orders with missing delivery times.

## Conclusion
Feature engineering was completed successfully using Pandas and NumPy. Eight analytical features were added without changing the number of records. The resulting dataset was saved as `data/processed/orders_featured.csv`.

These new features will support further analysis of ordering patterns, delivery performance, customer behaviour, and restaurant performance.