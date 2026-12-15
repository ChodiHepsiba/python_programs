#concatenation of diff data types to check valid or invalid
print(10+10)
print(10.5+10.5)
print("welcome " + "to " + "python")
print(10+10.5)
print(True+5)
print(False+5)
print(True+True)

# #invalid
# print(10+ "welcome")
# print(10.5 +"welcome")
# print(True + "Welcome")

#Swapping of Variables
x=10
y=12
x,y=y,x
print(x,y)

x=12
y=34
print("before Swapping:",x,y )
x,y=y,x
print("after Swapping:",x,y)

#redeclaration of variables(In python we can redeclare variables but not in other languages)
a=10
print(a)
a=199
print(a)

#deleting variables
# a=10
# print(a)
# del a # deletes the a variable
# print(a)

#input from user
num1=input("enter first number:")
num2=input("enter second number:")
print(num1+num2) # it will result 1020 by concatenating becuase python by default it treated as string format So we need to do type casting
print(int(num1)+int(num2))


#type casting
number1=int(input("enter fisrt number:"))
number2=int(input("enter second number:"))
print(number1+number2)





