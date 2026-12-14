import json
import logging
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from dotenv import load_dotenv
import pandas as pd
from sqlalchemy import create_engine, text

LOG_FILE = Path(__file__).parent / "run_logs" / "extract_odoo.log"
LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

_fmt = logging.Formatter("%(asctime)s  %(levelname)-8s  %(message)s", datefmt="%Y-%m-%d %H:%M:%S")
_console = logging.StreamHandler()
_console.setFormatter(_fmt)
_file = logging.FileHandler(LOG_FILE)
_file.setFormatter(_fmt)

logging.basicConfig(level=logging.INFO, handlers=[_console, _file])


load_dotenv(Path(__file__).parent.parent / ".env")


def get_engine():
    url = (f"postgresql+psycopg://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
           f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}")
    return create_engine(url)


file_watermarks = Path(__file__).parent / "state" / "watermarks.json"


BRONZE = Path(__file__).parent / "lake" / "bronze"


def write_bronze(df: pd.DataFrame, table: str, run_ts) -> Path:
    df = df.copy()
    df["extracted_at"] = pd.Timestamp(run_ts)

    date_part = run_ts.strftime("%Y-%m-%d")
    time_part = run_ts.strftime("%H%M%S")
    out = BRONZE / table / f"extract_date={date_part}" / f"{table}_{time_part}.parquet"
    out.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(out, index=False)
    return out


# Table names come from TABLES below — a fixed internal list, never user input.
# They are interpolated into SQL directly because SQL does not support parameterised
# table names. This is safe here for the same reason it was unsafe on Day 3:
# the value is under our control, not the caller's.
def extract_table(engine, table: str, since) -> pd.DataFrame:
    sql = text(f"SELECT * FROM {table} WHERE write_date > :since ORDER BY write_date")
    with engine.connect() as conn:
        return pd.read_sql(sql, conn, params={"since": since})


TABLES = ["res_partner", "product_product", "sale_order", "sale_order_line"]

DEFAULT_WATERMARK = "1900-01-01"


def main():
    run_ts = datetime.now(timezone.utc)
    logging.info("Run started at %s", run_ts.isoformat())

    engine = get_engine()
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
    except Exception:
        logging.exception("Cannot connect to database")
        sys.exit(1)

    watermarks = {}
    if file_watermarks.exists():
        watermarks = json.loads(file_watermarks.read_text())

    file_watermarks.parent.mkdir(parents=True, exist_ok=True)

    failed = []
    for table in TABLES:
        since = watermarks.get(table, DEFAULT_WATERMARK)
        logging.info("Extracting %s since %s", table, since)
        try:
            df = extract_table(engine, table, since)
            if df.empty:
                logging.info("  -> 0 rows, skipping file write")
                continue
            out = write_bronze(df, table, run_ts)                    # write first …
            watermarks[table] = df["write_date"].max().isoformat()   # … then advance watermark
            file_watermarks.write_text(json.dumps(watermarks, indent=2, default=str))
            logging.info("  -> %d rows  ->  %s", len(df), out)
        except Exception:
            logging.exception("FAILED %s", table)
            failed.append(table)

    if failed:
        logging.error("Tables that failed: %s", failed)
        sys.exit(1)
    logging.info("Run complete.")


if __name__ == "__main__":
    main()
