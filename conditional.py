#1.conditional statements
#if else
# marks=50
# if marks > 30:
#     print("pass")
# else:
#     print("fail")

#by using input funvtion
# marks=int(input("enter marks:"))
# if marks >=30:
#     print("pass")
# else:
#     print("fail")

##elif
marks=int(input("enter your marks:"))
if marks >=90 and marks <=100:
    print("S grade")
elif marks >=70 and marks <=80:
    print("A grade")
elif marks >= 60 and marks <= 70:
    print("B grade")
elif marks <= 50:
    print("fail")
else:
    print("Invalid")
