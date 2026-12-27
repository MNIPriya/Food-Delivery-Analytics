import pandas as pd
from pathlib import Path

# Project paths
DATA_PATH = Path("data/raw")
REPORT_PATH = Path("reports")

REPORT_PATH.mkdir(parents=True, exist_ok=True)

# Load datasets
datasets = {
    "orders": pd.read_csv(DATA_PATH / "orders.csv"),
    "customers": pd.read_csv(DATA_PATH / "customers.csv"),
    "restaurants": pd.read_csv(DATA_PATH / "restaurants.csv"),
}

data_dictionary = []

print("\n========== DAY 2: DATASET UNDERSTANDING ==========")

for table_name, df in datasets.items():

    print(f"\n\n{'=' * 50}")
    print(f"TABLE: {table_name.upper()}")
    print("=" * 50)

    # 1. Shape
    print("\n1. Dataset shape")
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])

    # 2. Column names and data types
    print("\n2. Columns and data types")
    print(df.dtypes)

    # 3. Missing values
    print("\n3. Missing values")
    print(df.isnull().sum())

    # 4. Duplicate rows
    print("\n4. Duplicate rows")
    print(df.duplicated().sum())

    # 5. Unique values
    print("\n5. Unique values per column")
    print(df.nunique(dropna=True))

    # 6. Sample records
    print("\n6. First five records")
    print(df.head())

    # 7. Numerical summary
print("\n7. Numerical summary")

numerical_columns = df.select_dtypes(include="number").columns

if len(numerical_columns) > 0:
    print(df[numerical_columns].describe().T)
else:
    print("No numerical columns found in this dataset.")

    # 8. Categorical summaries
    print("\n8. Categorical column summaries")

    categorical_columns = df.select_dtypes(
        include=["object", "category"]
    ).columns

    for column in categorical_columns:
        print(f"\n{column}:")
        print(df[column].value_counts(dropna=False).head(10))

    # 9. Build data dictionary
    for column in df.columns:
        sample_values = df[column].dropna().astype(str).head(3).tolist()

        data_dictionary.append({
            "table_name": table_name,
            "column_name": column,
            "data_type": str(df[column].dtype),
            "missing_values": int(df[column].isnull().sum()),
            "unique_values": int(df[column].nunique(dropna=True)),
            "sample_values": " | ".join(sample_values),
            "business_meaning": ""
        })

# Save the data dictionary
dictionary_df = pd.DataFrame(data_dictionary)

dictionary_path = REPORT_PATH / "day2_data_dictionary.csv"
dictionary_df.to_csv(dictionary_path, index=False)

print("\n\n========== DAY 2 COMPLETED ==========")
print("Data dictionary saved to:", dictionary_path)

print("\n========== POSSIBLE KEY COLUMNS ==========")

for table_name, df in datasets.items():

    print(f"\n{table_name.upper()}")

    for column in df.columns:
        if "id" in column.lower():
            print(
                f"Column: {column} | "
                f"Unique values: {df[column].nunique()} | "
                f"Missing: {df[column].isnull().sum()}"
            )