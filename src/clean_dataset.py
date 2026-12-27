
import pandas as pd
from pathlib import Path

# ==========================================
# 1. PROJECT PATHS
# ==========================================

RAW_PATH = Path("data/raw")
PROCESSED_PATH = Path("data/processed")

PROCESSED_PATH.mkdir(parents=True, exist_ok=True)

# ==========================================
# 2. LOAD DATASETS
# ==========================================

orders = pd.read_csv(RAW_PATH / "orders.csv")
customers = pd.read_csv(RAW_PATH / "customers.csv")
restaurants = pd.read_csv(RAW_PATH / "restaurants.csv")

datasets = {
    "orders": orders,
    "customers": customers,
    "restaurants": restaurants
}

# ==========================================
# 3. STANDARDIZE COLUMN NAMES
# ==========================================

for name, df in datasets.items():

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    print(f"\n{name.upper()} COLUMN NAMES")
    print(df.columns.tolist())

# ==========================================
# 4. CHECK AND REMOVE EXACT DUPLICATES
# ==========================================

for name, df in datasets.items():

    duplicate_count = df.duplicated().sum()

    print(f"\n{name.upper()} DUPLICATES")
    print("Duplicate rows:", duplicate_count)

    df = df.drop_duplicates()
    datasets[name] = df

# ==========================================
# 5. CHECK MISSING VALUES
# ==========================================

for name, df in datasets.items():

    print(f"\n{name.upper()} MISSING VALUES")

    print(df.isnull().sum())

# ==========================================
# 6. CORRECT DATA TYPES
# ==========================================

# Orders date
if "order_date" in orders.columns:
    orders["order_date"] = pd.to_datetime(
        orders["order_date"],
        errors="coerce"
    )

# Customers date
if "signup_date" in customers.columns:
    customers["signup_date"] = pd.to_datetime(
        customers["signup_date"],
        errors="coerce"
    )

# Numeric columns
numeric_columns = {
    "orders": [
        "order_value",
        "delivery_fee",
        "discount",
        "distance_km",
        "delivery_time_min",
        "delivery_rating",
        "order_hour"
    ],
    "restaurants": [
        "lat",
        "lon",
        "price_for_two",
        "rating",
        "prep_time_min"
    ]
}

for table_name, columns in numeric_columns.items():

    df = datasets[table_name]

    for column in columns:

        if column in df.columns:

            df[column] = pd.to_numeric(
                df[column],
                errors="coerce"
            )

# ==========================================
# 7. CHECK INVALID VALUES
# ==========================================

print("\n========== INVALID VALUE CHECKS ==========")

checks = {
    "orders": {
        "order_value": lambda s: s < 0,
        "delivery_fee": lambda s: s < 0,
        "discount": lambda s: s < 0,
        "distance_km": lambda s: s < 0,
        "delivery_time_min": lambda s: s < 0,
        "delivery_rating": lambda s: s < 0
    },
    "restaurants": {
        "lat": lambda s: ~s.between(-90, 90),
        "lon": lambda s: ~s.between(-180, 180),
        "price_for_two": lambda s: s < 0,
        "prep_time_min": lambda s: s < 0
    }
}

for table_name, column_checks in checks.items():

    df = datasets[table_name]

    for column, condition in column_checks.items():

        if column in df.columns:

            invalid_count = condition(df[column]).fillna(False).sum()

            print(
                f"{table_name}.{column}: "
                f"{invalid_count} invalid values"
            )

# ==========================================
# 8. INVESTIGATE MISSING ORDER INFORMATION
# ==========================================

print("\n========== MISSING ORDER INVESTIGATION ==========")

for column in [
    "driver_id",
    "delivery_time_min",
    "delivery_rating"
]:

    if column in orders.columns:

        print(f"\nMissing {column} by order status:")

        print(
            orders.groupby(
                "status",
                dropna=False
            )[column]
            .apply(lambda s: s.isnull().sum())
        )

# ==========================================
# 9. SAVE CLEANED DATASETS
# ==========================================

for name, df in datasets.items():

    output_file = PROCESSED_PATH / f"{name}_cleaned.csv"

    df.to_csv(output_file, index=False)

    print(f"\nSaved: {output_file}")

# ==========================================
# 10. FINAL SUMMARY
# ==========================================

print("\n========== FINAL CLEANING SUMMARY ==========")

for name, df in datasets.items():

    print(f"\n{name.upper()}")
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])
    print("Missing values:", df.isnull().sum().sum())
    print("Duplicate rows:", df.duplicated().sum())

print("\n========== FINAL DATA TYPE CHECK ==========")

for name, df in datasets.items():

    print(f"\n{name.upper()}")

    print(df.dtypes)

    print("\nTotal missing values:")
    print(df.isnull().sum().sum())
print("\nINITIAL CLEANING COMPLETED!")