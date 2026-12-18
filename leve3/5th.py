lst = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
max = lst[0]

for i  in range(len(lst)):
    total = 0

    for j in range(i,len(lst)):
        total = total + lst[j]




    if(total>max):
        max = total 


print(max)
