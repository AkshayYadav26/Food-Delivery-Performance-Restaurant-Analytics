
import pandas as pd
from pathlib import Path

# Project paths
RAW_FILE = Path("dataset/raw/food_delivery_data.csv")
CLEANED_FILE = Path("dataset/cleaned/food_delivery_cleaned.csv")

# 1. Load raw data
df = pd.read_csv(RAW_FILE)

initial_rows = len(df)

print("=" * 50)
print("FOOD DELIVERY DATA CLEANING")
print("=" * 50)

print("Original rows:", initial_rows)

# 2. Remove unnecessary spaces from text columns
text_columns = df.select_dtypes(include=["object", "str"]).columns

for column in text_columns:
    df[column] = df[column].str.strip()

# 3. Convert date into proper datetime format
df["Order_Date"] = pd.to_datetime(
    df["Order_Date"],
    format="%d-%m-%Y",
    errors="raise"
)

# 4. Convert order time into proper time format
df["Order_Time"] = pd.to_datetime(
    df["Order_Time"],
    format="%H:%M:%S",
    errors="raise"
).dt.strftime("%H:%M:%S")

# 5. Standardize order status
df["Order_Status"] = df["Order_Status"].str.title()

# 6. Validate unique order IDs
if df["Order_ID"].duplicated().any():
    raise ValueError("Duplicate Order_ID found. Cleaning stopped.")

# 7. Validate ratings
if not df["Restaurant_Rating"].between(1, 5).all():
    raise ValueError("Invalid restaurant ratings found.")

if not df["Customer_Rating"].between(1, 5).all():
    raise ValueError("Invalid customer ratings found.")

# 8. Validate delivery time
if (df["Delivery_Time_Minutes"] < 0).any():
    raise ValueError("Negative delivery time found.")

# 9. Validate financial calculations
expected_amount = (
    df["Order_Value"] - df["Discount"] + df["Delivery_Fee"]
)

if not df["Final_Amount"].equals(expected_amount):
    raise ValueError("Financial calculation mismatch found.")

# 10. Convert date to ISO format for database compatibility
df["Order_Date"] = df["Order_Date"].dt.strftime("%Y-%m-%d")

# 11. Create cleaned dataset folder if missing
CLEANED_FILE.parent.mkdir(parents=True, exist_ok=True)

# 12. Export cleaned data
df.to_csv(CLEANED_FILE, index=False)

# 13. Cleaning summary
print("\nCLEANING SUMMARY")
print("Original rows:", initial_rows)
print("Cleaned rows:", len(df))
print("Rows removed:", initial_rows - len(df))
print("Duplicate rows:", df.duplicated().sum())
print("Unique orders:", df["Order_ID"].nunique())
print("Missing values:", df.isnull().sum().sum())

print("\nCleaned file saved at:", CLEANED_FILE)
print("\nDATA CLEANING COMPLETED SUCCESSFULLY!")
