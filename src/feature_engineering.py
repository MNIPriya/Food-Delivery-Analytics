
import pandas as pd
import numpy as np
from pathlib import Path

# ==========================================
# 1. PROJECT PATHS
# ==========================================

INPUT_PATH = Path("data/processed")
OUTPUT_PATH = Path("data/processed")

# ==========================================
# 2. LOAD CLEANED ORDERS
# ==========================================

orders = pd.read_csv(
    INPUT_PATH / "orders_cleaned.csv"
)

print("Original dataset shape:", orders.shape)

# ==========================================
# 3. CONVERT DATA TYPES
# ==========================================

orders["order_date"] = pd.to_datetime(
    orders["order_date"],
    errors="coerce"
)

orders["order_hour"] = pd.to_numeric(
    orders["order_hour"],
    errors="coerce"
)

orders["distance_km"] = pd.to_numeric(
    orders["distance_km"],
    errors="coerce"
)

orders["delivery_time_min"] = pd.to_numeric(
    orders["delivery_time_min"],
    errors="coerce"
)

# ==========================================
# 4. DATE FEATURES
# ==========================================

orders["order_year"] = orders["order_date"].dt.year

orders["order_month"] = orders["order_date"].dt.month

orders["order_day"] = orders["order_date"].dt.day

orders["day_name"] = orders["order_date"].dt.day_name()

# ==========================================
# 5. TIME PERIOD FEATURE
# ==========================================

conditions = [
    orders["order_hour"].between(6, 11),
    orders["order_hour"].between(12, 16),
    orders["order_hour"].between(17, 21),
    orders["order_hour"].between(22, 23) |
    orders["order_hour"].between(0, 5)
]

choices = [
    "Morning",
    "Afternoon",
    "Evening",
    "Night"
]

orders["time_period"] = np.select(
    conditions,
    choices,
    default="Unknown"
)

# ==========================================
# 6. WEEKEND LABEL
# ==========================================

orders["weekend_label"] = np.where(
    orders["is_weekend"].astype(str).str.lower().isin(
        ["1", "true", "yes"]
    ),
    "Weekend",
    "Weekday"
)

# ==========================================
# 7. DISTANCE CATEGORY
# ==========================================

distance_conditions = [
    orders["distance_km"].between(0, 3, inclusive="right"),
    orders["distance_km"].between(3, 7, inclusive="right"),
    orders["distance_km"] > 7
]

distance_choices = [
    "Short",
    "Medium",
    "Long"
]

orders["distance_category"] = np.select(
    distance_conditions,
    distance_choices,
    default="Unknown"
)

# ==========================================
# 8. DELIVERY TIME CATEGORY
# ==========================================

delivery_conditions = [
    orders["delivery_time_min"].between(0, 30),
    orders["delivery_time_min"].between(30, 45, inclusive="right"),
    orders["delivery_time_min"] > 45
]

delivery_choices = [
    "Fast",
    "Moderate",
    "Slow"
]

orders["delivery_category"] = np.select(
    delivery_conditions,
    delivery_choices,
    default="Unknown"
)

# ==========================================
# 9. BUSINESS ANALYSIS
# ==========================================

print("\n========== ORDER TIME ANALYSIS ==========")

print(orders["time_period"].value_counts())

print("\n========== WEEKEND ANALYSIS ==========")

print(orders["weekend_label"].value_counts())

print("\n========== DISTANCE ANALYSIS ==========")

print(orders["distance_category"].value_counts())

print("\n========== DELIVERY ANALYSIS ==========")

print(orders["delivery_category"].value_counts())

print("\n========== DAY OF WEEK ANALYSIS ==========")

print(orders["day_name"].value_counts())

# ==========================================
# 10. CHECK NEW COLUMNS
# ==========================================

new_columns = [
    "order_year",
    "order_month",
    "order_day",
    "day_name",
    "time_period",
    "weekend_label",
    "distance_category",
    "delivery_category"
]

print("\n========== NEW FEATURES ==========")

print(orders[new_columns].head(10))

# ==========================================
# 11. SAVE FEATURE-ENGINEERED DATASET
# ==========================================

output_file = OUTPUT_PATH / "orders_featured.csv"

orders.to_csv(output_file, index=False)

print("\nOriginal shape:", pd.read_csv(
    INPUT_PATH / "orders_cleaned.csv"
).shape)

print("New shape:", orders.shape)

print("Saved:", output_file)

print("\n FEATURE ENGINEERING COMPLETED!")
