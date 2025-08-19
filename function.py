#position argument
# def sum(num1,num2):
#     return(num1+num2)
# print(sum(10,20))


#keyword argument
# def biodata(name,age):
#     print(f"name:{name}")
#     print(f"age:{age}")
# biodata(name="anju",age=20)   

#default
# def biodata(name="anju", age=20):
#     print(f"name:{name}")
#     print(f"age:{age}")
# biodata(name="athi")  
 


# def sum(num1,num2):
#     """add two numbers"""
#     return(num1+num2)
# print(sum.__doc__)

#lambda function
# a=lambda a,b:a+b
# print(a(10,20))

#map function
# num=[1,2,3,4,5,6,7,8]
# squared=map(lambda a:a*a,num)
# print(list(squared))

#filter function
# a=[1,2,3,4,5,6,7,8]
# even_num=filter(lambda n:n%2==0,a)
# print(list(even_num))

#reduce
# from functools import reduce
# num=[1,2,3,4,5,6,7,8]
# sum=reduce(lambda a,b:a+b,num)
# print(sum)

# def increment(n):
#     return lambda x:x+n
# increse=increment(5)
# print(increse(10))

# x=20#lobal variable
# def outer_function():
#     x=5#enclosing variable
#     def inner_function():
#         x=10#local variable
#         print(x)
#     inner_function()
# outer_function()                


