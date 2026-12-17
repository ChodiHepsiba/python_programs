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
price=float(input("enter the price of a product:"))
discount=float(input("enter the discount for the product:"))
discount_amount=(price*discount)/100
final_price=price-discount_amount
print("original price:",price)
print("discount price:",discount_amount)
print("final price after discount:",final_price)