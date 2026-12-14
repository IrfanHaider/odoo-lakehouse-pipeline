import csv
from pathlib import Path
from utils import clean_text, parse_amount , format_money

file = Path(__file__).parent / "data" / "raw_orders.csv"

with open (file,encoding="utf-8",newline="") as f:
    reader = csv.DictReader(f)
    print(f"Columns: {reader.fieldnames}")
    rows = list(reader)

countrows = 0
for r in rows:
    countrows = countrows+1


print(f"Rows: {len(rows)}")
print(rows[0])

for r in rows:
    order_id  = r["order_id"].strip()
    customer  = clean_text(r["customer"])
    product   = r["product"].strip()
    amount    = parse_amount(r["amount"])
    print(f"{order_id} | {customer} | {product} | {format_money(amount)}")


with open(file, encoding="utf-8") as f:
    lines = f.readlines()
print(lines[1].split(","))