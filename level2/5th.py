a = [10, 20, 30, 40, 40, 30,50,60,80]
n  = list(set(a))
m = len(n)
max =float('-inf')
sec = 0
for i in range(m):
    if(n[i]>max):
        sec = max
        
        max = n[i]

    elif (n[i]>sec):
        sec = n[i]
        

print(max)
print(sec)