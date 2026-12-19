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
