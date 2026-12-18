num = input(print("enter num"))

rev = ""
for i in num:
    rev = i +rev


if(rev  == num):
    print("its a palindrome")


else:
    print("not a palindrome")    