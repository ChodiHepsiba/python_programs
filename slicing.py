#slicing-we use slicing to get a part of data
word="python"
print("the word is:",word)
print(word[1])
print(word[0:4])
print(word[1:4])
print(word[3:5])
print(word[-3])
print(word[:]) # it will give full string
print(word[:-1])# it will remove last letter
print(word[:-2])

#repetition  & concatenation 
print("printing repetition and concatenation of a word ")
str="welcome"
print(str + "to my home")
print(str * 3)
print(str[1:-1])
#string functions
print(len(str),"it is the length of welcome")
print(max(str),"the highest ASCII value of welcome")
print(min(str),"the lowest ASCII value of welcome")

#list
#to print empty list
d=[]
print(d)
print(type(d))

#collection of diff datatypes
d=[20,3.4,"hepsi",True,None,9+4j]
print(d)
d[1]=7.8# indexing will remove the existing value and then replace that
print("list after modification:",d)
d.insert(2,30) #inserting a value in existing list-(insert will move the positions without removing the exisiting place of a value in a list)
print("after inserting a value ", d)
d.insert(3,"chodi")
print("after adding a string by insert method:",d)


# nothing=23,34,54
# print(nothing)
# print(type(nothing))--returns tuple

d2=[23,45,653,231,23]
print(d2,"this is before append")
d2.append(21) #append to add a element to a existing list
print(d2,"this is after append")
d2.extend([37,15,"hepsi"]) # used to add multiple elements at a time
print("this is before extend:",d2)
print(d2," : this is after extend")
d2.append([23,"sailu","dhanu"])#if we give multiple elements it will return the list inside another list
print("this is to check multiple elements by using append:", d2)

