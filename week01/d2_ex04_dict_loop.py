stock = {"Lahore":120, "Karachi": 80, "Multan": 45}

for city,qty in stock.items():
    print(city,qty)

    print(stock.keys())
    print(stock.values())


prices = {"Silicone": 480,"Glass Sheet": 4500,"Sealant Gun": 1200,
          "Aluminium Frame": 2200,"Rubber GasKet": 150}
#prices={}

expensive = []
highest_price = 0

if len(prices)>0:
    for item,price in prices.items():
        print(f"{item:<15}{price:>10,.2f}" )
        if price > 1000:
            expensive.append(item)

        if price > highest_price:
            item_name = item
            highest_price = price
else:
    print("Prices are not available")
    item_name = ''
    highest_price = 0

if len(expensive) != 0:
    print(f"Products over 1,000: {', '.join(expensive)}")
if highest_price != 0:
    print(f"Most expensive: {item_name} ({highest_price:,.2f})")