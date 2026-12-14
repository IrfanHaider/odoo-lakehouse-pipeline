import csv
import json
from pathlib import Path
from utils import group_sales, format_money
from datetime import date


file_clean_orders = Path(__file__).parent /"data" / "clean_orders.csv"
file_rejected_orders = Path(__file__).parent / "data" / "rejected_orders.csv"
file_summary = Path(__file__).parent / "data" / "summary.json"

with open(file_clean_orders, "r", encoding="utf-8", newline="") as f:
    csv_reader = csv.DictReader(f)
    rows = list(csv_reader)

#clean_rows = rows

with open(file_rejected_orders, "r", encoding="utf-8", newline="") as f:
    csv_reader = csv.DictReader(f)
    rejected_rows = list(csv_reader)

totals, counts = group_sales(rows)

summary = {
    "run_date": date.today().isoformat(),
    "orders_loaded": len(rows),
    "rejected": len(rejected_rows),
    "customers": {c: totals[c] for c in sorted(totals)}
}


with open(file_summary, "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2)

with open(file_summary, encoding="utf-8") as f:
    loaded = json.load(f)

print(f"Loaded from JSON: {len(loaded['customers'])} customers")
for customer, amount in loaded["customers"].items():
    #print(f"{customer}: PKR {amount:,.2f}")
    print(f"{customer} {format_money(amount)}")
