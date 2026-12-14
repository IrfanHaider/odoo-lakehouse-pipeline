print(f"[{'abc':<8}]")
print(f"[{'abc':>8}]")
print(f"[{42.5:>8.2f}]")


item = "Silicone"
qty = 2
price = 900.00
total = (qty*price)
item1 = "GLass Sheet"
qty1 = 1 
price1 = 4500.00
total1 = (qty1 * price1)
gtotal = total+total1

print(f"{'Item':<15} {'Qty':>5} {'Price':>10} {'Total':>10}")
print("-" * 43)
print(f"{item:<15} {qty:>5} {price:>10.2f} {total:>10.2f}" )
print(f"{item1:<15} {qty1:>5} {price1:>10.2f} {total1:>10.2f}" )
print(f"{'-' * 43}")
print(f"{'Grand Total':<15} {'':>5} {'':>10} {gtotal:>10.2f}")