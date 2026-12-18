s = "Python programming is very interesting"

m  =s.split()
n  = len(m)

# largest = ""
# for ele in m:

#     if(len(ele)>len(largest)):
#         largest = ele

# print(largest)

max = m[0]
for i in range(n):
    if(len(m[i])>len(max)):
        max = m[i]


print(max)


