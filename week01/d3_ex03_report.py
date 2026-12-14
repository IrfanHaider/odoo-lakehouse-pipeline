def min_max(numbers):
    return min(numbers), max(numbers)

low, high = min_max([5, 2, 9])
print(high + low)


def group_sales(sales):
    totals = {}
    counts = {}
    for sale in sales:
        customer = sale["customer"]
        amount   = sale["amount"]
        totals[customer] = totals.get(customer, 0) + amount
        counts[customer] = counts.get(customer, 0) + 1
    return totals, counts


def print_report(totals, counts):
    if not totals:
        print("No sales available")
        return
    print(f"{'Customer':<18}{'Orders':>6}{'Total':>12}")
    for customer in sorted(totals, key=totals.get, reverse=True):
        print(f"{customer:<18}{counts[customer]:>6}{totals[customer]:>12,.2f}")
    print(f"Grand total: {sum(totals.values()):,.2f}")


sales = [
    {"customer": "Ali Glass House", "amount": 12000},
    {"customer": "City Builders",   "amount": 4500},
    {"customer": "Ali Glass House", "amount": 8000},
    {"customer": "Noor Traders",    "amount": 2500},
    {"customer": "City Builders",   "amount": 3000},
    {"customer": "Ali Glass House", "amount": 5000},
]

totals, counts = group_sales(sales)
print_report(totals, counts)


totals, counts = group_sales([])
print_report(totals, counts)