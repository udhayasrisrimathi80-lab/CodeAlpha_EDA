import pandas as pd

df = pd.read_csv("train.csv")

# 1. Date columns-a date format-ku maathu
df["Order Date"] = pd.to_datetime(df["Order Date"], format="%d/%m/%Y")
df["Ship Date"] = pd.to_datetime(df["Ship Date"], format="%d/%m/%Y")

# 2. Postal Code missing values-a check pannu
print("Missing Postal Code rows:")
print(df[df["Postal Code"].isnull()][["City", "State", "Postal Code"]])

# 3. Postal Code-a fill pannu (Vermont, Burlington = 05401)
df["Postal Code"] = df["Postal Code"].fillna(5401)

# 4. Puthu columns: Year, Month
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month

# 5. Check
print("\nData types:")
print(df.dtypes)
print("\nDate range:")
print(df["Order Date"].min(), "to", df["Order Date"].max())
print("\nSales summary:")
print(df["Sales"].describe())

# Q1: Entha Category-la adhiga sales?
print("\nQ1: Sales by Category")
print(df.groupby("Category")["Sales"].sum().sort_values(ascending=False))

# Q2: Entha Region best?
print("\nQ2: Sales by Region")
print(df.groupby("Region")["Sales"].sum().sort_values(ascending=False))

# Q3: Top 10 Sub-Categories
print("\nQ3: Top 10 Sub-Categories")
print(df.groupby("Sub-Category")["Sales"].sum().sort_values(ascending=False).head(10))

# Q4: Year-wise sales trend
print("\nQ4: Yearly Sales")
print(df.groupby("Year")["Sales"].sum())

# Q5: Segment-wise average sales
print("\nQ5: Average Sales by Segment")
print(df.groupby("Segment")["Sales"].mean())

# Q6: Outliers (IQR method)
q1 = df["Sales"].quantile(0.25)
q3 = df["Sales"].quantile(0.75)
iqr = q3 - q1
upper = q3 + 1.5 * iqr
outliers = df[df["Sales"] > upper]
print("\nQ6: Outliers")
print("Upper limit:", upper)
print("Outlier count:", len(outliers))
print(outliers[["Product Name", "Sales"]].sort_values("Sales", ascending=False).head(5))