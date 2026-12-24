# # 1.printing hello world
# print("Hello World")

# #2.Write a program to print your name, age and college name.
# name,age,college_name="hepsi",21,"sreereama"
# print("name is:",name,"age is:",age,"college name is:",college_name)

# #3.Write a program to store two numbers in variables and print them.
# a=23
# b=45
# print(a,b)

# #4.Write a program to add two numbers.
# num1=input("enter the first number:")
# num2=input("enter the second number:")
# print("the sum of two number is:",int(num1)+int(num2))

# #Write a program to subtract two numbers.
# a=23
# b=35
# print("the subtraction of two numbers are:",a-b)

#Write a program to multiply two numbers.
# c=32
# d=2
# print("the multiplication of two numbers are:",c*d)

#7.Write a program to divide two numbers.
# c=32
# d=2
# print("the multiplication of two numbers are:",c/d)

#8.Write a program to find the remainder when one number is divided by another.
# num1=int(input("enter the first number:"))
# num2=int(input("enter the second number:"))
# remainder = num1 % num2
# print("the remainder is:",remainder)

# #9.Calculate square of a number
# num=int(input("enter the number:"))
# square=num**2
# print("Sqaure is:",square)

# #10.calculate the cube of a number
# num=int(input("enter the number:"))
# cube=num**3
# print("cube value is:",cube)

# #11.area of a rectangle
# length=float(input("enter the length :"))
# breadth=float(input("enter the breadth:"))
# area=length*breadth
# print("area of the rectangle is:",area)

# #12.area of the circle
# radius=float(input("enter the radius:"))
# area=3.14 *radius**2 #pie * r**2
# print("the area of the circle is:",area)

# #13.area of a triangle
# base = float(input("Enter base: "))
# height = float(input("Enter height: "))
# area = 0.5 * base * height
# print("Area of triangle:", area)

# #14.celsius fahrenheit
# celsius = float(input("Enter temperature in Celsius: "))
# fahrenheit = (celsius * 9/5) + 32
# print("Temperature in Fahrenheit:", fahrenheit)

# #15. Swap two numbers
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# # Swap the values using a temporary variable
# temp = a
# a = b
# b = temp
# print("After swapping:")
# print("First number:", a)
# print("Second number:", b)

# #Level 2 – Operators and Expressions (16–25)
# #16.Write a program to calculate the average of three numbers.
# num1=int(input("enter the first number:"))
# num2=int(input("enter the second number:"))
# num3=int(input("enter the third numbers:"))
# average=(num1+num2+num3 )/3
# print("the average of the given three numbers are:",average)

# #17.Total and percentage of five subjects
# sub1=float(input("enter the subject 1 marks:"))
# sub2=float(input("enter the subject 2 marks:"))
# sub3=float(input("enter the subject 3 marks:"))
# sub4=float(input("enter the subject 4 marks:"))
# sub5=float(input("enter the subject 5 marks:"))
# total_marks=sub1+sub2+sub3+sub4+sub5
# percentage=(total_marks / 500) *100
# print("total marks of a student is:",total_marks)
# print("The percentage of a student is:",percentage)

##18.Convert days into years, weeks and days
# days = int(input("Enter total days: "))
# years = days // 365
# remaining_days = days % 365
# weeks = remaining_days // 7
# remaining_days = remaining_days % 7
# print("Years:", years)
# print("Weeks:", weeks)
# print("Days:", remaining_days)

# #19.convert minutes into hours and minutes
# minutes=int(input("enter total minutes:"))
# hours= minutes// 60
# remaining_minutes=minutes % 60
# print("hours:",hours)
# print("remaining minutes:",remaining_minutes)

# #20.calculate simple interest
# principal=float(input("enter the principal amount:"))
# rate=float(input("enter the rate of interest:"))
# time=float(input("enter the time in years:"))
# simple_interest=(principal*rate*time) / 100
# print("simple interest is:",simple_interest)

##21. calculating compund interest
# principal = float(input("Enter principal amount: "))
# rate = float(input("Enter rate of interest: "))
# time = float(input("Enter time in years: "))
# amount = principal * (1 + rate / 100) ** time
# compound_interest = amount - principal
# print("Total Amount:", amount)
# print("Compound Interest:", compound_interest)

#22.finding the square root of a number
# num=float(input("enter the number:"))
# square_root=num ** 0.5
# print("the square root of a number is:",square_root)

##23.Check whether two numbers are equal
# num1=int(input("enter the number1:"))
# num2=int(input("enter the number2:"))
# if num1 == num2 :
#     print("the both numbers are equal")
# else:
#     print("the both numbers are different")

##24.Check whether a number is between 10 and 50
# number=int(input("enter any number:"))
# if number>=10 and number<=50:
#     print("the number is between 10 and 50")
# else:
#     print("the number is not present in between 10 and 50")

##25.Calculate final price after discount
# price=float(input("enter the price of a product:"))
# discount=float(input("enter the discount for the product:"))
# discount_amount=(price*discount)/100
# final_price=price-discount_amount
# print("original price:",price)
# print("discount price:",discount_amount)
# print("final price after discount:",final_price)

