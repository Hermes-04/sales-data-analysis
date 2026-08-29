import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

products = {
    "Laptop": 65000,
    "Monitor": 12000,
    "Keyboard": 1500,
    "Mouse": 800,
    "Headphones": 2500,
    "Webcam": 3000
}

categories = {
    "Laptop": "Electronics",
    "Monitor": "Electronics",
    "Keyboard": "Accessories",
    "Mouse": "Accessories",
    "Headphones": "Accessories",
    "Webcam": "Electronics"
}

regions = ["North", "South", "East", "West"]

data = []

start_date = datetime(2026, 1, 1)

for i in range(1, 101):

    product = random.choice(list(products.keys()))
    quantity = random.randint(1, 5)
    unit_price = products[product]

    order_date = start_date + timedelta(days=random.randint(0, 179))

    sales = quantity * unit_price
    cost = sales * random.uniform(0.65, 0.85)
    profit = sales - cost

    data.append({
        "Order_ID": 1000 + i,
        "Order_Date": order_date.strftime("%Y-%m-%d"),
        "Product": product,
        "Category": categories[product],
        "Region": random.choice(regions),
        "Quantity": quantity,
        "Unit_Price": unit_price,
        "Sales": round(sales, 2),
        "Profit": round(profit, 2)
    })

df = pd.DataFrame(data)

df.to_csv("data/sales.csv", index=False)

print("100-row sales dataset created successfully!")