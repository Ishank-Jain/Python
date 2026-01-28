print("Conditional Statements like if, else, elif and loops")

# x = int(input("enter the x : "))
# if x < 10:
#     print("x is less than 10")
# else:
#     print("nothing")

# y = int(input("enter the y : "))
# if y<10:
#     print("y is less than 10")
# else:
#     print("y is more than 10")
    
# z = int(input("enter the value of z : "))
# if z == 10:
#     print("z is equal to 10")
# elif z < 10:
#     print("z is less than 10")
# else:
#     print("z is more than 10")
    

#find the largest number

# a = int(input("enter a : "))
# b = int(input("enter b : "))
# c = int(input("enter c : "))

# if a < b and b > c:
#     print("b is the largest")
# elif a > c and a > b:
#     print("a is the largest")
# else:
#     print("c is the largest")
    
# find even and odd
# a = 22
# if a % 2 == 0:
#     print("a is even")
# else:
#     print("a is odd")

# leap year check
# year = 2000
# if year % 4 == 0 or year % 400 == 0:
#     print("it is a leap year")
# else:
#     print("it is not a leap year")

# loops in python

# for x in "ishank":
#     print(x, end=", ")

# print("")
# print("loading", end=" ... -> ")
# print("complete")

# mylist = [1,2,3,4,5]
# for x in mylist:
#     print(x, end=", ")
# print("end")

# print(mylist)

# for x in range(10):
#     print(x, end=" ")
# print()

# for x in range(1, 10):
#     print(x, end=" ")
# print()

# # range( yaha se , yaha tak(last skip!) , gap(inc/dec) )
# for x in range(0, 21, 2):
#     print(x, end=" ")
# print()

# mydict = {"name": "ishank", "age": "20", "city": "alwar", "branch": "AIDS" }
# print(mydict)

# for x in mydict: # by default keys hi print hoti hai
#     print(x, end=" ")
# print()

# for x in mydict.items() : # items - sab kuch key - value pair
#     print(x, end=" ")
# print()

# for x in mydict.keys() :
#     print(x, end=" ")
# print()

# for x in mydict.values() :
#     print(x, end=" ")
# print()

# while Loop

# i = 1
# while (i < 10):
#     print(i, end=" ")
#     i += 1

i = 0
while(i < 10) :
    i += 1
    if i == 5:
        continue
    print(i, end=" ")
print()

i = 0
while(i < 10) :
    i += 1
    if i == 5:
        break
    print(i, end=" ")


# password check ?
password = ""
while(password != "ishank jain"):
    print("password is invalid !, enter it again ?")
    password = input("enter the password : ")

print("Congratulations !!, now password is correct")






