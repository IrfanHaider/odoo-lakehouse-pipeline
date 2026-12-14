def add_tax(amount: float, rate: float = 0.10) -> float:
    """Return the amount with tax added, rounded to 2 decimals."""
    return round(amount * (1 + rate), 2)

print (add_tax(10.5,10))
print (add_tax(10.5))



def group_sales(sales: list[dict]) -> tuple[dict, dict]:
    """Group sales by customer and return (totals, counts) dicts."""
    totals = {}
    counts = {}
    for sale in sales:
        customer = sale["customer"]
        amount   = sale["amount"]
        totals[customer] = totals.get(customer, 0) + amount
        counts[customer] = counts.get(customer, 0) + 1
    return totals, counts


def print_report(totals: dict, counts: dict) -> None:
    """Print a sorted sales table with grand total, or a no-data message."""
    if not totals:
        print("No sales available")
        return
    print(f"{'Customer':<18}{'Orders':>6}{'Total':>12}")
    for customer in sorted(totals, key=totals.get, reverse=True):
        print(f"{customer:<18}{counts[customer]:>6}{totals[customer]:>12,.2f}")
    print(f"Grand total: {sum(totals.values()):,.2f}")


def line_total(price: float, qty: int) -> float:
    """Return the total price for a single line item (price * qty)."""
    return price * qty


sales = [
    {"customer": "Ali Glass House", "amount": 12000},
    {"customer": "City Builders",   "amount": 4500},
    {"customer": "Ali Glass House", "amount": 8000},
    {"customer": "Noor Traders",    "amount": 2500},
    {"customer": "City Builders",   "amount": 3000},
    {"customer": "Ali Glass House", "amount": 5000},
]

print(line_total("3", 2))


help(group_sales)
