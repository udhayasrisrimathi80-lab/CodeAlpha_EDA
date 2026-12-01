# CodeAlpha_EDA

Exploratory Data Analysis on the Superstore Sales dataset (2015-2018) using Python, pandas, matplotlib and seaborn.
CodeAlpha Data Analytics Internship - Task 2 (EDA).

## Dataset
- 9,800 rows, 18 columns (orders, customers, region, category, sales)
- Date range: 03-01-2015 to 30-12-2018
- Data cleaning: converted Order Date and Ship Date to datetime, filled 11 missing Postal Codes (all Burlington, Vermont), no duplicate rows

## Files
- `load_data.py` - loads the data, checks shape, data types, missing values and duplicates
- `eda.py` - cleaning and EDA questions (Q1 to Q6)
- `charts.py` - creates the visualizations
- `train.csv` - dataset
- `*.png` - charts

## Key Findings
1. **Category:** Technology has the highest sales (~8.27 lakh), followed by Furniture (~7.29 lakh) and Office Supplies (~7.05 lakh).
2. **Region:** West is the top region (~7.10 lakh), South is the lowest (~3.89 lakh).
3. **Sub-Category:** Phones (~3.28 lakh) and Chairs (~3.23 lakh) lead the top 10.
4. **Yearly trend:** Sales dipped slightly in 2016, then grew every year: 2017 (~6.00 lakh) and 2018 (~7.22 lakh).
5. **Segment:** Average sales per order are very similar: Home Office (243), Corporate (233), Consumer (225).
6. **Outliers:** 1,145 orders are above the IQR upper limit (~500). The top ones are the Cisco TelePresence System and Canon imageCLASS 2200 Copier. Mean sales (230) is much higher than the median (54) because of these large orders.

## Tools
Python, pandas, matplotlib, seaborn

## Note
The dataset has no profit column, so the analysis is based on sales only.
