
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load cleaned dataset
df = pd.read_csv("data/airbnb_cleaned.csv")

# Create output folder
os.makedirs("visuals", exist_ok=True)

# Professional chart settings
sns.set_theme(style="whitegrid", context="notebook")

# Prepare data
room_data = df["room_type"].value_counts()

price_data = (
    df.dropna(subset=["price"])
    .groupby("neighbourhood_group")["price"]
    .median()
    .sort_values(ascending=False)
)

top_neighbourhoods = (
    df["neighbourhood"]
    .value_counts()
    .head(10)
    .sort_values()
)

availability_data = df["availability_365"]

# Create dashboard
fig, axes = plt.subplots(2, 2, figsize=(17, 12))

fig.patch.set_facecolor("#F4F6F9")

fig.suptitle(
    "NEW YORK CITY AIRBNB MARKET ANALYSIS",
    fontsize=21,
    fontweight="bold",
    color="#243447",
    y=0.98
)

# Chart 1: Room Type Distribution
sns.barplot(
    x=room_data.index,
    y=room_data.values,
    ax=axes[0, 0],
    color="#4C72B0"
)

axes[0, 0].set_title(
    "Listings by Room Type",
    fontsize=14,
    fontweight="bold",
    pad=12
)
axes[0, 0].set_xlabel("Room Type")
axes[0, 0].set_ylabel("Number of Listings")
axes[0, 0].tick_params(axis="x", rotation=15)

# Chart 2: Median Price by Borough
sns.barplot(
    x=price_data.index,
    y=price_data.values,
    ax=axes[0, 1],
    color="#55A868"
)

axes[0, 1].set_title(
    "Median Price by Neighbourhood Group",
    fontsize=14,
    fontweight="bold",
    pad=12
)
axes[0, 1].set_xlabel("Neighbourhood Group")
axes[0, 1].set_ylabel("Median Price (USD)")
axes[0, 1].tick_params(axis="x", rotation=15)

# Chart 3: Top 10 Neighbourhoods
sns.barplot(
    x=top_neighbourhoods.values,
    y=top_neighbourhoods.index,
    ax=axes[1, 0],
    color="#C44E52"
)

axes[1, 0].set_title(
    "Top 10 Neighbourhoods by Listings",
    fontsize=14,
    fontweight="bold",
    pad=12
)
axes[1, 0].set_xlabel("Number of Listings")
axes[1, 0].set_ylabel("Neighbourhood")

# Chart 4: Availability Distribution
sns.histplot(
    availability_data,
    bins=30,
    kde=True,
    ax=axes[1, 1],
    color="#8172B2"
)

axes[1, 1].set_title(
    "Listing Availability Distribution",
    fontsize=14,
    fontweight="bold",
    pad=12
)
axes[1, 1].set_xlabel("Available Days per Year")
axes[1, 1].set_ylabel("Number of Listings")

# Improve layout and prevent overlapping chart titles
fig.subplots_adjust(
    top=0.82,
    bottom=0.08,
    hspace=0.65,
    wspace=0.25
)

# Save dashboard
plt.savefig(
    "visuals/airbnb_analysis_dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

print("Dashboard saved successfully!")
print("Location: visuals/airbnb_analysis_dashboard.png")

plt.show()
