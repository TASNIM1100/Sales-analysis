"""One-off script to generate data/raw_dataset.csv with 120+ rows."""
import csv
import os
import random
from datetime import datetime, timedelta

random.seed(42)

REGIONS = ["West", "East", "Central", "South"]
CATEGORY_SUBS = {
    "Technology": ["Phones", "Accessories", "Copiers", "Machines"],
    "Furniture": ["Chairs", "Tables", "Bookcases"],
    "Office Supplies": ["Paper", "Binders", "Labels", "Storage", "Art"],
}

START = datetime(2019, 1, 1)
NUM_ROWS = 120

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT_PATH = os.path.join(PROJECT_ROOT, "data", "raw_dataset.csv")

rows = []
for i in range(NUM_ROWS):
    order_id = f"CA-2019-{100001 + i}"
    day_offset = random.randint(0, 900)
    order_date = (START + timedelta(days=day_offset)).strftime("%Y-%m-%d")
    region = random.choice(REGIONS)
    category = random.choice(list(CATEGORY_SUBS.keys()))
    sub_category = random.choice(CATEGORY_SUBS[category])
    quantity = random.randint(1, 12)
    unit_price = random.uniform(8.0, 450.0)
    sales = round(unit_price * quantity * random.uniform(0.85, 1.15), 2)
    discount = random.choice([0.0, 0.0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.35, 0.5])
    effective_sales = sales * (1 - discount * 0.3)
    margin = random.uniform(0.08, 0.32)
    if discount > 0.35:
        margin -= 0.15
    profit = round(effective_sales * margin - (discount * sales * 0.4), 2)
    sales = round(sales, 2)
    rows.append(
        [order_id, order_date, region, category, sub_category, sales, quantity, discount, profit]
    )

with open(OUT_PATH, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(
        ["Order ID", "Order Date", "Region", "Category", "Sub-Category", "Sales", "Quantity", "Discount", "Profit"]
    )
    w.writerows(rows)

print(f"Wrote {NUM_ROWS} rows to {OUT_PATH}")
