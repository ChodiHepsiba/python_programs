#1.add functions
# def add(a,b):
#     return a+b
# print(add(1,2))
#function within in a function(nested function)
# def outer():
#     print("outer fucntion")
#     def inner():
#         print("inner function")
#     inner()   
# outer() 

# def func(): #fucntion definition
#     print("this is a function") # function bosy
# func() #function call
#passing parameters and arguements
# def func(a,b,c):
#     print("this is a function",a,b,c)
# func(1,2,3)

##orbitory argument(*)
# def func(*a):
#     print("this is a fucntion:",a)
# func(1,2,3)

#keyword arguments
def func(**a):
    print("this is a func",a)
func(a=1,b=2)