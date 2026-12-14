# Week 1 — Weekly Orders Build

## What it does

`weekly_build.py` reads raw order rows from a CSV and checks each one against a set of validation rules.
Valid rows are cleaned (trimmed, typed, customer names title-cased) and rejected rows are kept with the reason they failed.
It writes clean and rejected CSVs plus a monthly JSON summary, and stops without writing anything if too many rows are rejected.

## How to run

From the `aws-de-journey` folder, with the `.venv` active:

```
python week01\weekly_build.py
```

The script exits with code `0` on success and `1` on failure. In PowerShell, check it with `echo $LASTEXITCODE`.

## Inputs

| File | Description |
|---|---|
| `data/raw_orders_2026.csv` | Raw orders with columns `order_id, order_date, customer, product, qty, amount` |

## Outputs

| File | Description |
|---|---|
| `data/clean_orders.csv` | Rows that passed every rule, with cleaned values |
| `data/rejected_orders.csv` | Rows that failed, as received, plus a `reason` column |
| `data/monthly_summary.json` | Run date, source file, clean/rejected counts, and per-month order count and total |
| `run_logs/pipeline.log` | Timestamped log of every run (also printed to the terminal) |

The output files are only written when the run passes the reject-rate check.

## Validation rules

Each row is checked in this order, and the first failure becomes its rejection reason:

| Field | Rule | Rejection message |
|---|---|---|
| `customer` | Must not be empty after trimming | `customer is missing` |
| `product` | Must not be empty after trimming | `product is missing` |
| `qty` | Must not be empty | `qty is missing` |
| `qty` | Must be a whole number | `qty is not a whole number: 'two'` |
| `qty` | Must be greater than 0 | `qty must be greater than 0, got -1` |
| `amount` | Must not be empty | `amount is missing` |
| `amount` | Must be a number (commas allowed, e.g. `1,440`) | `amount is not a number: 'abc'` |
| `order_date` | Must not be empty | `order_date is missing` |
| `order_date` | Must be a valid `YYYY-MM-DD` date | `order_date is not a valid date: '2026-13-01'` |

The whole run also fails, with exit code `1` and no output files, when:

- the input file does not exist
- the input file has no data rows
- the reject rate is above `MAX_REJECT_RATE` (currently `60.0`%)
