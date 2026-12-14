cities = ["Lahore","Karachi","Multan"]
for city in cities:
        print(city.upper())
print("Done")

total=0
for n in [10,20,30]:
        total+=n
print(total)

total =0
highest = 0
amounts=[1800,4500,750,1200]
for i, amts in enumerate(amounts, start=1):
    print(f"Order {i}: {amts:,.2f}")
    total +=amts
    if amts > highest:
        highest=amts
avg = total/len(amounts)
print(f"Total: {total:,.2f}")
print(f"Average: {avg:,.2f}")
print(f"Highest: {highest:,.2f}")
