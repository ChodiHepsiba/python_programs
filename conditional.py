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


#ATM PROGRAM
# pin=1234
# Balance=10000
# enter_pin=int(input("enter your pin:"))
# if pin == enter_pin:
#     required_amount=int(input("enter required money:"))
#     if required_amount <= Balance:
#         print(" money is withdrawn ")
#     else:
#         print("insufficient balance")
# else:
#     print("invalid pin")

##for loops
#syntax: for variable in range(sequence)
     #statements
# for a in range(1,11):
#     print(a)
    
# for i in range(1,101):
#     print("hepsi")

##while loop
# i=1
# while i >=50:
#     print(i)
#     i=i+1

# i=1
# while i <= 10:
#     print(i)
#     i=i+1 # or i+=1

# i=1
# while i <=100:
#     print(i)
#     i+=1

##for loop
# for n in range(0,100,2):
#     print(n)

#jumping statements
# for a in range(1,10):
#     if a==5:
#      break
#     print(a)

# for a in range(1,10):
#     if a==5:
#      continue
#     print(a)

# for a in range(1,34):
#     if a==23:
#         break
#     print(a)

##pass
for i in range(1,11):
    pass