# #concatenation 
first_variable=input("Enter the first variable: ")
second_variable=input("Enter the second variable: ")
result=first_variable+second_variable
print("the result is:",result)
#adding by using int
first_variable=int(input("Enter the first variable: "))
second_variable=int(input("Enter the second variable: "))
result=first_variable+second_variable
print("the result is:",result)

#taking one varialbe and defining with 2 datatypes(conversion int to float)
a=int(input("The integer value is:"))
print(a)
print(type(a))
b=float(a)
print(b)
print(type(b))

# #coversion int to str
a=int(input("enter a number:"))
print("the integer value is:",a)
print(type(a))
b=str(a)
print("the string is:",b)
print(type(b))

#conversion of float to int
x=float(input("enter the float value:"))
print("the float value is:",x)
print(type(x))
y=int(x)
print("the int value is:",y)
print(type(y))

#string data type
a="""python 
   is
   programming language"""
print(a)

s=" python programming  "
print(s)
print(type(s))
s1=s.replace("python","java") # replace
print(s1)
print(id(s))
print(id(s1)) # memory location
s2=s1.upper() #  entire sentence upper case
print(s2)
print(s1.title()) # title- each word caps
print(s1.lstrip()) # lstrip removes left side extra spaces
print(s1.rstrip()) # rstrip removes right side extra spaces
print(s1.strip())  # strip removes both side spaces

#string indexing
string="Chodi Hepsiba"
print(string)
print("the string at 2nd place:",string[2])
print(string[6]) # forward indexing
print(string[-3]) # backward indexing
print(string[0:6]) #  string slicing