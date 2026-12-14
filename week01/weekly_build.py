import logging
import sys
import csv
import json
from pathlib import Path
from datetime import date
from utils import parse_qty, parse_amount, clean_text

MAX_REJECT_RATE = 60.0
log_dir = Path(__file__).parent / "run_logs"
log_dir.mkdir(exist_ok=True)
file_raw_orders = Path(__file__).parent / "data" / "raw_orders_2026.csv"
file_clean_orders = Path(__file__).parent / "data" / "clean_orders.csv"
file_rejected_orders = Path(__file__).parent / "data" / "rejected_orders.csv"
file_monthly_summary = Path(__file__).parent / "data" / "monthly_summary.json"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | [%(levelname)s] | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler(log_dir / "pipeline.log", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)
log= logging.getLogger(__name__)


def read_orders(path: Path) -> list[dict]:
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_orders(path: Path, rows: list[dict], fieldnames: list[str]) -> None:
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def clean_row(row: dict) -> dict:
    """Return a cleaned row, or raise ValueError with a business reason."""
    customer = clean_text(row["customer"])
    if not customer:
        raise ValueError("customer is missing")

    product = row["product"].strip()
    if not product:
        raise ValueError("product is missing")
    

    qty = parse_qty(row["qty"])
    amount = parse_amount(row["amount"])

    date_text = row["order_date"].strip()
    if not date_text:
        raise ValueError("order_date is missing")
    try:
        ord_date = date.fromisoformat(date_text)
    except ValueError:
        raise ValueError(f"order_date is not a valid date: '{date_text}'")

    return {**row, "order_date": ord_date, "customer": customer, "product": product,
            "qty": qty, "amount": amount}


def monthly_summary(rows: list[dict]) -> dict:
    """Group clean rows by month ("2026-10") with an order count and total amount."""
    summary = {}
    for row in rows:
        month = row["order_date"].strftime("%Y-%m")
        if month not in summary:
            summary[month] = {"orders": 0, "total": 0.0}
        summary[month]["orders"] += 1
        summary[month]["total"] += row["amount"]

    for month in summary:
        summary[month]["total"] = round(summary[month]["total"], 2)
    return dict(sorted(summary.items()))


def main() -> None:
    log.info("Run started: reading %s", file_raw_orders.name)
    try:
        rows = read_orders(file_raw_orders)
    except FileNotFoundError:
        log.error("input file not found: %s", file_raw_orders)
        sys.exit(1)

    if not rows:
        log.error("input file has no data rows: %s - no output files written",
                  file_raw_orders.name)
        sys.exit(1)

    log.info("Read %d rows from %s", len(rows), file_raw_orders.name)

    clean = []
    rejected = []
    for row in rows:
        try:
            cleaned = clean_row(row)
            clean.append(cleaned)
            log.info("accepted: order %s", row["order_id"])
        except ValueError as e:
            rejected.append({**row, "reason": str(e)})
            log.warning("rejected: order %s -> %s", row["order_id"], e)

    reject_rate = len(rejected) / len(rows) * 100
    log.info("%d accepted, %d rejected (%.1f%%)", len(clean), len(rejected), reject_rate)

    if reject_rate > MAX_REJECT_RATE:
        log.error("reject rate %.1f%% is above the limit of %.1f%% - no output files written",
                  reject_rate, MAX_REJECT_RATE)
        sys.exit(1)

    fieldnames = list(rows[0].keys())
    write_orders(file_clean_orders, clean, fieldnames)
    write_orders(file_rejected_orders, rejected, fieldnames + ["reason"])
    log.info("Wrote %s and %s", file_clean_orders.name, file_rejected_orders.name)

    months = monthly_summary(clean)
    summary = {
        "run_date": date.today().isoformat(),
        "source_file": file_raw_orders.name,
        "orders_clean": len(clean),
        "orders_rejected": len(rejected),
        "months": months,
    }
    with open(file_monthly_summary, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    log.info("Wrote %s (%d months)", file_monthly_summary.name, len(months))

    log.info("Run finished")


if __name__ == "__main__":
    main()
