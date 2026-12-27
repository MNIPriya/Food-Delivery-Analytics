
import pandas as pd
from pathlib import Path

# 1. Define dataset location
DATA_PATH = Path("data/raw")

# 2. Load datasets
orders = pd.read_csv(DATA_PATH / "orders.csv")
customers = pd.read_csv(DATA_PATH / "customers.csv")
restaurants = pd.read_csv(DATA_PATH / "restaurants.csv")

# 3. Display dataset shapes
print("\n========== DATASET SHAPES ==========")

print("Orders:", orders.shape)
print("Customers:", customers.shape)
print("Restaurants:", restaurants.shape)

# 4. Display column names
print("\n========== COLUMN NAMES ==========")

print("\nOrders columns:")
print(orders.columns.tolist())

print("\nCustomers columns:")
print(customers.columns.tolist())

print("\nRestaurants columns:")
print(restaurants.columns.tolist())

# 5. Display data types
print("\n========== DATA TYPES ==========")

print(orders.dtypes)

# 6. Check missing values
print("\n========== MISSING VALUES ==========")

print(orders.isnull().sum())

# 7. Check duplicate rows
print("\n========== DUPLICATES ==========")

print("Orders:", orders.duplicated().sum())
print("Customers:", customers.duplicated().sum())
print("Restaurants:", restaurants.duplicated().sum())

# 8. Display sample records
print("\n========== FIRST FIVE ORDERS ==========")

print(orders.head())

# 9. Numerical summary
print("\n========== NUMERICAL SUMMARY ==========")

print(orders.describe())

# 10. Unique order status values
print("\n========== ORDER STATUSES ==========")

print(orders["status"].value_counts(dropna=False))

print("\nDataset inspection completed!")
