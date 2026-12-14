date_text = "2026/11/23"
code = "sil-100-clr"

# we can replace values in string with variable.replace(to_be_change,with_change) and we can chain the function also 
print(date_text.replace("/", "-"))
print(code.upper().replace("-", "_"))
#print(date_text.replace("/", ""))