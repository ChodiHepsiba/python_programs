# if condition
#1
a=10
if a>20:
    print("condition true")
else:
    print("condition false")

#2
a=30
if False or 0 :
    print("ture")
else:
    print("false")

#3
a=34
if True or 1:
    print("true")
else:
    print("false")

#4
a=None
if False or 0:
    print("true")
else:
    print("false")

#5.even or odd
a=10
if a % 2 == 0:
    print("even")
else:
    print("odd")

#6.
if True:
    print("statement1")
    print("statement2")
    print("statement3")
else:
    print("statement4")
    print("statement5")


#7.
if False:
    print("statement1")
    print("statement2")
    print("statement3")
else:
    print("statement4")
    print("statement5")


#single line
print("welcone") if True else print("python")
print("welcome") if 10<20 else print("python")

#elif
a=10
if a==10:
    print("Ten")
elif a==20:
    print("twenty")
elif a==30:
    print("thirty")
else:
    print("not listed")