##26.Check whether a number is positive, negative or zero
# number=int(input("enter the number:"))
# if number > 1 :
#     print("number is positive:",number)
# elif number < 0:
#     print("number is negative:",number)
# else:
#     print("number is zero")

##27.Check whether a number is even or odd.
# num=23
# if num % 2 == 0:
#     print("the given number is positive:",num)
# else:
#     print("this is a odd number",num)

##28.Find the largest of two numbers.
# first_number=int(input("enter the fist number:"))
# second_number=int(input("enter the s3econd number:"))
# if first_number > second_number:
#     print("first number is greater")
# else:
#     print("second number is greater")

##29.29. Find the largest of three numbers.
# a=int(input("enter the first number"))
# b=int(input("enter the second number"))
# c=int(input("enter the third number"))
# if a > b & a>c:
#     print("a is greater")
# elif b > c & b> a:
#     print("b is greater")
# else:
#     print("c is greater")

##30.Find the smallest of three numbers.
# a=int(input("enter the first number: "))
# b=int(input("enter the second number: "))
# c=int(input("enter the third number: "))
# if a < b and a < c:
#     print("a is smallest")
# elif b < a and b < c:
#     print("b is smallest")
# else:
#     print("c is smallest")

##31.31. Check whether a person is eligible to vote.
# age=int(input("enter the age:"))
# if age>=18 :
#     print("eligible")
# else :
#     print("not eligible")

#32.Check whether a person is eligible for a driving license (age 18 or above).
# person_age=int(input("enter the age of a person:"))
# if person_age>=18:
#     print("eligible ")
# else:
#     print("not eligible")

##33.Check whether a year is a leap year.
# year = int(input("enter the year: "))
# if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#     print(year, "is a leap year")
# else:
#     print(year, "is not a leap year")

##34.Check whether a number is divisible by 5.
# num=int(input("enter the number:"))
# if num % 5 ==0:
#     print("divisible by 5")
# else:
#     print("not divisible by 5")

##35.Check whether a number is divisible by both 5 and 11.
# num=int(input("enter the number:"))
# if num % 5 ==0 & num % 11 ==0:
#     print("number is divisible by both 5 and 11")
# else:
#     print("not divisible")

##36.Check whether a character is a vowel or consonant
# char=input("enter the character:")
# if char in "aeiouAEIOU":
#     print("vowel")
# else:
#     print("consonant")

##37.Check whether an entered character is an alphabet, digit or special character
# char=input("enter the character:")
# if char.isalpha():
#     print("it is a alphabet")
# elif char.isdigit():
#     print("it is a digit")
# else:
#     print("it is a spcl caharcter")

##38.Check whether a student passed or failed (pass mark: 35).
# marks=float(input("enter the marks:"))
# if marks > 35:
#     print("student is pass")
# else:
#     print("student failed")

##39.39. Calculate a student's grade based on percentage:
# - 90 and above – A
# - 80–89 – B
# - 70–79 – C
# - 60–69 – D
# - Below 60 – Fail
# grade=int(input("enter the grade:"))
# if grade > 90:
#     print("grade is A")
# elif grade >=80 and grade <=89:
#     print("grade is B")
# elif grade >=70 and grade <=79:
#     print("grade is C")
# elif grade >=60 and grade <=69:
#     print("grade is D")
# else:
#     print("student is failed")

##40.Create a simple calculator using +, -, *, /.
# a = float(input("enter first number: "))
# b = float(input("enter second number: "))
# op = input("enter operator (+, -, *, /): ")
# if op == "+":
#     print("result is:", a + b)
# elif op == "-":
#     print("result is:", a - b)
# elif op == "*":
#     print("result is:", a * b)
# elif op == "/":
#     print("result is:", a / b)
# else:
#     print("invalid operator")

##41. Check whether three sides form a valid triangle
# a = int(input("Enter first side: "))
# b = int(input("Enter second side: "))
# c = int(input("Enter third side: "))
# if a + b > c and a + c > b and b + c > a:
#     print("Valid Triangle")
# else:
#     print("Invalid Triangle")

##.42. Identify the type of triangle
# a=int(input("enter first side:"))
# b=int(input("enter second side:"))
# c=int(input("enter third side:"))
# if a+b> c and b+c > a and a+c >b: #valid triangle
#     print("valid triangle")
#     if a==b and a==c and b==c: #equilateral
#         print("equilateral triangle")
#     elif a==b or b==c or a==c:
#         print("isoceles triangle")
#     else:
#         print("scelene triangle")
# else:
#     print("invalid triangle")
#43.Check whether a number is two-digit, three-digit or other
# num = int(input("Enter a number: "))
# num = abs(num)
# if num >= 10 and num <= 99:
#     print("Two digit number")
# elif num >= 100 and num <= 999:
#     print("Three digit number")
# else:
#     print("Other number")
##44.Electricity bill calculator
# units = int(input("Enter electricity units: "))
# if units < 0:
#     print("Invalid units")
# elif units <= 100:
#     bill = units * 2
#     print("Electricity Bill:", bill)
# elif units <= 200:
#     bill = (100 * 2) + (units - 100) * 3
#     print("Electricity Bill:", bill)
# else:
#     bill = (100 * 2) + (100 * 3) + (units - 200) * 5
#     print("Electricity Bill:", bill)
# ##45.logn program
# username = input("Enter username: ")
# password = input("Enter password: ")
# correct_username = "hepsi"
# correct_password = "12345"
# if username == correct_username:
#     if password == correct_password:
#         print("Login Successful")
#     else:
#         print("Incorrect Password")
# else:
#     print("Incorrect Username")
##level4-FOR LOOP (46-60)
##46.Print numbers from 1 to 10.
# for i in range(1,11):
#     print(i)
# n=int(input("enter the number:"))
# for n in range(n):
#     print(n)
##47.Print numbers from 1 to 100.
# for i in range(1,101):
#     print(i,end =", ")
##48.48. Print numbers from 100 to 1 in reverse order.
# for i in range(100,1,-1):
#     print(i,end=" ,")

