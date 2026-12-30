#1.add functions
# def add(a,b):
#     return a+b
# print(add(1,2))
#function within in a function(nested function)
# def outer():
#     print("outer fucntion")
#     def inner():
#         print("inner function")
#     inner()   
# outer() 

# def func(): #fucntion definition
#     print("this is a function") # function bosy
# func() #function call
#passing parameters and arguements
# def func(a,b,c):
#     print("this is a function",a,b,c)
# func(1,2,3)

##orbitory argument(*)
# def func(*a):
#     print("this is a fucntion:",a)
# func(1,2,3)

#keyword arguments
# def func(**a):
#     print("this is a func",a)
# func(a=1,b=2)

# 1.Create a function msg() to print "SRET". Call the function 2 times.
# def msg():
#     print("sret")
# msg()
# msg()
#2.Using a for loop inside a function, print "SRET" 100 times.
# def msg():
#     for i in range(1,101):
#         print(i)
# msg()

##3.Create a function with parameters name and age. Print name and age. Call it with your name and age.
# def fucn(name,age):
#     print(name,age)
# fucn("hepsi",20)

##4.Create a function without parameters, but try to print name and age inside it. What happens?
# def func():
#     print("try without parameter")
# func("hepsi",23) # it will give error because there is no paramters

##5.Create a function sms(num1, num2) to print num1 and num2 like this: num1: 10 and num2: 20.
# def sms(number1,number2):
#     print("number 1 is :",number1)
#     print("number 2 is :",number2)
# sms(10,20)


##
# def calculate_total(*marks):
#     return sum(marks)

# def student_details(name, roll_no, max_marks=100, Python=0, Java=0, SQL=0, **kwargs):
#     print("Student Name:", name)
#     print("Roll Number:", roll_no)

#     print("\nSubject Details:")
#     print("Python:", Python)
#     print("Java:", Java)
#     print("SQL:", SQL)

#     total = calculate_total(Python, Java, SQL)

#     print("\nTotal Marks:", total)
#     print("Maximum Marks:", max_marks)

#     print("\nAdditional Details:")
#     for key, value in kwargs.items():
#         print(key.capitalize() + ":", value)

# # Positional, Keyword, and **kwargs arguments
# student_details(
#     "Ravi", 101,
#     Python=90, Java=85, SQL=80,
#     college="ABC College",
#     city="Hyderabad",
#     course="B.Tech"
# )

# print(print())

# a=10
# def fun3():
#     print(a)
# fun3()
# print(a)
# def fun4():
#     global a
#     a=20
#     print(a)
# fun4()
# print(a)#it will access the global variable

# def fun2():
#     global address
#     address = "tirupati"
#     print(address)
# fun2()
# print(address)

b=30
def add(a,d):
    print(a+b)
def sub(e,f):
    print(e-f)