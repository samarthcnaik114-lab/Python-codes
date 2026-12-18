
# def add(a,b):
#     print(a+b)



# def calculate(add):
    
#     add(5,6)54r



# calculate(add)
# sum = lambda n,m:n+m
# print(sum(4,6))

# greatest = lambda n,m,k:n if(n>m & n>k)  else(m if(m>k) else k)

# print(greatest(4,5,6))


# num = [1,2,3,4,5]
# bum = [4,5,6,7]
# print(tuple(map(lambda x,y:x-y num,bum)))


# num = (input(print("enter elements:").split()))
# print(num)
# print(num[0])

# si = lambda p,t,r:p*t*r/100
# print(si(1,2,3))

# average
# average = lambda a,b,c:(a+b+c)/3
# print(average(2,4,4))

# # lestdigiit of number
# last_digit = lambda num:num%10
# print(last_digit(123))

# first character of string

# first = lambda str:str[0]
# print(first("samarth"))


# area of rectangle
# area = lambda a,b:a*b
# print(area(2,3))


# grade of student

# grade = lambda m :"1st class" if(m>=60) else("2nd class" if(40<m<60) else "fail")

# print(grade(55))


# str = input(print("enter number:"))
# nums = list(str)
# print(nums)


# num = [5,2,1,6]

# print(list(map(lambda x:x*x*x, num)))

# ans = []

# for i in range(1,11):
#     ans.append(i**3)

# print(ans)

# list = ["samarth","naik"]
# print(len(list[0]))

# ans = []
# def last(i):
#     ans.append(list[i][-1])
# list = ["samarth","naik"]


# for i in range(len(list)):
#     last(i)

# print(ans)


# list1 = [1, 2, 3, 4]
# list2 = [2, 3, 4, 5]

# common = []

# for ele in list2:
#     common.append(ele)
# print(common)

# city = ["bengaluru","mysore",]
# ans =[]

# for ele in city:
#     ans.append(ele)
#     ans.append(len(ele))

# print(ans)
# for i in range(1,11):
#     if i%2 != 0 :
#         print(i*i)


# for i in range(1,16):
#     if i%3==0:
#         print(i**3,end="  ")

# a = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# n = len(a)

# for i in range(n):
#     for j in range(i+1, n):
#         a[i][j], a[j][i] = a[j][i], a[i][j]
        
# for row in a:
#     print(row)

# square = lambda a,b:a*b
# print(square(2,3))


# def ans(n):
#     return lambda am:am*n
# am = ans(2)
# print(am(3))

# lis = [1,2,3,4,5]

# result = map(lambda x:x*2,lis)

# print(list(result))

# def fn(n):

#     if n%2==0:
#         return n*2
#     else:
#         return n

# result = map(fn,[1,2,3,4,5,6])
# print(list(result))   
# 

# def even(n):
#     if n%2==0:
#         return n
     
# a = [1,2,3,4,5] 
# result = filter(even,a)
# print(list(result))

# def num(x):
#     if x>5:
#         return x
    
        

# ans = filter(num,[1,2,3,4,6,7,8,9,10])
# print(list(ans))


# ans = filter(lambda x:x>5,[4,3,5,6,7,8,9,10])
# print(list(ans))
from functools import reduce



# def add(x,y):
#     if x>y:
#         return x
#     else:
#         return y


# ans = reduce(add,[1,2,3,4,102])

# print(ans)


# ans = map(lambda x: x*x ,filter(lambda x:x%2==0,[1,2,3,4,5,6]))
# print(list(ans))



# ans = map(lambda x: 2*x,filter(lambda x: x%2 != 0, [1,2,3,4,5,6,7,8,9,10]))

# print(list(ans))


# ans = reduce(lambda x,y: x+y,map(lambda x:x*x,[1,2,3]))
# print(ans)

# def division(y): #outer function
#     def divide(x): #inner function
#         return x/y
#     return divide


# d1=division(2) #refers to divide
# d2=division(3) #refers to divide
# print(d1(20))
# print(d2(96))


# square = lambda n :n*n

# print (square(4))

# s = [1,2,3,4]


# result = reduce(lambda x,y: x+y , s)
# print(result)
# s = "samarth"

# m = s.strip()
# print(m.replace("samarth,"hi"))
# message = "  World!  "
# print(message.replace("World", "Python"))

# s = "samarth"
# print(s[6:])

# s = "samarth"
# m = list(s)

# n= []

# for i  in range(len(s)):
#     n.append(s[::-1])
    


# print(n)

# s = "samarth"

# s ="rahul"
# print(s)
import matplotlib.pyplot as plt
x = [1, 2, 3, 4, 5, 6, 7, 8]
y = [5, 8, 10, 20, 15, 16, 32, 28]
# 2. Scatter plot
plt.scatter(x, y, color='red', marker='o',
s=50)
# 3. Labels
plt.title('Simple Scatter Plot')
plt.xlabel('X Values')
plt.ylabel('Y Values')
plt.grid(True)
plt.show()


