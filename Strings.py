#creating and printing string
name="john"
print(name)

#approach 2
name1=str("welcome")
print(name1)

#identifying address of the string(if we give two same string it will return same address)
str1="welcome"
str2="welcome"
print(id(str1),id(str2))


#identifying the address of the string by giving different values
string1="dhanu"
string2="Hepsi"
print(id(string1),id(string2))

#operations on string
str="welcome "
print(str + " to python programming")
print(str * 3)

#slicing of string
str="welcome"
print(str[1:3])
print(str[:6])
print(str[4:])
print(str[1:-1])
print(str[2:3])

# order and char() functions
print(ord('A'))
print(chr(65))
print(ord('a'))
print(chr(98))

#string fucntions in python
print(len("hello"))
print(max("abe"))
print(min("dbf"))


# IN  AND NOT IN OPERATOR
s1="hello hepsiii"
print("hepsi" in s1)
print("hello" not in s1)

#string comparision(<,>,<=,>=,==,!=)
print("tim" == "toe")
print("hepsi" == "hepsi")
print("free" != "freedom")
print("arrow" > "aron")
print("hei" > "hello")


#iterating string using for loop
s="hello"
for i in s:
    print