s = "aabbcccdddd"
max = 0
sec = 0
char = ""


for i  in range(len(s)):
    count = 0
    for j in range(len(s)):
        if(s[i] == s[j]):
            count = count +1




    if(count>max):
        sec = max
        max = count

for i  in range(len(s)):
    count = 0
    for j in range(len(s)):
        if(s[i] == s[j]):
            count = count +1


    if(count==sec):
        char = char+s[i]
        break
print(char)



#second method
# s = "aabbcccdddd"
# fr= 0
# max = 0
# sec = 0
# fr = {}


# for ele in s:
#     if (ele in fr):
#         fr[ele] +=1
#     else:
#         fr[ele]=1
        

# print(fr)