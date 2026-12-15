#1. check even or odd
num = int(input("enter the number:"))
if num % 2 ==0:
    print(num, "is even")
else:
    print(num,"is odd")


#2.print numbers 1 to 10
print("numbers 1 to 10:")
for i in range(1,11):
    print(i,end =" ")

#3.find largest among three
a=12
b=32
c=45
if a>b and a>c:
    print(" a is greater ")
elif b>a and b>c:
    print("b is greater")
else:
    print("c is greater")

#4.print table of 5
print("priting 5 table")
for i in range (1,11):
    print("5 x " , i ,"=" ,5*i)

#counting vowels in a name
name="Hepsiba"
count=0
for letter in name:
    if letter in "aeiouAEIOU":
        count +=1
print("Vowels in", name,"=",count)