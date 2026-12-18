lst = [2, 2, 1, 2, 3, 2, 2]
max = 0


for i in range(len(lst)):
    count = 0
    for j in range(len(lst)):
        if(lst[i]==lst[j]):
            count = count +1



    if(count>max):
        max = count

for i in range(len(lst)):
    count = 0
    for j in range(len(lst)):
        if(lst[i]==lst[j]):
            count = count +1
                   
    if(count == max):
        print(lst[i])
        break       