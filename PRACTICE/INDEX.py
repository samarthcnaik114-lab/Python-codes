# Write a closure that remembers a number 10 and prints it when the inner function is called

# def sam ():
#     x = 10
#     def inner():
#         print(x)

#     return inner
# ans = sam()
# ans()

# Create a generator that produces numbers from 1 to 5 using yield.
# def sam():
#     yield 1
#     yield 2
#     yield 3 
#     yield  4   
#     yield 5

# for ele in sam():
#     print(ele)

# Create a decorator that prints "Start" before executing a function and "End" after executing it.



# def sam(fn):
#     def inner():
#         print("start")
#         fn()
#         print("end")
#     return inner
# @sam
# def ann():
#     print("nanau decoratorr bande")


# ann()





# Create a generator that produces squares of numbers from 1 to 4.
# def sq(n):
#     for i in range(1,n+1):
#         yield i*i

# for ele in sq(4):
#     print(ele)

# ans =(i*i for i in range(1,5))
# for ele in ans:
#     print(ele)

# Create a closure that takes a number a and returns an inner function that adds a to another number

# def sam(b):
#     def inner(a):
#         print(a+b)
#     return inner

# ans = sam(6)
# ans(4)

# Create a decorator that accepts any number of positional arguments and prints their sum.
# def sam (fn):
#     def inner(*arags,**kwargs):
#         print("calculating")
#         fn(*arags,**kwargs)
#     return inner
# @sam
# def add(a,b):
#     print(a+b)
# add(2,34,4)

# Create a generator that produces even numbers between 1 and 10
# def sam():
#     for ele in range(0,11,2):
#         yield ele

# for ele in sam():
#     print(ele)


# Create a closure that remembers a counter.

# Every time you call the inner function, it should increase the counter by 1.

# def sam():
#     x = 0
#     def inner():
#         nonlocal x
#         x = x+1
#         print(x)
#     return inner
# ans = sam()
# for i in range(4):
#     ans()




# Create a decorator that prints "Calculating" before executing a function.

# The original function should return the multiplication of two numbers

# def sam (fn):
#     def inner(m,n):
#         print("calculating")
#         fn(m,n)

#     return inner
# @sam
# def mult(a,b):
#     print(a*b)

# mult(6,7)

# Create a generator that produces the first 6 Fibonacci numbers
# def fibonacci():
#     a = 0
#     b = 1

#     for i in range(6):
#         yield a
#         a, b = b, a+b

# for i in fibonacci():
#     print(i)

# Create a decorator that remembers how many times a function is called.
        
# def sam (fn):
    
#     def inner():
#         fn()
#     return inner
# count  = 0
# @sam
# def ans():
#     global count
#     count = count+1

# ans()
# ans()
# print(count)

i

        











