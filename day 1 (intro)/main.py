print("hello world !!")

# variable declaration
name = "ishank jain"
age = 20
is_student = True
print("my name is " + name)
print("and my age is " + str(age))
print("and am I a student : " + str(is_student))

# arithmatic operations

# comparision operations

# logical operations
x = True
y = False
print(x and y)
print(x or y)
print(not y)
print(not x)

# input and type casting
name = input("enter your name : ")

# conversion to int
age = int(input("enter your age : "))

# now print 
print("Hello I am " + name + "!!")
print("and I am " + str(age) + "years old.")

# STRINGS
s = "Hello Ishank!"

print(s[0]) #first
print(s[-1]) #last

print(s[0: 5])
print(s[: 5])
print(s[6: ])

print(len(s))

print(s.upper())
print(s.lower())
print(s.replace("Ishank", "world!"))

print(s.count("I")) # python is case sensitive
print(s.count("i"))

print(s.find("Ishank"))