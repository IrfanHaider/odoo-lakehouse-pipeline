text =     "PO-2025"
position = "0123456"
negatve = "-7-6-5-4-3-2-1"
inv= "INV-2026-001045"

# from a string value we can check the value of a word like in strin or arrays.
# it start with 0 in left side and -1 from right side AND from left side second array value will no included 
print(text)

print(text[0:3]) # here it will get the 3 numbers start from 0 array value in text[0=P,1=O,2=-] but  2=- will not be included
      
print(text[3:])

print(text[-4:])

print(inv[4:8])

print(inv[9:])

print(inv[-3:])