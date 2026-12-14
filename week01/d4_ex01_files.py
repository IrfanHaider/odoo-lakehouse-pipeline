from pathlib import Path


data_dir = Path(__file__).parent / "data"
data_dir.mkdir(parents=True, exist_ok=True)   # create folder; no error if it exists 
file_cities = data_dir/ "cities.txt"

print(file_cities.exists())
print(file_cities.name)
print(file_cities.suffix)

with open(file_cities,"w",encoding="utf-8") as g:
    g.write("Lahore\n")
    g.write("Karachi\n")
    g.write("Multan\n")

with open(file_cities,"a",encoding="utf-8") as g:
    g.write("Quetta\n")


countrow=0
with open(file_cities, encoding="utf-8") as h:
    for i, line_c in enumerate(h, start=1):
        print(f"{i}: {line_c.strip()}")
        countrow=i

print(f"Total lines: {countrow}")
