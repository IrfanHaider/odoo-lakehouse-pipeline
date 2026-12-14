import json
import csv
from pathlib import Path
from utils import parse_amount

file_clean_orders = Path(__file__).parent / "data" / "clean_orders.csv"
file_orders_copy =  Path(__file__).parent / "data" / "orders_copy.csv"
file_orders =  Path(__file__).parent / "data" / "orders.json"

def csv_to_json(csv_path, json_path):
    with open(csv_path, "r", encoding="utf-8", newline="") as f:
        csv_reader = csv.DictReader(f)
        rows = list(csv_reader)

    for r in rows:
        r["qty"]    = int(r["qty"])
        r["amount"] = parse_amount(r["amount"])

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=2)

    with open(json_path, encoding="utf-8") as f:
        loaded = json.load(f)

    return len(rows)


def json_to_csv(json_path, csv_path):
    with open(json_path, "r", encoding="utf-8") as f:
        rows = json.load(f)

    fieldnames = list(rows[0].keys())

    with open(csv_path, "w", encoding="utf-8", newline="") as f:
        csv_writer = csv.DictWriter(f, fieldnames=fieldnames)
        csv_writer.writeheader()
        csv_writer.writerows(rows)

    return len(rows)

print(csv_to_json(file_clean_orders, file_orders))
print(json_to_csv(file_orders, file_orders_copy))

original = file_clean_orders.read_text(encoding="utf-8")
copy     = file_orders_copy.read_text(encoding="utf-8")
if original == copy:
    print("Round trip OK: files are identical")
else:
    print("Not equal")

