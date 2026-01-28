print("OOPS Concept")

# variables in python :
# local variable
# global variable

# class student: # class keyword to define the class (blueprint of the main objects)
#     name = "ishank" # class variable
#     age = 20 # class variable
#     print(f"my name is {name} and I am {age} years old.")
    
# obj = student() # object created like this (instance of the class)
# print(f"name is {obj.name}")
# print(f"age is {obj.age}")

# # pass is the keyword for placeholder

# class student:
#     name = "ishank"
#     age = 20
    
#     def info(self): # this is called method in python
#         print("this is my first method")
#         print(f"my name is {self.name} and my age is {self.age}")
        
# obj = student()
# obj.info()

# print("SINGLE INHERITANCE")

# class colg:
#     clg_name = "JECRC"
#     clg_location = "jaipur"
    
#     def info(self):
#         print(self.clg_name)
#         print(self.clg_location)
        
# class std (colg):
#     std_name = "ishank"
#     std_id = 73
    
#     # def info(self):
#     #     print(f"name of student : {self.std_name}")
#     #     print(f"Roll no. of student : {self.std_id}")
        
# ob = std()
# print(ob.clg_name)
# print(ob.clg_location)
# print(ob.std_name)
# print(ob.std_id)
# ob.info()

# print("MULTIPLE INHERITANCE")

# class x:
#     x_name = "ishank"
#     x_age = 12
    
# class y:
#     y_name = "kritik"
    
# class z (x, y):
#     pass

# o = z()
# print(o.x_name)
# print(o.x_age)
# print(o.y_name)


# print("MULTI LEVEL INHERITANCE")
# class x:
#     x_name = "ishank"
#     x_srname = "jain"
    
# class y(x):
#     y_name = "kritik"
#     y_srname = "mali"
    
# class z(y):
#     z_name = "ishant"
#     z_srname = "behror"
    
# o = z()
# print(o.x_name)
# print(o.x_srname)
# print(o.y_name)
# print(o.y_srname)
# print(o.z_name)
# print(o.z_srname)


# print("HEIRARCHIAL INHERITANCE")
# class animal():
#     def eat(self):
#         return "this animal eats food"
#         print("this animal eats food") #this works but will print a none because there is no return statement
#         return print("this animal eats food") #this also does not work becauses print -> print the line and the return gets the print(none) because after printing there is nothing in print, then also it prints a none 

# class dog(animal):
#     def bark(self):
#         return "dog barks"

# class cat(animal):
#     def meow(self):
#         return "cat meows"

# d = dog()
# print(d.bark())
# print(d.eat())

# print()

# c = cat()
# print(c.meow())
# print(c.eat())


# print("HYBRID INHERITANCE")
# class person:
#     def show_person(self):
#         print("I am a person")

# class teacher(person):
#     def show_teacher(self):
#         print("I am a teacher")

# class student(person):
#     def show_student(self):
#         print("I am a student")

# class ta (teacher, student):
#     def show_ta(self):
#         print("I am a Teaching Assistant")

# ob = ta()
# student.show_person(ob)
# ob.show_person()
# ob.show_teacher()
# ob.show_student()
# ob.show_ta()


# print("POLYMORPHISM")

# ALAG SE PADHNA PADEGA


print("ENCAPSULATION")

# public : normal writing
# private : __var (double underscore)
# protected : _var (single underscore)

class Student:
    __name = "Ishank" #private
    age = 20 # public
    _id = 73 # protected
    
st = Student()
print(st.age)
print(st._id)

# print(st.__name) #error because it is private

print(st._Student__name)

# | Original variable | Python ke andar ban jaata hai                 |
# | ----------------- | --------------------------------------------- |
# | `__name`          | `_Student__name`                              |
# | `_id`             | `_id` (sirf convention, real protection nahi) |
# | `age`             | `age`                                         |


# Python me protected real nahi hai
# Ye bas developer ko discipline me rakhne ka signal hai
# Java/C++ jaise strict access control Python me exist nahi karta


# print("8. ABSTRACTION")

# khud se padhna padega



