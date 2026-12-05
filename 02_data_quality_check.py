
import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("data/listings.csv")

print("\n========== DATA QUALITY CHECK ==========")

# Check invalid prices
print("\nPrice Analysis:")
print("Zero prices:", (df["price"] == 0).sum())
print("Negative prices:", (df["price"] < 0).sum())
print("Maximum price:", df["price"].max())
print("Minimum price:", df["price"].min())

# Price distribution
print("\nPrice Percentiles:")
print(df["price"].quantile([0.25, 0.50, 0.75, 0.90, 0.95, 0.99]))

# Minimum nights analysis
print("\nMinimum Nights Analysis:")
print(df["minimum_nights"].describe())

# Check unusual minimum nights
print("\nListings with minimum nights above 365:")
print((df["minimum_nights"] > 365).sum())

# Check room types
print("\nRoom Type Distribution:")
print(df["room_type"].value_counts())

# Check neighbourhood groups
print("\nNeighbourhood Group Distribution:")
print(df["neighbourhood_group"].value_counts())

# Check listings without reviews
print("\nListings with zero reviews:")
print((df["number_of_reviews"] == 0).sum())

print("\n========== CHECK COMPLETED ==========")
