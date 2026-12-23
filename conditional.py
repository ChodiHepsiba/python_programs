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
# marks=int(input("enter your marks:"))
# if marks >=90 and marks <=100:
#     print("S grade")
# elif marks >=70 and marks <=80:
#     print("A grade")
# elif marks >= 60 and marks <= 70:
#     print("B grade")
# elif marks <= 50:
#     print("fail")
# else:
#     print("Invalid")

# marks=int(input("Enter your marks"))
# if marks>=90 and marks<=100:
#     print("GRADE S")
# elif marks>79 and marks<=89:
#     print(GRAED)

#ATM PROGRAM
pin=1234
Balance=10000
enter_pin=int(input("enter your pin:"))
if pin == enter_pin:
    required_amount=int(input("enter required money:"))
    if required_amount <= Balance:
        print(" money is withdrawn ")
    else:
        print("insufficient balance")
else:
    print("invalid pin")



    
