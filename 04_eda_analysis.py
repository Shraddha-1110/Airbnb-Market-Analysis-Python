
import pandas as pd
import numpy as np

# Load cleaned dataset
df = pd.read_csv("data/airbnb_cleaned.csv")

print("\n========== AIRBNB EXPLORATORY DATA ANALYSIS ==========")

# 1. Overall business metrics
print("\n1. OVERALL BUSINESS METRICS")

print("Total listings:", len(df))
print("Unique hosts:", df["host_id"].nunique())
print("Neighbourhoods:", df["neighbourhood"].nunique())
print("Average availability:",
      round(df["availability_365"].mean(), 2))

# 2. Room type analysis
print("\n2. ROOM TYPE ANALYSIS")

room_analysis = df.groupby("room_type").agg(
    total_listings=("id", "count"),
    average_price=("price", "mean"),
    median_price=("price", "median"),
    average_reviews=("number_of_reviews", "mean")
).round(2)

print(room_analysis)

# 3. Neighbourhood group analysis
print("\n3. NEIGHBOURHOOD GROUP ANALYSIS")

neighbourhood_analysis = df.groupby(
    "neighbourhood_group"
).agg(
    total_listings=("id", "count"),
    average_price=("price", "mean"),
    median_price=("price", "median")
).round(2).sort_values(
    by="total_listings", ascending=False
)

print(neighbourhood_analysis)

# 4. Most popular neighbourhoods
print("\n4. TOP 10 NEIGHBOURHOODS BY LISTINGS")

top_neighbourhoods = df["neighbourhood"].value_counts().head(10)

print(top_neighbourhoods)

# 5. Price analysis by neighbourhood group
print("\n5. MEDIAN PRICE BY NEIGHBOURHOOD GROUP")

median_prices = df.groupby(
    "neighbourhood_group"
)["price"].median().sort_values(ascending=False)

print(median_prices)

# 6. Availability analysis
print("\n6. AVAILABILITY ANALYSIS")

print("Average availability:",
      round(df["availability_365"].mean(), 2))

print("Listings available all year:",
      (df["availability_365"] == 365).sum())

# 7. Review analysis
print("\n7. REVIEW ANALYSIS")

print("Total reviews:", df["number_of_reviews"].sum())

print("Average reviews per listing:",
      round(df["number_of_reviews"].mean(), 2))

print("\n========== EDA COMPLETED ==========")
