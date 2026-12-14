import os
from pathlib import Path
from dotenv import load_dotenv
import pandas as pd
from sqlalchemy import create_engine, text


load_dotenv(Path(__file__).parent.parent / ".env")

url = (f"postgresql+psycopg://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
       f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}")
engine = create_engine(url)


file_sales = Path(__file__).parent / "data" / "sales_2026.csv"
df = pd.read_csv(file_sales, parse_dates=["order_date"])

print("Ex 1")
df.to_sql("sales", engine, if_exists="replace", index=False)
print(pd.read_sql("select version()",engine))
#print(f"Loaded {len(df)} rows into table 'sales'")
print("Ex 2")
print(pd.read_sql("SELECT COUNT(*) AS rows, SUM(amount) AS total FROM sales", engine))
print("Ex 3")
print(pd.read_sql("SELECT CITY,SUM(AMOUNT) FROM sales group by CITY order by SUM(AMOUNT) DESC",engine))
#print(pd.read_sql("SELECT * FROM sales ORDER BY order_id LIMIT 3", engine))
print("Ex 4")
#print(pd.read_sql("SELECT CITY,SUM(AMOUNT) FROM sales group by CITY order by city",engine))
#print(pd.read_sql(f"SELECT COUNT(*) FROM sales where city = '{city}'",engine))

def sales_for_city(city):
    return pd.read_sql(text("SELECT * FROM sales WHERE city = :city"), engine, params={"city": city})

print(len(sales_for_city('Lahore')))


print("Ex 5")
# 1. the SQL version, biggest first
sql_df = pd.read_sql(
    "SELECT city, SUM(amount) AS total FROM sales GROUP BY city ORDER BY total DESC",
    engine,
)

# 2. the pandas version, same columns, same order
pandas_df = (
    df.groupby("city")["amount"].sum()
      .sort_values(ascending=False)
      .reset_index()                       # makes city a normal column again
      .rename(columns={"amount": "total"}) # same column name as SQL
)
pandas_df["total"] = pandas_df["total"].astype(float)

# 3. compare
print(f"SQL RESULT\n  {sql_df}")
print(pandas_df)
print("Match:", sql_df.equals(pandas_df))


print("Injection test")
city = "Lahore' OR '1'='1"
bad = pd.read_sql(f"SELECT * FROM sales WHERE city = '{city}'", engine)
print("f-string version:", len(bad))
print("parameter version:", len(sales_for_city(city)))