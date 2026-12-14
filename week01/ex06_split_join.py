cities = "Lahore;Karachi;Islamabad;Peshawar;Quetta"
parts = cities.split(",")
materials = "Silicone,Glass,Aluminum,Plastic"
m_parts = materials.split(",")

# string variabel can be split in not multiple strings with split function distinguish by any word or special vharacter 
# like ","  "/" "%" parts = cities.split(",")
print(parts)
print(parts[0])
print(len(parts))

print(" / ".join(parts))

# diffirent strings can be joined with each other with join function passing varirable name as parameter
print(m_parts)
print(len(m_parts))
print(" | ".join(m_parts))