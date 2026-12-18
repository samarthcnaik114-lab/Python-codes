a = (input("enter list elements:")).split()
k = int(input("enter the num to rotated by:"))
m = a[0:len(a)-k:1]
n = a[len(a)-k:len(a):1]
ans = n + m
print(ans)