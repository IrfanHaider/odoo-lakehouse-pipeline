import pandas as pd
from  utils import parse_amount,format_money
from pathlib import Path

file_sales = Path(__file__).parent / "data" / "sales_2026.csv"
df = pd.read_csv(file_sales)

# 1
print(df.shape)
#2
df.info()

#3
top3 = df.set_index("customer")["amount"].head(3)
parts= []
for customer, amount in top3.items():
        parts.append(f"{customer} {amount}")
print(" · ".join(parts))

#4
print(len(df[df["city"] == "Lahore"]))

#5
print(len(df[df["amount"] > 20000]))

#6
glass_karachi = df[(df["category"]=="Glass") & (df["city"]=="Karachi" )]
print(f"{len(glass_karachi)} orders, total {glass_karachi['amount'].sum():,}")

#7
print(df[["order_id", "customer","product","amount"]].sort_values(["amount","order_id"], ascending=[False,True]).head(5))

#8

print(f"Total {df["amount"].sum():,} average {df["amount"].mean():,.2f} max {df["amount"].max():,} ")

#9
n_customers = df["customer"].nunique()
top3 = df["customer"].value_counts().head(3)
print(f"{n_customers} customers · " + ", ".join(f"{name} {count}" for name, count in top3.items()))

#10
print(len(df[df["city"].isin(["Islamabad","Multan"])]))