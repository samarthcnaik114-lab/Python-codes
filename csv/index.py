import csv

with open('sam.csv','w') as file:
    ans = csv.reader(file)

for ele in ans:
    print(ele)