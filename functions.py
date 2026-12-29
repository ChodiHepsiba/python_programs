#1.add functions
# def add(a,b):
#     return a+b
# print(add(1,2))
#function within in a function(nested function)
def outer():
    print("outer fucntion")
    def inner():
        print("inner function")
    inner()   
outer() 