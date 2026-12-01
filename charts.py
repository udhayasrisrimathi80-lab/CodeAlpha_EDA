import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
os.makedirs("charts", exist_ok=True)

df = pd.read_csv("train.csv")
df["Order Date"] = pd.to_datetime(df["Order Date"], format="%d/%m/%Y")
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month

# Chart 1: Sales by Category
cat = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
plt.figure(figsize=(8, 5))
sns.barplot(x=cat.index, y=cat.values)
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("charts/1_sales_by_category.png")
plt.close()

# Chart 2: Sales by Region
reg = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
plt.figure(figsize=(8, 5))
sns.barplot(x=reg.index, y=reg.values)
plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("charts/2_sales_by_region.png")
plt.close()

# Chart 3: Top 10 Sub-Categories
sub = df.groupby("Sub-Category")["Sales"].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(9, 6))
sns.barplot(x=sub.values, y=sub.index)
plt.title("Top 10 Sub-Categories by Sales")
plt.xlabel("Total Sales")
plt.ylabel("Sub-Category")
plt.tight_layout()
plt.savefig("charts/3_top_subcategories.png")
plt.close()

# Chart 4: Yearly Sales Trend
yr = df.groupby("Year")["Sales"].sum()
plt.figure(figsize=(8, 5))
plt.plot(yr.index, yr.values, marker="o")
plt.xticks(yr.index)
plt.title("Yearly Sales Trend")
plt.xlabel("Year")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("charts/4_yearly_trend.png")
plt.close()

# Chart 5: Monthly Sales (all years combined)
mon = df.groupby("Month")["Sales"].sum()
plt.figure(figsize=(9, 5))
sns.barplot(x=mon.index, y=mon.values)
plt.title("Sales by Month (2015-2018)")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("charts/5_monthly_sales.png")
plt.close()

# Chart 6: Sales Distribution (outliers-a cut panni)
limit = df["Sales"].quantile(0.95)
plt.figure(figsize=(8, 5))
sns.histplot(df[df["Sales"] <= limit]["Sales"], bins=40)
plt.title("Sales Distribution (up to 95th percentile)")
plt.xlabel("Sales")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/6_sales_distribution.png")
plt.close()

print("All 6 charts saved in 'charts' folder!")