# 50 Python interview coding questions
# 1. Number-based programs
#1.Write a program to check whether a number is even or odd.
# number=int(input("enter a number:"))
# if number % 2 ==0:
#     print("even")
# else:
#     print("odd")
##2.Find the largest of two numbers
# a=int(input("enter first number"))
# b=int(input("enter second number"))
# if a >b:
#     print("a is greater")
# else:
#     print("b is greater")

##3.Find the largest of three numbers.
# a=int(input("enter number 1:"))
# b=int(input("enter number 2:"))
# c=int(input("enter number 3:"))
# if a>b and a >c:
#     print("A is greater")
# elif b>a and b >c:
#     print("b is greater")
# else:
#     print("c is greater")

##4.Check whether a number is positive, negative, or zero.
# a=int(input("enter a number:"))
# if a >0:
#     print("positive")
# elif a<0:
#     print("negative")
# else:
#     print("zero")

##5.Write a program to check whether a year is a leap year.
# year = int(input("Enter year: "))
# if year % 400 == 0:
#     print(year, "is a leap year")
# elif year % 100 == 0:
#     print(year, "is not a leap year")
# elif year % 4 == 0:
#     print(year, "is a leap year")
# else:
#     print(year, "is not a leap year")

##6.Find the sum of digits of a number.
# number=int(input("enter a number:"))
# sum=0
# while number>0:
#     digit=number % 10
#     sum=sum+digit
#     number=number //10
# print("the sum for given number is:",sum)

##Write a Python program to find the power of a number using recursion.
# def power(base, exponent):
#     if exponent == 0:
#         return 1
#     return base * power(base, exponent - 1)
# print(power(2, 5))

# Write a Python program to check whether two lists contain the same elements, regardless of order.
# list1 = [1, 2, 3, 4, 2]
# list2 = [4, 2, 3, 2, 1]
# if sorted(list1) == sorted(list2):
#     print("Lists contain the same elements")
# else:
#     print("Lists are different")

# Write a Python program to find the intersection of two intervals.
interval1 = [5, 12]
interval2 = [8, 15]
start = max(interval1[0], interval2[0])
end = min(interval1[1], interval2[1])
if start <= end:
    print("Intersection:", [start, end])
else:
    print("No intersection")