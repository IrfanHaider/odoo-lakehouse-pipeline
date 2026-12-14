note="Urgent delivery to Karachi"
desc = "Tempered GLASS sheet 8mm"
desc_lower = desc.lower() 

#print("Karachi" in note) # - Like in Oracle
#print("karachi" in note) # - Like is case sensitive
#print(note.find("Karachi")) # - position where it starts (like insrt)
#print(note.find("Lahore")) # - position where it starts (like insrt)
#print(len(note)) # - length of the string

#we can sear a complete sentance or a word in string by applying some modifcation procees with variable name .find function(search string)
print("glass" in desc_lower)
print(desc_lower.find("glass"))
print(len(desc_lower))