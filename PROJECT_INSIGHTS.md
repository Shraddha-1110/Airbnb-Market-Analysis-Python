# New York City Airbnb Market Analysis – Key Insights

## 1. Project Overview
This project analyzes New York City Airbnb listing data using Python, Pandas, NumPy, Matplotlib, and Seaborn.

The dataset contains 29,918 listings across 223 neighbourhoods and was used to explore room types, listing prices, neighbourhood distribution, and availability.

## 2. Key Business Insights

### Room Type Analysis
- Entire home/apartment listings represent the largest category, with 16,410 listings.
- Private rooms account for 12,853 listings.
- Hotel rooms and shared rooms represent much smaller portions of the dataset.

### Price Analysis
- Manhattan has the highest median listing price at $265.
- Brooklyn follows at $156.
- Staten Island has the lowest median listing price at $105.50.
- Hotel rooms have the highest average listed price among room types at $1,030.51.

### Neighbourhood Analysis
- Bedford-Stuyvesant has the highest number of listings, with 2,012.
- Midtown follows with 1,879 listings.
- Williamsburg ranks third with 1,480 listings.

### Availability Analysis
- Average listing availability is 188.81 days per year.
- 1,675 listings are available throughout the entire year.

### Review Analysis
- The dataset contains 999,099 reviews.
- Average reviews per listing: 33.39.
- Listings with no reviews were identified during data quality analysis.

## 3. Data Cleaning and Quality
- Checked for duplicate records; none were found.
- Handled missing listing names and minimum-night values.
- Converted review dates into datetime format.
- Retained missing prices instead of estimating them.
- Flagged 194 potential price outliers.
- Identified 16 listings with minimum stays exceeding 365 nights.

## 4. Conclusion
The analysis shows that entire homes/apartments and private rooms make up most of the NYC Airbnb listings. Manhattan has the highest median listing price, while Bedford-Stuyvesant has the largest listing count among neighbourhoods.

These findings provide an overview of listing distribution, pricing differences, and availability across New York City.

## 5. Important Note
This project uses publicly available listing snapshot data, not actual booking transactions. Prices represent available listing prices and should not be interpreted as booking revenue. Price statistics are calculated using records with non-missing prices.