s = "programming"
flag = True

for i in range(len(s)):
    flag = True
    for j in range(len(s)):
        if(s[i] == s[j] and i != j):
            flag = false
            break
            
            
         
            
    if flag == True:
        print(s[i])
        break

