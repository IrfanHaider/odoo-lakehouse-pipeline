name="Ali"
qty = 3
customer="Harris Silicone"
invoice_no=1045
amount=125000.5
is_paid=False
employee = "Syed Irfan"
salary = 370000
bank = "Askari"
month='december'

#print(f"") show the string along with the variable values and text we need to show and variable values in {}


print(f"{name} orderd {qty} Units")
print(f"Invoice #{invoice_no} for {customer}: PKR {amount:,.2f}") # {variable: actions on number variable like currecny format and 2 decimal} 
print(f"When {employee} gets its salary Pkr{salary:,} month of {month} in then bank {bank}")  


