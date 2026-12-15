
import pandas as pd

# Load raw dataset
df = pd.read_csv("dataset/raw/food_delivery_data.csv")

print("=" * 50)
print("FOOD DELIVERY DATA QUALITY REPORT")
print("=" * 50)

# 1. Dataset dimensions
print("\n1. DATASET SIZE")
print("Total rows:", df.shape[0])
print("Total columns:", df.shape[1])

# 2. Missing values
print("\n2. MISSING VALUES")
print(df.isnull().sum())

# 3. Duplicate records
print("\n3. DUPLICATE RECORDS")
print("Total duplicates:", df.duplicated().sum())

# 4. Duplicate Order IDs
print("\n4. DUPLICATE ORDER IDs")
print("Duplicate Order IDs:", df["Order_ID"].duplicated().sum())

# 5. Order status distribution
print("\n5. ORDER STATUS")
print(df["Order_Status"].value_counts(dropna=False))

# 6. Restaurant rating range
print("\n6. RESTAURANT RATING")
print(df["Restaurant_Rating"].describe())

# 7. Customer rating range
print("\n7. CUSTOMER RATING")
print(df["Customer_Rating"].describe())

# 8. Delivery time range
print("\n8. DELIVERY TIME")
print(df["Delivery_Time_Minutes"].describe())

# 9. Negative delivery times
print("\n9. INVALID DELIVERY TIMES")
print(
    "Negative delivery times:",
    (df["Delivery_Time_Minutes"] < 0).sum()
)

# 10. Unique values
print("\n10. UNIQUE VALUES")
for col in ["City", "Cuisine", "Order_Status", "Payment_Mode"]:
    print(f"{col}: {df[col].nunique()} unique values")

print("\nDATA QUALITY CHECK COMPLETED!")



# 11. BUSINESS RULE VALIDATION

print("\n11. BUSINESS RULE VALIDATION")

# Ratings must be between 1 and 5
print(
    "Invalid restaurant ratings:",
    (~df["Restaurant_Rating"].between(1, 5)).sum()
)

print(
    "Invalid customer ratings:",
    (~df["Customer_Rating"].between(1, 5)).sum()
)

# Age validation
print(
    "Invalid ages:",
    (~df["Age"].between(18, 100)).sum()
)

# Financial validation
print(
    "Negative order values:",
    (df["Order_Value"] < 0).sum()
)

print(
    "Negative discounts:",
    (df["Discount"] < 0).sum()
)

print(
    "Negative delivery fees:",
    (df["Delivery_Fee"] < 0).sum()
)

# Check financial calculation
expected_amount = (
    df["Order_Value"] - df["Discount"] + df["Delivery_Fee"]
)

print(
    "Final amount mismatches:",
    (df["Final_Amount"] != expected_amount).sum()
)

# Date validation
parsed_dates = pd.to_datetime(
    df["Order_Date"],
    format="%d-%m-%Y",
    errors="coerce"
)

print(
    "Invalid order dates:",
    parsed_dates.isna().sum()
)

print("\nBUSINESS RULE VALIDATION COMPLETED!")
