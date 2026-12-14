product = "glass"
code ="    abd    "
city1="    lahore     "
city="     rawalpindi cantt "
# to clean data speces from start and end can be remove with the function variable.strip() funcation as it woks like trim in
# oracle and .upper() function to convert the sting variable value in upper case  and .title() for absolute string value
print(product.upper())
print(code.strip().upper())

print(f"[{city1.strip().title()}]")
print (f"[{city.strip().title()}]")


