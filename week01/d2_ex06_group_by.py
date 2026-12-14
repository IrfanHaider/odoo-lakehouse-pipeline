words = ["glass","frame","glass","glass"]
counts = {}

for w in words:
    counts[w] = counts.get(w,0)+1

print(counts)

sales = [
    {"customer": "Ali Glass House", "amount": 12000},
    {"customer": "City Builders", "amount": 4500},
    {"customer": "Ali Glass House", "amount": 8000},
    {"customer": "Noor Traders", "amount": 2500},
    {"customer": "City Builders", "amount": 3000},
    {"customer": "Ali Glass House", "amount": 5000},
    {"customer": "Noor Traders", "amount": 50000}
]
    
countcust = {}
totals = {}

if len(sales) >0:
    for sale in sales:
        customer = sale["customer"]
        amount   = sale["amount"]
        countcust[customer] = countcust.get(customer, 0) + 1
        totals[customer]    = totals.get(customer, 0) + amount


    print(f"{'Customer':<18}{'Orders':>6}{'Total':>12}")
    for customer in sorted(totals, key=totals.get, reverse=True):
        print(f"{customer:<18}{countcust[customer]:>6}{totals[customer]:>12,.2f}")

    print(f"Grand total: {sum(totals.values()):,.2f}")
else:
    print("No sales available")