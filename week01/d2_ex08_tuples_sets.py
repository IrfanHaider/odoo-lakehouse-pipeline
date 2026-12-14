point=(31.5,74.3)
lat,lng=point
print(lat,lng)


cities = ["Lahore","Multan","Lahore"]
unique =set(cities)
print(unique)


customers_jan = ["Ali Glass House", "City Builders", "Ali Glass House", "Noor Traders"]
customers_feb = ["City Builders", "Star Aluminium", "Noor Traders", "City Builders"]
order = (101, "Silicone", 3)
jan = set(customers_jan)
feb= set(customers_feb)
lost_customers = jan - feb
both_months = jan & feb
all_customers = jan | feb
print(sorted(jan))
print(sorted(both_months))
print(sorted(lost_customers))
print(sorted(all_customers))
order_id, product, qty = order
print(f"Order {order_id}: {product} x{qty}")

