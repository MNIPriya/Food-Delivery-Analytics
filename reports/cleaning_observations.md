# Day 3 — Data Cleaning and Validation

## 1. Column Standardization

Standardized column names across all three datasets by:
- Converting column names to lowercase.
- Removing unnecessary spaces.
- Replacing spaces with underscores.

## 2. Duplicate Record Check

No duplicate records were found.

| Dataset | Duplicate Records |
|---|---:|
| Orders | 0 |
| Customers | 0 |
| Restaurants | 0 |

## 3. Missing Value Analysis

| Dataset | Total Missing Values |
|---|---:|
| Orders | 9,102 |
| Customers | 0 |
| Restaurants | 0 |

The Orders dataset contains missing values in:
- `driver_id`: 3,034
- `delivery_time_min`: 3,034
- `delivery_rating`: 3,034

## 4. Missing Value Investigation

After grouping missing values by order status, I discovered that all 3,034 missing entries in these three columns belong to cancelled orders.

| Order Status | Missing Driver ID | Missing Delivery Time | Missing Delivery Rating |
|---|---:|---:|---:|
| Cancelled | 3,034 | 3,034 | 3,034 |
| Delivered | 0 | 0 | 0 |

This suggests that delivery information is unavailable for cancelled orders.

I decided not to replace these missing values with zero because zero would incorrectly represent an actual delivery measurement.

## 5. Invalid Value Checks

The initial validation found zero invalid values in the checked columns.

Columns checked:
- `order_value`
- `delivery_fee`
- `discount`
- `distance_km`
- `delivery_time_min`
- `delivery_rating`
- `lat`
- `lon`
- `price_for_two`
- `prep_time_min`

## 6. Cleaned Dataset Files

The following files were generated:

- `data/processed/orders_cleaned.csv`
- `data/processed/customers_cleaned.csv`
- `data/processed/restaurants_cleaned.csv`

## 7. Final Dataset Summary

| Dataset | Rows | Columns | Missing Values | Duplicates |
|---|---:|---:|---:|---:|
| Orders | 50,000 | 18 | 9,102 | 0 |
| Customers | 5,000 | 4 | 0 | 0 |
| Restaurants | 800 | 8 | 0 | 0 |

## 8. Day 3 Conclusion

I performed initial data cleaning using Python and Pandas. I standardized column names, checked duplicate records, investigated missing values, converted appropriate data types and checked for invalid values.

An important finding was that all missing driver IDs, delivery durations and delivery ratings were associated with cancelled orders.

The raw datasets were preserved, and cleaned copies were generated in the processed data folder.