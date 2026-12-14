amount_text = "1,250.50"
#print(float(amount_text)) it will not convert into float with , in number fiels or float by considered it as string
amount_rmv = amount_text.replace(",","")
#print(amount_rmv)
amount = float(amount_rmv)
tax = (amount * 10)/100
total = amount + tax
print(f"Total with tax: {total:.2f}")


      #print(f"Invoice #{invoice_no} for {customer}: PKR {amount:,.2f}")