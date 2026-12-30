# import sample ## sample is the module for file name 
# print(sample.b)
# print(sample.age)# without return
# sample.add(40,10)
# sample.sub(30,20)

#by keeping return in first module
# import sample 
# print(sample.b)
# print(sample.age)
# print(sample.add(40,10))# if we use return statement then we use print
# print(sample.sub(30,20))

# module alias
# import sample as sam
# print(sam.height)
# print(sam.age)
# print(sam.b)
# print(sam.add(23,45))
# print(sam.sub(34,52))


#by using from--we dont use sample.height(we directly access)
# from sample import *
# print(height)
# print(age)
# print(b)
# print(add(23,45))
# print(sub(34,52))

#importing members
##accessing particular 
# from sample import b
# print(b)

##if we want to access two varabes
# from sample import b,age
# print(b)
# print(age)

##accesing varaibles and functions
# from sample import age,b,add,sub
# print(b)
# print(age)
# print(add(12,34))
# print(sub(23,5))

##changing variable or functions names(alias for members)
# from sample import age as a,b,add as ad,sub as su
# print(a)
# print(b)
# print(ad(23,4))
# print(su(234,435))