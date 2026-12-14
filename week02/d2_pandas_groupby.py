import pandas as pd
from pathlib import Path

file_sales = Path(__file__).parent / "data" / "sales_2026.csv"
df = pd.read_csv(file_sales, parse_dates=["order_date"])



by_city = df.groupby("city")["amount"].agg(["count", "sum"])
print("Ex 1:")
print(by_city.sort_values("sum", ascending=False))


print("Ex 2:")
totals = df.groupby("category")["amount"].sum().sort_values(ascending=False)
for category, total in totals.items():
    print(f"{category}: {total:,}")

print("Ex 3:")
df["month"]= df["order_date"].dt.strftime("%Y-%m")
print(df.groupby(["month"])["amount"].agg(["count","sum"]))


print("Ex 4:")
print((df["amount"] != df["qty"] * df["unit_price"]).sum())


print("Ex 5:")
print(df.groupby("product")["qty"].sum().sort_values(ascending=False).head(3))

print("Ex 6:")
print(df.pivot_table(index="city", columns="category", values="amount", aggfunc="sum", fill_value=0))

print("Ex 7:")
customer_sales = df.groupby("customer")["amount"].sum()
share = (customer_sales / df["amount"].sum() * 100).round(1)
print(share.sort_values(ascending=False).head(3))
