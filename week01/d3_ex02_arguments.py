def add_tax(amount,rate=0.10):
    return round(amount * (1 + rate),2)


def format_money(amount,currency="PKR",decimals=2):
    return f"{currency} {amount:,.{decimals}f}"

#print(add_tax(1000))                    # 1100.0  — uses default rate
#print(add_tax(1000, 0.17))              # 1170.0  — rate passed by position
#print(add_tax(rate=0.05, amount=1000))  # 1050.0  — keyword arguments: any order
#print(add_tax(1000))



print(format_money(1440))
print(format_money(1440, "USD"))
print(format_money(1440, decimals=0))
print(format_money(amount=99.5, currency="AED", decimals=1))

#print(format_money(currency="USD", 1440))