import sys
import csv
from pathlib import Path

file_raw_orders = Path(__file__).parent / "data" / "raw_orders.csv"

def read_orders(path: Path) -> list[dict]:
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

if __name__ == "__main__":
    try:
        rows =read_orders(file_raw_orders)
    except FileNotFoundError:
        print(f"ERROR: input file not found: {file_raw_orders}")
        sys.exit(1)

    print(f"Read {len(rows)} rows from {file_raw_orders.name}")
# try:
#     with open(path,encoding="utf-8") as f:
#         data = f.read()
# except FileNotFoundError:
#     print(f"ERROR: input file not found: {path}")
#     sys.exit(1)


