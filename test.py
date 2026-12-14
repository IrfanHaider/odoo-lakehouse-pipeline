# import pandas as pd

# students={
# "Name":["irfan","Hiader","Ali","abdulrehman","hassan"],
# "Age":[19,20,22,19,21],
# "Math":[85,72,98,65,78],
# "Science":[88,75,88,70,82],
# "English":[78,88,85,72,70]
# }
# df =pd.DataFrame(students)

# df_filtered=df[df['Math']>76]
# drop = df.drop(columns='Age')

# print(drop)
# print(df_filtered)


# numbers = [1,2,2,3]
# numbers.remove(2)
# print(numbers)





# import csv
# from pathlib import Path


# file = Path(__file__).parent / "data" / "out_file.csv"
# rows = [{"city": "Lahore", "qty": 3}, {"city": "Multan", "qty": 5}]

# field_names = ["city","qty"]
# with open(file,"w",encoding="utf-8",newline="") as f:
#     writer = csv.DictWriter(f,fieldnames=field_names,delimiter="\t")
#     writer.writeheader()
#     writer.writerows(rows)

# with open(file,"r",encoding="utf-8",newline="") as f:
#     reader = csv.DictReader(f,delimiter="\t")
#     for line in reader:
#         print(line)


# a = [1,2,3,4]
# b= a[1:3]
# b.append(5)
# print(a,b)

# text = "two"
# try:
#     qty = int(text)                 # code that might fail
#     print("Converted:", qty)
# except ValueError as e:             # runs only if that error happens
#     print("Could not convert:", e)  # e holds Python's error message
# print("Program continues")

