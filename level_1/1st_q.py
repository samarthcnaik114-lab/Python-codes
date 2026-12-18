n  =input(print("enter num:"))
m = int(n)
size = len(n)
sum = 0
for i in range(size):
    sum = sum + m%10
    m = m//10

print(sum)


