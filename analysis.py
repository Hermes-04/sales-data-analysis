import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


# --------------------------------------------------
# 1. LOAD DATA
# --------------------------------------------------

df = pd.read_csv("data/sales.csv")

print("=" * 50)
print("SALES DATA ANALYSIS")
print("=" * 50)

print(f"\nDataset contains {len(df)} transactions.")
print(f"Number of columns: {len(df.columns)}")


# --------------------------------------------------
# 2. DATA INSPECTION
# --------------------------------------------------

print("\n--- FIRST 5 ROWS ---")
print(df.head())

print("\n--- DATA INFORMATION ---")
df.info()

print("\n--- STATISTICAL SUMMARY ---")
print(df.describe())


# --------------------------------------------------
# 3. DATA PREPARATION
# --------------------------------------------------

df["Order_Date"] = pd.to_datetime(df["Order_Date"])

df["Month"] = df["Order_Date"].dt.to_period("M")


# --------------------------------------------------
# 4. KEY BUSINESS KPIs
# --------------------------------------------------

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_quantity = df["Quantity"].sum()
average_order_value = df["Sales"].mean()
profit_margin = (total_profit / total_sales) * 100

print("\n--- KEY BUSINESS KPIs ---")
print(f"Total Sales: ₹{total_sales:,.2f}")
print(f"Total Profit: ₹{total_profit:,.2f}")
print(f"Total Units Sold: {total_quantity}")
print(f"Average Order Value: ₹{average_order_value:,.2f}")
print(f"Profit Margin: {profit_margin:.2f}%")


# --------------------------------------------------
# 5. SALES BY PRODUCT
# --------------------------------------------------

product_sales = (
    df.groupby("Product")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n--- SALES BY PRODUCT ---")
print(product_sales)


# --------------------------------------------------
# 6. PROFIT BY PRODUCT
# --------------------------------------------------

product_profit = (
    df.groupby("Product")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

print("\n--- PROFIT BY PRODUCT ---")
print(product_profit)


# --------------------------------------------------
# 7. SALES BY REGION
# --------------------------------------------------

region_sales = (
    df.groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n--- SALES BY REGION ---")
print(region_sales)


# --------------------------------------------------
# 8. UNITS SOLD BY REGION
# --------------------------------------------------

region_quantity = (
    df.groupby("Region")["Quantity"]
    .sum()
    .sort_values(ascending=False)
)

print("\n--- UNITS SOLD BY REGION ---")
print(region_quantity)


# --------------------------------------------------
# 9. SALES PER UNIT BY REGION
# --------------------------------------------------

sales_per_unit = (
    df.groupby("Region")["Sales"].sum()
    / df.groupby("Region")["Quantity"].sum()
)

print("\n--- SALES PER UNIT BY REGION ---")
print(sales_per_unit.sort_values(ascending=False))


# --------------------------------------------------
# 10. MONTHLY SALES
# --------------------------------------------------

monthly_sales = (
    df.groupby("Month")["Sales"]
    .sum()
)

print("\n--- MONTHLY SALES ---")
print(monthly_sales)

highest_month = monthly_sales.idxmax()
lowest_month = monthly_sales.idxmin()

print(
    f"\nHighest Sales Month: {highest_month} "
    f"- ₹{monthly_sales.max():,.2f}"
)

print(
    f"Lowest Sales Month: {lowest_month} "
    f"- ₹{monthly_sales.min():,.2f}"
)


# --------------------------------------------------
# 11. MARCH VS APRIL ANALYSIS
# --------------------------------------------------

march_sales = (
    df[df["Order_Date"].dt.month == 3]
    .groupby("Product")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

april_sales = (
    df[df["Order_Date"].dt.month == 4]
    .groupby("Product")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n--- MARCH SALES BY PRODUCT ---")
print(march_sales)

print("\n--- APRIL SALES BY PRODUCT ---")
print(april_sales)


# --------------------------------------------------
# 12. APRIL SALES BY REGION
# --------------------------------------------------

april_region_sales = (
    df[df["Order_Date"].dt.month == 4]
    .groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n--- APRIL SALES BY REGION ---")
print(april_region_sales)


# --------------------------------------------------
# 13. CREATE CHARTS FOLDER
# --------------------------------------------------

charts_folder = Path("charts")
charts_folder.mkdir(exist_ok=True)


# --------------------------------------------------
# 14. SALES BY REGION CHART
# --------------------------------------------------

plt.figure(figsize=(8, 5))

region_sales.plot(kind="bar")

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales (₹)")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig(charts_folder / "sales_by_region.png", dpi=300)
plt.close()


# --------------------------------------------------
# 15. SALES BY PRODUCT CHART
# --------------------------------------------------

plt.figure(figsize=(9, 5))

product_sales.plot(kind="bar")

plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales (₹)")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig(charts_folder / "sales_by_product.png", dpi=300)
plt.close()


# --------------------------------------------------
# 16. MONTHLY SALES TREND
# --------------------------------------------------

plt.figure(figsize=(9, 5))

monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales (₹)")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig(charts_folder / "monthly_sales_trend.png", dpi=300)
plt.close()


# --------------------------------------------------
# 17. FINAL INSIGHTS
# --------------------------------------------------

laptop_sales = product_sales["Laptop"]
laptop_revenue_share = (laptop_sales / total_sales) * 100

print("\n" + "=" * 50)
print("KEY INSIGHTS")
print("=" * 50)

print(
    f"\n1. Total revenue generated: ₹{total_sales:,.2f}"
)

print(
    f"2. Total profit generated: ₹{total_profit:,.2f}"
)

print(
    f"3. Laptop sales contributed "
    f"{laptop_revenue_share:.2f}% of total revenue."
)

print(
    f"4. North was the highest-revenue region "
    f"with ₹{region_sales.iloc[0]:,.2f} in sales."
)

print(
    f"5. March had the highest monthly sales "
    f"at ₹{monthly_sales.max():,.2f}."
)

print(
    f"6. April had the lowest monthly sales "
    f"at ₹{monthly_sales.min():,.2f}."
)

print(
    "\nCharts saved in the 'charts' folder."
)

print("\nAnalysis completed successfully!")