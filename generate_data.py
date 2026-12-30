import csv
import random

random.seed(42)

regions = {
    "South": ["Bengaluru Indiranagar", "Bengaluru Jayanagar", "Chennai Adyar", "Hyderabad Banjara"],
    "West": ["Mumbai Bandra", "Pune Koregaon", "Ahmedabad Navrangpura"],
    "North": ["Delhi Saket", "Gurugram CyberHub", "Jaipur Malviya"],
    "East": ["Kolkata Park Street", "Bhubaneswar Sahid"]
}

products = [
    ("Wireless Earbuds", "Electronics", 2500, 1400),
    ("Smart Watch", "Electronics", 4800, 3100),
    ("USB-C Hub", "Accessories", 1200, 750),
    ("Laptop Stand", "Accessories", 1500, 850),
    ("Mechanical Keyboard", "Electronics", 3600, 2900),
    ("Cotton Kurta", "Apparel", 1400, 650),
    ("Denim Jacket", "Apparel", 2800, 2200),
    ("Running Shoes", "Footwear", 3200, 1900),
    ("Casual Sneakers", "Footwear", 2200, 1850),
    ("Travel Backpack", "Bags", 1900, 950),
    ("Insulated Bottle", "Lifestyle", 700, 380),
    ("Desk Lamp", "Lifestyle", 1100, 920),
]

months = [
    ("2026-07", "July"),
    ("2026-08", "August"),
    ("2026-09", "September"),
    ("2026-10", "October"),
    ("2026-11", "November"),
    ("2026-12", "December"),
]

rows = []
for i in range(1, 301):
    region = random.choice(list(regions.keys()))
    store = random.choice(regions[region])
    product, category, price, cost = random.choice(products)
    ym, month_name = random.choice(months)
    day = random.randint(1, 28)
    qty = random.randint(1, 15)
    discount_pct = random.choice([0, 0, 5, 10, 15, 25])

    gross_sales = price * qty
    discount_amt = round(gross_sales * (discount_pct / 100), 2)
    net_sales = round(gross_sales - discount_amt, 2)
    total_cost = cost * qty
    profit = round(net_sales - total_cost, 2)

    rows.append([
        f"TXN-{i:04d}", f"{ym}-{day:02d}", month_name, region, store,
        category, product, qty, price, discount_pct,
        net_sales, total_cost, profit
    ])

with open("retail_sales.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([
        "Transaction_ID", "Date", "Month", "Region", "Store",
        "Category", "Product", "Quantity", "Unit_Price_INR",
        "Discount_Pct", "Net_Sales_INR", "Total_Cost_INR", "Profit_INR"
    ])
    writer.writerows(rows)

print("Created retail_sales.csv with 300 rows!")