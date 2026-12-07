"""Generate src/chartwise/datasets/data/sales.csv (synthetic, seeded, reproducible).

Usage:  python scripts/make_sales_dataset.py src/chartwise/datasets/data/sales.csv
"""

import sys

import numpy as np
import pandas as pd

rng = np.random.default_rng(212)
N = 600

products = {
    "Electronics": {"Laptop": 899.0, "Smartphone": 649.0, "Headphones": 129.0, "Monitor": 249.0},
    "Furniture": {"Office Chair": 189.0, "Desk": 329.0, "Bookshelf": 149.0},
    "Office Supplies": {"Notebook Pack": 12.5, "Ballpoint Pens": 6.0, "Printer Paper": 24.0, "Stapler": 9.5},
    "Clothing": {"T-Shirt": 18.0, "Jacket": 79.0, "Sneakers": 95.0},
}
category_p = [0.25, 0.15, 0.35, 0.25]
qty_range = {"Electronics": (1, 3), "Furniture": (1, 4), "Office Supplies": (1, 25), "Clothing": (1, 6)}
regions = ["North", "South", "East", "West"]
segments = ["Consumer", "Corporate", "Small Business"]
payments = ["Cash", "Credit Card", "E-Wallet", "Bank Transfer"]

# More orders in November-December (holiday season).
days = pd.date_range("2025-01-01", "2025-12-31", freq="D")
weights = np.where(days.month >= 11, 2.0, 1.0)
dates = np.sort(rng.choice(days.values, size=N, p=weights / weights.sum()))

rows = []
for i in range(N):
    cat = rng.choice(list(products), p=category_p)
    prod = rng.choice(list(products[cat]))
    base = products[cat][prod]
    unit_price = round(base * rng.uniform(0.9, 1.1), 2)
    lo, hi = qty_range[cat]
    quantity = int(rng.integers(lo, hi + 1))
    discount = float(rng.choice([0.0, 0.05, 0.10, 0.15, 0.20], p=[0.45, 0.2, 0.2, 0.1, 0.05]))
    revenue = round(unit_price * quantity * (1 - discount), 2)
    margin = rng.uniform(0.15, 0.35) - discount * 0.8
    profit = round(revenue * margin, 2)
    rows.append({
        "order_id": f"ORD-{i + 1:04d}",
        "order_date": pd.Timestamp(dates[i]).strftime("%Y-%m-%d"),
        "region": rng.choice(regions, p=[0.3, 0.2, 0.25, 0.25]),
        "customer_segment": rng.choice(segments, p=[0.5, 0.3, 0.2]),
        "category": cat,
        "product": prod,
        "unit_price": unit_price,
        "quantity": quantity,
        "discount": discount,
        "revenue": revenue,
        "profit": profit,
        "payment_method": rng.choice(payments, p=[0.2, 0.35, 0.3, 0.15]),
    })

pd.DataFrame(rows).to_csv(sys.argv[1], index=False, lineterminator="\n")
print("wrote", len(rows), "rows")
