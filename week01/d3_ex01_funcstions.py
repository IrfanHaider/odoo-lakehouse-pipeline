def greet(name):
    message=f"Hello, {name}"
    return message


print(greet("Ali"))
print(greet("Sara"))


def clean_city(text):
    return text.strip().title()

print (clean_city("    lahore     "))
print (clean_city("rawalpindi cantt "))


def line_total(price,qty):
    return price*qty

print(line_total(480,3))


def format_pkr(amount):
   return f"PKR {amount:,.2f}"

print( format_pkr(line_total(480,3)))
         #   (f"Total with tax: {total:.2f}")
print( format_pkr(line_total(4500,1)))


def show_total(price, qty):
    print(price * qty)

result = show_total(480, 3)
print(result)