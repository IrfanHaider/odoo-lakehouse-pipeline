from utils import clean_text, parse_amount, add_tax, format_money, group_sales

raw_orders = [
    {"customer": "  ali glass house ", "amount": "12,000"},
    {"customer": "city builders", "amount": "4,500.50"},
    {"customer": "ALI GLASS HOUSE", "amount": "8,000"},
]

orders = [
    {"customer": clean_text(o["customer"]), "amount": parse_amount(o["amount"])}
    for o in raw_orders
]

totals, counts = group_sales(orders)

for customer in sorted(totals):
    label = "order" if counts[customer] == 1 else "orders"
    print(f"{customer}: {counts[customer]} {label}, {format_money(add_tax(totals[customer]))} incl. tax")