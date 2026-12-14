total =0
#amounts=[1800,4500,750,1200]
amounts=[]
if len(amounts) ==0:
    print("No orders to process")
else:
    highest = amounts[0]
    for i, amts in enumerate(amounts, start=1):
        print(f"Order {i}: {amts:,.2f}")
        total +=amts
        if amts > highest:
            highest=amts
    avg = total/len(amounts)
    print(f"Total: {total:,.2f}")
    print(f"Average: {avg:,.2f}")
    print(f"Highest: {highest:,.2f}")
