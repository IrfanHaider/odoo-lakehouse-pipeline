cities = ["lahore","karachi","multan"]
upper_cities = []
#for c in cities:
 #   upper_cities.append(c.upper())

print(upper_cities)

upper_cities = [c.upper() for c in cities ]

print(upper_cities)


print([c for c in cities if c == 'karachi'])


messy = "Silicone , Glass,  Aluminium "
amounts = [1800, 4500, 750, 1200]
sales = [
    {"customer": "Ali Glass House", "amount": 12000},
    {"customer": "City Builders", "amount": 4500},
    {"customer": "Ali Glass House", "amount": 8000},
    {"customer": "Noor Traders", "amount": 2500},
    {"customer": "City Builders", "amount": 3000},
    {"customer": "Ali Glass House", "amount": 5000},
]

ms = [m.strip() for m in messy.split(",")]
print(ms)


big_amount=[a for a in amounts if a >1000]
print(big_amount)

tax=[round(a * 1.1, 2) for a in amounts]
print(tax)

customer= [s["customer"] for s in sales if s["amount"]>=5000]
print (customer)


#for sale in sales:
 #   if sale["amount"] >= 5000:
    #    amts.append(sale["customer"])
#print(amts) 