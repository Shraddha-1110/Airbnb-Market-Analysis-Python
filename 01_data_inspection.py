
import pandas as pd
import numpy as np

# Load Airbnb dataset
df = pd.read_csv("data/listings.csv")

# Display basic information
print("\n========== AIRBNB DATASET OVERVIEW ==========")

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nStatistical Summary:")
print(df.describe(include="all"))

print("\n========== INSPECTION COMPLETED ==========")
