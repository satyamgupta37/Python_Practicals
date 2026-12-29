#This is a class
class Student:
    name = "Karan"

#This is an object
s1 = Student()
print(s1.name) #Karan

s2 = Student()
print(s2.name) #Karan

#This is an another class and their object
class Car:
    color = "blue"
    brand = "mercedes"

car1 = Car()
print(car1.color) #blue
print(car1.brand) #mercedes

#Using init function
class Student:
    def __init__(self , fullname):
        self.name = fullname
        print("adding new student in Database..")

s1 = Student("Karan")
print(s1.name) #Karan
