# Week 02 — Data Engineering Foundations

## What this week covers

File formats, REST APIs, and an incremental extract pipeline from a Postgres/Odoo database.

---

## Scripts

### `d4_parquet.py` — Parquet vs CSV

Demonstrates why Parquet is preferred over CSV for data engineering workloads.

| Exercise | What it shows |
|---|---|
| Ex 1 | File size: Parquet ~372 KB vs CSV ~7 677 KB (20× smaller) |
| Ex 2 | Read speed: Parquet is faster than CSV |
| Ex 3 | dtypes: Parquet preserves `datetime64`; CSV returns plain strings without `parse_dates` |
| Ex 4 | Column pruning: `read_parquet(columns=[...])` reads only the requested columns |
| Ex 5 | Hive partitioning: `to_parquet(partition_cols=["month"])` writes one folder per month |
| Ex 6 | Partition pruning: `filters=[("month", "=", "2026-03")]` reads only that folder |

**Key rule:** Always parse dates before writing to Parquet. Parquet stores the type once; CSV forces you to repeat `parse_dates=` on every read.

---

### `d5_api.py` — REST API ingestion

Calls the JSONPlaceholder public API to practise REST patterns.

| Exercise | What it shows |
|---|---|
| Ex 1 | GET `/users` — status code and record count |
| Ex 2 | `pd.json_normalize` flattens nested JSON into dot-notation columns |
| Ex 3 | `while True / break` pagination — stops when the page comes back empty |
| Ex 4 | `try / except requests.HTTPError` — log the error, don't crash |
| Ex 5 | Add `extracted_at` (UTC) and save to `data/posts.parquet` |

---

### `extract_odoo.py` — Incremental bronze extract

Watermark-based incremental extract from Postgres into a partitioned bronze lake.

**How it works:**

1. Reads `state/watermarks.json` for each table's last-seen `write_date` (defaults to `1900-01-01` on first run).
2. Runs `SELECT * FROM <table> WHERE write_date > :since ORDER BY write_date`.
3. If rows returned: writes `lake/bronze/<table>/extract_date=YYYY-MM-DD/<table>_HHMMSS.parquet` with an `extracted_at` column, then advances the watermark.
4. If zero rows: logs and skips — no file written, watermark unchanged.
5. Saves watermarks after **each** successful table (not at the end), so a mid-run failure cannot cause duplicates on the next run.
6. Exits with code 1 if any table fails or the database is unreachable.

**Test runs (2026-12-14):**

| Run | Trigger | res_partner | product_product | sale_order | sale_order_line |
|---|---|---|---|---|---|
| 1 | Clean state (no watermarks) | 8 | 6 | 60 | 109 |
| 2 | Immediate re-run | 0 | 0 | 0 | 0 |
| 3 | After `data/odoo_changes.sql` | 1 | 0 | 3 | 1 |

**`odoo_changes.sql` simulates:**
- 2 draft orders confirmed → `write_date` updated on `sale_order`
- 1 customer city changed → `write_date` updated on `res_partner`
- 1 new order + 1 new order line inserted

**Watermarks after Run 3:**
```json
{
  "res_partner":    "2026-12-14T13:39:35.145051",
  "product_product":"2026-09-01T09:00:00",
  "sale_order":     "2026-12-14T13:39:42.925252",
  "sale_order_line":"2026-12-14T13:39:42.925252"
}
```

---

## Lake layout

```
week02/
├── lake/
│   └── bronze/
│       ├── res_partner/extract_date=YYYY-MM-DD/<table>_HHMMSS.parquet
│       ├── product_product/...
│       ├── sale_order/...
│       └── sale_order_line/...
├── state/
│   └── watermarks.json
└── run_logs/
    └── extract_odoo.log
```

Folder names follow the Hive partition convention (`extract_date=YYYY-MM-DD`) so the lake is queryable by Athena, Spark, or BigQuery without any extra configuration.

---

## Safety notes

- Table names are interpolated directly into SQL (not bound as parameters) because SQL does not support parameterised table names. This is safe **only** because they come from the fixed `TABLES` list in the script, never from user input.
- The watermark is advanced only after the Parquet file is confirmed written. A crash during write leaves the watermark unchanged, so the next run re-extracts those rows rather than skipping them.
