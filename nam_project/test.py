import csv

hoc_sinh = 0
nhap = input("nhap so luong hoc sinh hom nay: ")
hoc_sinh = nhap
print(f"so luong hoc sinh hom nay la: {hoc_sinh}")

 
with open ('hoc_sinh.csv' , mode = 'r') as file:
    csvFile = csv.reader(file)
    for lines in csvFile:
        print(lines)
