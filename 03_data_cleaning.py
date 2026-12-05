
import pandas as pd
import numpy as np

# Load original dataset
df = pd.read_csv("data/listings.csv")

print("========== DATA CLEANING STARTED ==========")

# 1. Create a copy of the original data
clean_df = df.copy()

# 2. Remove exact duplicate rows
clean_df = clean_df.drop_duplicates()

# 3. Handle missing listing names
clean_df["name"] = clean_df["name"].fillna("Unknown listing")

# 4. Handle missing minimum nights using median
median_minimum_nights = clean_df["minimum_nights"].median()
clean_df["minimum_nights"] = clean_df["minimum_nights"].fillna(
    median_minimum_nights
)

# 5. Convert last_review into datetime format
clean_df["last_review"] = pd.to_datetime(
    clean_df["last_review"], errors="coerce"
)

# 6. Handle missing review frequency
zero_review_mask = clean_df["number_of_reviews"] == 0

clean_df.loc[zero_review_mask, "reviews_per_month"] = (
    clean_df.loc[zero_review_mask, "reviews_per_month"].fillna(0)
)

# 7. Identify missing prices
missing_prices = clean_df["price"].isnull().sum()

# 8. Identify potential price outliers
price_99th_percentile = clean_df["price"].quantile(0.99)

clean_df["price_outlier_flag"] = (
    clean_df["price"] > price_99th_percentile
)

# 9. Flag unusual minimum-night requirements
clean_df["minimum_nights_flag"] = (
    clean_df["minimum_nights"] > 365
)

# 10. Display cleaning results
print("\nOriginal dataset shape:", df.shape)
print("Cleaned dataset shape:", clean_df.shape)

print("\nRemaining missing values:")
print(clean_df.isnull().sum())

print("\nMissing prices retained:", missing_prices)

print("\nPotential price outliers:",
      clean_df["price_outlier_flag"].sum())

print("\nListings with minimum nights above 365:",
      clean_df["minimum_nights_flag"].sum())

# 11. Save cleaned dataset
clean_df.to_csv("data/airbnb_cleaned.csv", index=False)

print("\nCleaned dataset saved successfully!")
print("========== DATA CLEANING COMPLETED ==========")
