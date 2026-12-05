# New York City Airbnb Market Analysis

## Project Overview
This project explores Airbnb listing data from New York City to understand room type distribution, listing prices, neighbourhood patterns, and availability.

The analysis was performed using Python and data analysis and visualization libraries.

## Objectives
- Analyze Airbnb listings across New York City.
- Compare listing prices across neighbourhood groups.
- Identify neighbourhoods with the highest listing counts.
- Explore room type distribution.
- Understand listing availability patterns.
- Perform data cleaning and quality checks.

## Tools & Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Visual Studio Code

## Dataset
- Source: [Inside Airbnb](https://insideairbnb.com/get-the-data/)
- Location: New York City, United States
- Snapshot: September 14, 2026
- Records: 29,918 listings
- Columns: 19 original columns

Download the New York City listings CSV from Inside Airbnb and save it as `data/listings.csv` before running the scripts.

## Project Structure

```text
Airbnb-Market-Analysis/
│
├── data/
│   ├── listings.csv
│   └── airbnb_cleaned.csv
│
├── visuals/
│   └── airbnb_analysis_dashboard.png
│
├── 01_data_inspection.py
├── 02_data_quality_check.py
├── 03_data_cleaning.py
├── 04_eda_analysis.py
├── 05_data_visualization.py
├── PROJECT_INSIGHTS.md
├── README.md
└── .gitignore
```

## Key Findings

### Room Type Analysis
- Entire home/apartment: 16,410 listings.
- Private room: 12,853 listings.
- Hotel room: 463 listings.
- Shared room: 192 listings.

### Price Analysis
- Manhattan has the highest median listing price at $265.
- Brooklyn has a median listing price of $156.
- Staten Island has the lowest median listing price at $105.50.
- Hotel rooms have the highest average listed price among room types at $1,030.51.

### Neighbourhood Analysis
- Bedford-Stuyvesant has the highest listing count, with 2,012.
- Midtown has 1,879 listings.
- Williamsburg has 1,480 listings.

### Availability Analysis
- Average availability: 188.81 days per year.
- Listings available for all 365 days: 1,675.

## Dashboard

The project includes a dashboard containing four visualizations:
1. Listings by Room Type
2. Median Price by Neighbourhood Group
3. Top 10 Neighbourhoods by Listings
4. Listing Availability Distribution

![Airbnb Analysis Dashboard](visuals/airbnb_analysis_dashboard.png)

## Data Cleaning
- Checked and removed duplicate records.
- Handled missing listing names.
- Filled missing minimum-night values using the median.
- Converted review dates to datetime format.
- Retained missing prices without estimating them.
- Flagged potential price outliers and unusually high minimum-night requirements.

## How to Run the Project

1. Clone or download this repository.
2. Download the dataset from Inside Airbnb.
3. Place `listings.csv` inside the `data` folder.
4. Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn
```

5. Run the Python scripts in numerical order:

```bash
python 01_data_inspection.py
python 02_data_quality_check.py
python 03_data_cleaning.py
python 04_eda_analysis.py
python 05_data_visualization.py
```

## Conclusion
This project demonstrates practical data analysis skills, including data inspection, data cleaning, exploratory data analysis, statistical summaries, and data visualization using Python.

## Important Note
This dataset represents a listing snapshot, not actual booking transactions. Listing prices are not booking revenue. Price statistics are calculated using listings with available price values. Listing counts should not be interpreted as actual booking demand.