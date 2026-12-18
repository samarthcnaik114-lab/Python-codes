n = int(input("enter size:"))
a = []

for i in range(n):
    x = int(input())
    a.append(x)

max = a[0]
min = a[0]
for j in range(n):
    if(a[j]>max):
        max = a[j]

for j in range(n):
    if(a[j]<min):
        min = a[j]
    

    


print("max",max)
print("min",min)