##49.Print all even numbers from 1 to 100.
# for i in range(2,102,2):
#     print(i,end=",")

##50.Print all odd numbers from 1 to 100
# for i in range(1,100,2):
#     print(i) 
##51.Print the multiplication table of a given number.
# number=int(input("enter the number:"))
# for i in range(1,11):
#     print(number,"*",i,"=",number*i)

##52.sum of 1 to 100 number
# n=int(input("enter the number:"))
# sum=0
# for i in range(1,n+1):
#     sum=sum+i
# print(sum)

##53.sum of even numbers
# n=100
# sum=0
# for i in range(1,n+1):
#     if n%2==0:
#         sum=sum+i
# print(sum)

##54.sum off odd numbers
# n=int(input("enter the number:"))
# sum=0
# for i in range(1,n+1):
#     if i % 2 !=0:
#         sum=sum+i
# print(sum)
##55.factorial of a given numbr
# n = int(input("Enter a number: "))
# fact = 1
# for i in range(1, n + 1):
#     fact = fact * i
# print("Factorial:", fact)

##56.Count how many numbers between 1 and N are divisible by 3
# n=int(input("enter the number"))
# store=0
# for i in range(1,n+1):
#     if i % 3==0:
#         store=store+1
# print("count",store)

##58. Print the squares of numbers from 1 to N.
# n=5
# for i in range(1,n+1):
#     square=n**2
# print(square)

# n = int(input("Enter a number: "))
# for i in range(1, n + 1):
#     print(i, "square =", i * i)

##59. Print the cubes of numbers from 1 to N
# n=6
# for i in range(1,n+1):
#     print(i,"cube =",i*i*i)
##60. Find the product of numbers from 1 to N.
# n=4
# product=1
# for i in range(1,n+1):
#     product=product*i
# print(product)

##while loop
##61.Print numbers from 1 to 10 using a while loop.
# i=1
# while i <=10:
#     print(i)
#     i=i+1
##62. Print numbers from 10 to 1 in reverse order
# i=10
# while i>=1:
#     print(i)
#     i=i-1
##63. Find the sum of numbers from 1 to N using a while loop
# n=int(input("enter the number:"))
# i=1
# sum=0
# while i <=n:
#     sum=sum+i
#     i=i+1
# print(sum)

##64.number of digits in number
# n=int(input("enter the number:"))
# i=1
# count=0
# while n >0:
#     n=n//10
#     count=count+1
# print(count)

##65.find the sum of digits in a number
# number=int(input("enter the number:"))
# sum=0
# while number >0:
#     digits=number % 10
#     sum=sum+digits
#     number=number // 10
# print("sum of digits of a number is:",sum)

##66. Find the product of digits of a given number
# n=int(input("enter the number:"))
# product=1
# while n > 0:
#     digit= n % 10
#     product=product*digit
#     n=n//10
# print("product of digits of a given number is:",product)

##67.reverse a number
# n=int(input("enter a number:"))
# reverse=0
# while n >0:
#     digit=n%10
#     reverse=reverse *10 +digit
#     n=n//10
# print("reversed a number:",reverse)

##68.Check whether a number is a palindrome
# n=int(input("enter a number:"))
# reverse=0
# original=n
# while n>0:
#     digit=n%10
#     reverse=reverse*10+digit
#     n=n//10
# if reverse == original:
#     print("given number is palindrome")
# else:
#     print("not palindrome")
##69.armstrong
# n = int(input("Enter a number: "))
# original = n
# total = 0
# power = len(str(n))
# while n > 0:
#     digit = n % 10
#     total = total + digit ** power
#     n = n // 10
# if original == total:
#     print("Armstrong number")
# else:
#     print("Not an Armstrong number")
#70.asking a user to enter a number until they enter zero number 
# while True:
#     n = int(input("Enter a number: "))
#     if n == 0:
#         print("Program stopped")
#         break
#     print("You entered:", n)

##71-80
##71. Check whether a number is even or odd using a while loop
number=int(input("enter a number:"))
# while number>0:
#     if number % 2 ==0:
#         print("even")
#     else:
#         print("odd")
#     break

##72. Print all even numbers from 1 to N using a while loop
n=int(input("enter a number:"))
while n>0:
    