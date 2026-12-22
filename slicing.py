# #slicing-we use slicing to get a part of data
# word="python"
# print("the word is:",word)
# print(word[1])
# print(word[0:4])
# print(word[1:4])
# print(word[3:5])
# print(word[-3])
# print(word[:]) # it will give full string
# print(word[:-1])# it will remove last letter
# print(word[:-2])

# #repetition  & concatenation 
# print("printing repetition and concatenation of a word ")
# str="welcome"
# print(str + "to my home")
# print(str * 3)
# print(str[1:-1])
# #string functions
# print(len(str),"it is the length of welcome")
# print(max(str),"the highest ASCII value of welcome")
# print(min(str),"the lowest ASCII value of welcome")

# #list
# #to print empty list
# d=[]
# print(d)
# print(type(d))

# #collection of diff datatypes
# d=[20,3.4,"hepsi",True,None,9+4j]
# print(d)
# d[1]=7.8# indexing will remove the existing value and then replace that
# print("list after modification:",d)
# d.insert(2,30) #inserting a value in existing list-(insert will move the positions without removing the exisiting place of a value in a list)
# print("after inserting a value ", d)
# d.insert(3,"chodi")
# print("after adding a string by insert method:",d)


# # nothing=23,34,54
# # print(nothing)
# # print(type(nothing))--returns tuple

# d2=[23,45,653,231,23]
# print(d2,"this is before append")
# d2.append(21) #append to add a element to a existing list
# print(d2,"this is after append")
# d2.extend([37,15,"hepsi"]) # used to add multiple elements at a time
# print("this is before extend:",d2)
# print(d2," : this is after extend")
# d2.append([23,"sailu","dhanu"])#if we give multiple elements it will return the list inside another list
# print("this is to check multiple elements by using append:", d2)

# #tuple
# t=(10)
# print(t)
# print(type(t)) #it will return int type

# #to return as tuple need to put ,
# t1=(34,)
# print(t1)
# print(type(t1))

# #set
# s={}
# print(s)
# print(type(s))

# s1=set()
# print(s1)
# print(type(s1))

# s2={2,3,1,1,4,"hi","hi","hello"}
# print(s2)# it will return the values by remvoing duplicates

# s3={23,45,21,21,"hepsi","elsie"}
# s4={34,65,"mary","hepsi"}
# print("union of sets:",s3|s4)# union returns all the unique elements from both sets
# print("intersection of sets:",s3 & s4) # intersection returns only the common elements from both the sets
# print("difference of sets:", s3-s4) #difference retruns elements present in the 1st set and but not present in the second set


# s5={"hepsi","apple","dhanu","potato","liki","beans"}
# print(s5)

# #dictionary
# student_details={
#     "Name" : "Hepsi" ,
#     "Age"  : 21 ,
#     "Roll number" : 3015,
#     "city" : "Tirupati"
# }
# print("this is a dictionary:",student_details)
# student_details["Height"] =5.6 # it will add as a new key and value because it is not existed in dict
# print("after adding height:",student_details)
# student_details["Name"]="chodi Hepsiba" # it will replace with exisiting value
# print("After changing the name:",student_details)
# print(student_details["Name"]) #it will retrive the particular key
# #deleting particular key
# del student_details["city"]
# print("after deleting a value in dict:",student_details)
# #length of the dict
# print("this is length of the dictionary:",len(student_details))

# # A program by using all datatypes-string,list,tuple,set,dict
# #string
# name="chodi Hepsiba"
# print(name," : this is a string")
# print(type(name))
# print(name.upper())
# print(" after uppercase",name)
# name1=name.replace("chodi Hepsiba", "chodi Sailu")
# print("after replacing:",name1)
# #list
# data=["apple","mango",23,"hyderabad",45.3]
# print(data)
# print(type(data))
# data.insert(1,23)
# print("after inserting : ",data)
# data.append(23)
# print("after adding a value:",data)
# data.extend([23,45,"Hepsi"])
# print("after extend:",data)
# data[1]="Elsie"
# print(data,"this is after adding ")
# #tuple
# data1=(23,"hepsibaa","dog",23,67,8+4j,)
# print(data1)
# print(type(data1))
# #set
# set1={23,45,"sailu"}
# set2={23,343,76.,"Hepsi"}
# print(set1,"this is set1")
# print(set2,"this is set 2")
# print("union",set1|set2)
# print("intersection:",set1&set2)
# print("difference:",set1-set2)

#OPERATORS
#arthimetic operators
# a=16
# b=3
# print("the addition of two numbers:",a+b)
# print("subtraction of two numbers:",a-b)
# print("multiplication of two numbers:",a*b)
# print("division of two numbers:",a/b)
# print("floor division :",a//b)
# print("remainder:",a%b)


# a=10
# b=5
# print("the dividsion of :",a/b)
# print("the floor division :",a//b)
# print("the remainder:", a%b)

# c=14
# d=7
# print("the division of d and d:",c/d)
# print("the floor division of c and d:",c//d)
# print("the remainder of c and d:",c%d)

#comparision operators
# a=23
# b=32
# c=a==b
# print("the comparision for to given variables:",c)

# c=24
# d=23
# e=c>d
# print("the comprasion of two variables by using greater than symbol:",e)

# c=22
# d=23
# e=c<d
# print("the comprasion of two variables by using lessthan symbol:",e)

# c=23
# d=23
# e=c >= d
# print("the comprasion of two variables by using greater than or equal to symbol:",e)

# c=24
# d=23
# e=c<=d
# print("the comprasion of two variables by using lessthansymbol:",e)

# c=22
# d=23
# e= c!= d
# print("checking two varibales same or not symbol:",e)

# c=22
# d=22
# e=c==d
# print("the comprasion of two variables by using comparision operator:",e)


##assignment operators
# a=10
# print("a =",a)

# a += 5
# print("a +=",a)

# a -= 3
# print("a -=",a)

# a *= 2
# print("the multiplication of a value after a -= value is:",a)

# a /= 4
# print("the division of the value after multiplication:",a)

# a //= 3
# print("floor division:",a)

# a %= 2
# print("remainder:",a)

##logical operators
# a=23
# b=23
# print("operator using and:",a>=b and a<=b)
# print("operator using or:",a>=b)

# a=25
# b=23
# print("operator using or:",a>=b or a<b)

# a=23
# a >= 23
# print(not a)

##identify operator
# a="hepsi"
# b="hepsiba"
# print("a is b:",a is b)
# print("a is not b:", a is not b)

# ##membership
# a="hepsi"
# b="Chodi hepsi"
# print("a in b :",a in b)
# print("a not in b:", a not in b)

##bitwise operator
# a=5
# b=3
# print(a&b)
# a=10
# b=5
# print("the value of a:",a)
# print("the value of b is:",b)
# print("a and b :", a&b)
# print("a or b :", a | b)
# print("a cap b :", a^b)
# print("a not:", ~a)
# print("left shift:",a << b)
# print("right shift:", a>>b)
# a=5
# print(~a)

# a=5
# b=1
# print (a << b )
# print(a >> b)






