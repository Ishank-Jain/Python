print("Functions")

# # defining a function
# def name(): 
#     print("ishank jain")

# # calling a function
# name() 

# def add():
#     a = int(input("first number : "))
#     b = int(input("second number : "))
#     return a+b

# print("the sum is ", add())

def display(name, age, address = "jaipur"):
    print(f"my name is {name} and i am {age} years old and i reside in {address}")
    print("name : " + name + ", age : " + age + ", address : " + address)

display("ishank", "20") # address is default parameter, if not given the value then automatically takes it.

display("ishank", "22", "alwar")

# lambda functions : small, simple functions with lambda keyword

add = lambda a, b: a + b
print(add(10, 20))

square = lambda a: a ** 2

x = int(input("enter the number : "))

print(square(x))




