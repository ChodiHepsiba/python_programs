#1.indetation
a=50
if a>50:
    print("correct")
else:
    print("wrong")
#2
a=50
if a>=50:
    print("correct")
else:
    print("wrong")
#datatypes # integer
marks=65
print("******")
print("the totoal marks:",marks)
print(type(marks))
print("******")
#float datatype
salary,sgpa,height=9.4,8.3,5.3
print("the salary is:",salary)
print("the sgpa is:",sgpa)
print("the hegiht is:",height)
print(type(height))
#1.boolean
a=0
print(bool(a))
print(type(a))
#2.
b=1
print(bool(b))
#3.
c=True
print(c)
print(type(True))
# 4.
b=8+6j
print(b)
print(type(b))
print(b.real)
print(b.imag)
#5.defining and adding ,printing
i=2+3j
j=6+9j
k=i+j
print(k)
print(type(k))
print(k.real)
print(k.imag)
# #
a=2+8j
b=3+9j
c=a+b
print("c value is:",c)
print(c.real)
print(c.imag)
#1.nonetype
d=None
print(d)
print(type(d))
#taking values at runtime
age=input("enter the age:")
print(age)
print(type(age))
#2
name=input("enter the name:")
print(name)
print(type(name))
#type conversion
age=int(input("enter your age:"))
print(age)
print(type(age))