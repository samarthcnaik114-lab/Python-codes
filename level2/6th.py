a = [1,2,3,5,6,7]

for i in range(len(a)-1):
    if(a[i] != a[i+1]-1):
        print("missing num is:", a[i]+1)
