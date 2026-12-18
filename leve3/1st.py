s = "abcabcbb"

max = 0
count = 0

for i in range(len(s)):
    count = 0
    ans = ""
    for j in range(i,len(s)):
        if(s[j] not in ans):
            ans = ans +s[j]

        else:
            break

    if(len(ans)>max):
        max = len(ans)


print(max)


                    
        
