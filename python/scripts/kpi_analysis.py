
import pandas as pd
from pathlib import Path

# Configuration
INPUT_FILE = Path("dataset/cleaned/food_delivery_cleaned.csv")
REPORT_DIR = Path("python/reports")

SLA_MINUTES = 45
MIN_RESTAURANT_ORDERS = 30

REPORT_DIR.mkdir(parents=True, exist_ok=True)

# 1. Load cleaned data
df = pd.read_csv(INPUT_FILE)

df["Order_Date"] = pd.to_datetime(
    df["Order_Date"],
    format="%Y-%m-%d"
)

df["Order_Status"] = df["Order_Status"].str.strip().str.title()

# 2. Separate delivered and cancelled orders
delivered = df[df["Order_Status"] == "Delivered"].copy()
cancelled = df[df["Order_Status"] == "Cancelled"].copy()

# 3. Calculate KPIs
total_orders = df["Order_ID"].nunique()

average_delivery_time = delivered[
    "Delivery_Time_Minutes"
].mean()

valid_restaurant_ratings = df[
    df["Restaurant_Rating"].between(1, 5)
]["Restaurant_Rating"]

average_restaurant_rating = valid_restaurant_ratings.mean()

on_time_orders = (
    delivered["Delivery_Time_Minutes"] <= SLA_MINUTES
).sum()

delayed_orders = (
    delivered["Delivery_Time_Minutes"] > SLA_MINUTES
).sum()

on_time_percentage = (
    on_time_orders / len(delivered) * 100
    if len(delivered) > 0 else 0
)

cancellation_rate = (
    len(cancelled) / total_orders * 100
    if total_orders > 0 else 0
)

missing_customer_ratings = delivered["Customer_Rating"].isna().sum()

missing_customer_rating_percentage = (
    missing_customer_ratings / len(delivered) * 100
    if len(delivered) > 0 else 0
)

total_revenue = delivered["Final_Amount"].sum()

# 4. Monthly order volume
df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)

monthly_orders = (
    df.groupby("Month")
    .agg(Total_Orders=("Order_ID", "nunique"))
    .reset_index()
)

monthly_orders.to_csv(
    REPORT_DIR / "monthly_order_volume.csv",
    index=False
)


# 5. Restaurant performance

# Ratings: all orders with valid restaurant ratings
restaurant_ratings = (
    df[df["Restaurant_Rating"].between(1, 5)]
    .groupby(["Restaurant_ID", "Restaurant_Name"])
    .agg(
        Total_Orders=("Order_ID", "nunique"),
        Average_Rating=("Restaurant_Rating", "mean")
    )
)

# Delivery time: delivered orders only
restaurant_delivery = (
    delivered.groupby(["Restaurant_ID", "Restaurant_Name"])
    .agg(
        Delivered_Orders=("Order_ID", "nunique"),
        Average_Delivery_Time=("Delivery_Time_Minutes", "mean")
    )
)

restaurant_performance = restaurant_ratings.join(
    restaurant_delivery,
    how="left"
).reset_index()

top_restaurants = restaurant_performance[
    restaurant_performance["Total_Orders"] >= MIN_RESTAURANT_ORDERS
].sort_values(
    by="Average_Rating",
    ascending=False
).head(10)

top_restaurants.to_csv(
    REPORT_DIR / "top_10_restaurants.csv",
    index=False
)


# 6. Create KPI summary
kpis = {
    "Total Orders": total_orders,
    "Delivered Orders": len(delivered),
    "Cancelled Orders": len(cancelled),
    "Average Delivery Time (Minutes)": round(average_delivery_time, 2),
    "Average Restaurant Rating": round(average_restaurant_rating, 2),
    "On-Time Orders": int(on_time_orders),
    "Delayed Orders": int(delayed_orders),
    "On-Time Delivery Percentage": round(on_time_percentage, 2),
    "Cancellation Rate Percentage": round(cancellation_rate, 2),
    "Missing Customer Ratings": int(missing_customer_ratings),
    "Missing Customer Rating Percentage": round(
        missing_customer_rating_percentage, 2
    ),
    "Delivered Order Sales Value": int(total_revenue)
}

kpi_report = pd.DataFrame(
    list(kpis.items()),
    columns=["KPI", "Value"]
)

kpi_report.to_csv(
    REPORT_DIR / "kpi_summary.csv",
    index=False
)

# 7. Display results
print("=" * 55)
print("FOOD DELIVERY BUSINESS KPI REPORT")
print("=" * 55)

for name, value in kpis.items():
    print(f"{name}: {value}")

print("\nTOP 10 RESTAURANTS")
print(top_restaurants.to_string(index=False))

print("\nMONTHLY ORDER VOLUME")
print(monthly_orders.to_string(index=False))

print("\nREPORTS SAVED SUCCESSFULLY!")
print("Location:", REPORT_DIR)
