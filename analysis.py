import pandas as pd

df = pd.read_csv("data/sales.csv")

print("FIRST 5 ROWS:")
print(df.head())

print("\nDATA INFORMATION:")
print(df.info())

print("\nSTATISTICS:")
print(df.describe())

print("\nSALES BY PRODUCT:")
product_sales = df.groupby("Product")["Sales"].sum()
print(product_sales)

print("\nKEY BUSINESS KPIs:")

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_quantity = df["Quantity"].sum()
average_order_value = df["Sales"].mean()
profit_margin = (total_profit / total_sales) * 100

print(f"Total Sales: ₹{total_sales:,.2f}")
print(f"Total Profit: ₹{total_profit:,.2f}")
print(f"Total Units Sold: {total_quantity}")
print(f"Average Order Value: ₹{average_order_value:,.2f}")
print(f"Profit Margin: {profit_margin:.2f}%")

print("\nSALES BY REGION:")

region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)

print(region_sales)

import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))

region_sales.plot(kind="bar")

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales (₹)")
plt.xticks(rotation=0)

plt.tight_layout()
plt.show()

plt.figure(figsize=(9, 5))

product_sales.sort_values(ascending=False).plot(kind="bar")

plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales (₹)")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

print("\nPROFIT BY PRODUCT:")

product_profit = df.groupby("Product")["Profit"].sum().sort_values(ascending=False)

print(product_profit)

print("\nMONTHLY SALES:")

df["Order_Date"] = pd.to_datetime(df["Order_Date"])

df["Month"] = df["Order_Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Sales"].sum()

print(monthly_sales)

plt.figure(figsize=(9, 5))

monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales (₹)")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

print("\nMONTHLY SALES SUMMARY:")

highest_month = monthly_sales.idxmax()
lowest_month = monthly_sales.idxmin()

print(f"Highest Sales Month: {highest_month} - ₹{monthly_sales.max():,.2f}")
print(f"Lowest Sales Month: {lowest_month} - ₹{monthly_sales.min():,.2f}")

print("\nMARCH SALES BY PRODUCT:")

march_sales = df[df["Order_Date"].dt.month == 3].groupby("Product")["Sales"].sum()
print(march_sales.sort_values(ascending=False))


print("\nAPRIL SALES BY PRODUCT:")

april_sales = df[df["Order_Date"].dt.month == 4].groupby("Product")["Sales"].sum()
print(april_sales.sort_values(ascending=False))

print("\nAPRIL SALES BY REGION:")

april_region_sales = (
    df[df["Order_Date"].dt.month == 4]
    .groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print(april_region_sales)

print("\nUNITS SOLD BY REGION:")

region_quantity = (
    df.groupby("Region")["Quantity"]
    .sum()
    .sort_values(ascending=False)
)

print(region_quantity)

print("\nSALES PER UNIT BY REGION:")

sales_per_unit = (
    df.groupby("Region")["Sales"].sum()
    / df.groupby("Region")["Quantity"].sum()
)

print(sales_per_unit.sort_values(ascending=False))

