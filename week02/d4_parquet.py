from pathlib import Path
from dotenv import load_dotenv
import pandas as pd
import time
import shutil

file_sales = Path(__file__).parent / "data" / "sales_2026.csv"
file_sales_parquet = Path(__file__).parent / "data" / "sales_2026_updated.parquet"
file_sales_csv = Path(__file__).parent / "data" / "sales_2026_updated.csv"

df = pd.read_csv(file_sales, parse_dates=["order_date"])
big = pd.concat([df]* 500 ,ignore_index=True)


big.to_parquet(file_sales_parquet,index=False)
big.to_csv(file_sales_csv,index=False)


#df_parquet.to_csv(file_sales_csv)

parquet_file_size = file_sales_parquet.stat().st_size /1024

csv_file_size = file_sales_csv.stat().st_size /1024
print("Ex 1:")
print(f"CSV:     {file_sales_csv.stat().st_size / 1024:,.0f} KB")
print(f"Parquet: {file_sales_parquet.stat().st_size / 1024:,.0f} KB")

print("Ex 2:")
start = time.perf_counter()
pd.read_csv(file_sales_csv)
print(f"CSV read:     {time.perf_counter() - start:.3f} s")

start = time.perf_counter()
pd.read_parquet(file_sales_parquet)
print(f"Parquet read: {time.perf_counter() - start:.3f} s")

print("EX: 3")
df_parquet_read = pd.read_parquet(file_sales_parquet)
df_csv_read = pd.read_csv(file_sales_csv)  # no parse_dates

print("--- Parquet dtypes ---")
print(df_parquet_read.dtypes)

print("\n--- CSV dtypes (no parse_dates) ---")
print(df_csv_read.dtypes)

print("EX: 4")
selected_columns = ["city","amount"]
print(pd.read_parquet(file_sales_parquet, columns=selected_columns).shape)

print("EX: 5")
partition_dir = Path(__file__).parent / "data" / "sales_by_month"

df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.strftime("%Y-%m")

if partition_dir.exists():
    shutil.rmtree(partition_dir)        # remove the previous run's output
df.to_parquet(partition_dir, partition_cols=["month"], index=False)


for folder in sorted(partition_dir.iterdir()):        # after writing
    print(f"{folder.name}: {len(list(folder.iterdir()))} file(s)")

print("EX: 6")
march = pd.read_parquet(partition_dir, filters=[("month", "=", "2026-03")])
print(f"March rows: {len(march)}")

# for month_folder in sorted(partition_dir.iterdir()):
#     for f in month_folder.iterdir():
#         size_kb = f.stat().st_size / 1024
#         print(f"  {month_folder.name}/{f.name}  ({size_kb:.1f} KB)")
