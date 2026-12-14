import csv
from pathlib import Path
from utils import clean_text, parse_amount

file_raworders = Path(__file__).parent / "data" / "raw_orders.csv"
file_cleanorders = Path(__file__).parent / "data" / "clean_orders.csv"
file_rejectedorders = Path(__file__).parent / "data" / "rejected_orders.csv"


with open(file_raworders, "r", encoding="utf-8", newline="") as f:
    csv_reader = csv.DictReader(f)
    fieldnames = csv_reader.fieldnames
    print(fieldnames)
    rows = list(csv_reader)

clean_rows = []
rejected_rows = []

for r in rows:
    missing = [field for field in fieldnames if not r[field].strip()]
    if missing:
        rejected_rows.append({
            "order_id": r["order_id"].strip(),
            "reason": f"missing: {', '.join(missing)}"
        })
    else:
        clean_rows.append({
            "order_id": r["order_id"].strip(),
            "customer": clean_text(r["customer"]),
            "product": r["product"].strip(),
            "qty": int(r["qty"]),
            "amount": parse_amount(r["amount"]),   # no round: keep full precision
        })

with open(file_cleanorders, "w", encoding="utf-8", newline="") as f:
    csv_writer = csv.DictWriter(f, fieldnames=fieldnames)
    csv_writer.writeheader()
    csv_writer.writerows(clean_rows)

with open(file_rejectedorders, "w", encoding="utf-8", newline="") as f:
    csv_writer = csv.DictWriter(f, fieldnames=["order_id", "reason"])
    csv_writer.writeheader()
    csv_writer.writerows(rejected_rows)

print(f"Clean rows written: {len(clean_rows)}")  
print(f"Rejected rows wirtten: {len(rejected_rows)}")