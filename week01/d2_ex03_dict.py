stock = {"Lahore": 120,"Karachi": 80}

print(stock["Lahore"])
stock["Multan"] = 45
stock["Karachi"] = 95
print ("Karachi" in stock)

print(stock.get("Quetta",'not available'))

del stock["Lahore"]
print(len(stock))
print(stock)


prices = {"Silicone": 450, "Glass Sheet":4500, "Aluminium Frame": 2200}


print(prices["Glass Sheet"])
prices["Sealant Gun"] = 1200
prices["Silicone"] = 480
print(prices)
print("Mirror" in prices)
print(prices.get("Mirror",0))
print(len(prices))
del prices["Aluminium Frame"]
print(prices)