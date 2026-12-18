lst = [2, 7, 11, 15, 3, 6]
target = 9

for i in range(len(lst)):
    for j in range(i+1,len(lst)):
        if(i != j):
            if(lst[i]+lst[j] == 9):
                print("(",lst[i],",",lst[j],")")