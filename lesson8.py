#OBJECT ORIENTED PROGRAMMING (OOP)
#You will learn:
#Classes & Objects
#__init__ constructor
#Instance vs Class attributes
#Methods
#Encapsulation
#Inheritance
#Polymorphism
#Project: Bank System OOP Version
#Project: Student Management System
#Project: Advanced ATM Simulation

#What is a class?
#A class is a blueprint.
#Example: A "Human" class defines:
#name
#age
#speak() function
#walk()
#A class doesn’t do anything until you create an object from it.


#What is an object?
#An object is an actual person created from the class.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        return f"Hello, my name is {self.name} and I am {self.age} years old."


p = Person("John", 30)
print(p.greet())

#CLASSES & OBJECTS
#What you need to know:
#Class = blueprint for creating objects
#Object = actual instance of a class
#Classes can have attributes (data) and methods (functions)
#Example: Simple Class

class Person:
    def __init__(self, name, age):
        self.name = name  # instance attribute
        self.age = age

    def greet(self):
        return f"Hello, my name is {self.name} and I am {self.age} years old."

# Create objects
p1 = Person("Elisha", 21)
p2 = Person("Master", 25)

print(p1.greet())
print(p2.greet())

#Explanation:
#self → refers to the object itself
#__init__ → constructor, runs automatically when creating an object
#name & age → instance attributes
#greet() → method

#__init__ runs automatically when creating an object
#self.name → belongs to that object
#greet() is a method belonging to the class


#STEP 1 — CLASSES & OBJECTS
#A class = blueprint
#An object = actual item created from the class

# Example:
class Car:
    pass
car1 = Car()   # object
car2 = Car()   # object

#STEP 2 — __init__ Constructor
#_init__ runs automatically when you create an object.

class Car:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

car1 = Car("Toyota", 2018)
print(car1.brand)
print(car1.year)

#STEP 3 — Instance vs Class Attributes
# Instance attributes
#Belong to each object individually.

class Dog:
    def __init__(self, name):
        self.name = name  # instance attribute
        
# Class attributes
#Shared by ALL objects.

class Dog:
    species = "Canine"  # class attribute (shared)

    def __init__(self, name):
        self.name = name

dog1 = Dog("Bingo")
dog2 = Dog("Tommy")

print(dog1.species)  # Canine
print(dog2.species)  # Canine


#STEP 4 — METHODS
#Methods = functions inside classes.

class Student:
    def __init__(self, name):
        self.name = name

    def say_hello(self):
        return f"My name is {self.name}"

s = Student("Elisha")
print(s.say_hello())

# STEP 5 — ENCAPSULATION
#Hiding data using:
#_protected_variable
#__private_variable
#Example:
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance  # private

    def deposit(self, amount):
        self.__balance += amount

    def get_balance(self):
        return self.__balance
#Now nobody can access balance directly:

acc = BankAccount("Master", 1000)
print(acc.get_balance())   # OK
print(acc.__balance)       # ERROR

#STEP 6 — INHERITANCE
#A class can inherit from another class.

class Animal:
    def speak(self):
        return "Some sound"

class Dog(Animal):
    def speak(self):
        return "Bark!"

#Dog inherits from Animal, but overrides speak().

#STEP 7 — POLYMORPHISM
#Different classes with same method name.

class Cat:
    def sound(self):
        return "Meow"

class Dog:
    def sound(self):
        return "Bark"

animals = [Cat(), Dog()]
for a in animals:
    print(a.sound())

#Same method name → different behavior.

#Exercise 1 (Master’s Challenge )
#Create a class called Car:
#Attributes: brand, year
#Method: description() → prints "This car is a {brand} from {year}"
#Create 2 car objects and call description() for each

class Car:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    def description(self):
        return f"This car is a {self.brand} from {self.year}"
    
car1 = Car("Toyota", 2018)
car2 = Car("Honda", 2020)
print(car1.description())
print(car2.description())

#Instance vs Class Attributes
#Instance attributes
#Belong to each object individually
#Example: self.brand, self.year → can differ for each car
#Class attributes
#Belong to the class itself, shared across all objects
#Example:

class Car:
    wheels = 4  # class attribute, all cars have 4 wheels

    def __init__(self, brand, year):
        self.brand = brand  # instance attribute
        self.year = year

car1 = Car("Toyota", 2018)
car2 = Car("Honda", 2020)

print(car1.wheels)  # 4
print(car2.wheels)  # 4

#Methods
#Methods are functions inside classes.
#We already used instance methods (description() in Car), but let’s cover types of methods.
#Instance Methods
#Access instance attributes (self)
#Most common type

class Circle:
    pi = 3.1416  # class attribute

    def __init__(self, radius):
        self.radius = radius  # instance attribute

    def area(self):  # instance method
        return Circle.pi * self.radius ** 2

c1 = Circle(5)
print(c1.area())  # 78.54

# Class Methods
#Access class attributes (cls)
#Use @classmethod decorator

class Circle:
    pi = 3.1416

    @classmethod
    def change_pi(cls, new_pi):
        cls.pi = new_pi

Circle.change_pi(3.14)
print(Circle.pi)  # 3.14

# Static Methods
#Don’t access instance or class attributes
#Use @staticmethod

class Calculator:

    @staticmethod
    def add(a, b):
        return a + b

print(Calculator.add(5, 7))  # 12 

#Encapsulation
#Encapsulation = hiding data inside the class to protect it from outside access.
#In Python:
#_protected → can still be accessed but intended as “internal use”
#__private → cannot be accessed directly from outside

#Example — Bank Account
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner         # public
        self.__balance = balance   # private

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        if self.__balance >= amount:
            self.__balance -= amount
            return amount
        else:
            return "Insufficient funds"

    def get_balance(self):  # getter
        return self.__balance
#Using the class
acc = BankAccount("Master", 1000)
print(acc.owner)         # OK
print(acc.get_balance()) # OK
print(acc.__balance)     # ERROR — cannot access private

#Inheritance
#Inheritance allows a child class to use features of a parent class.
#Parent = Base class
#Child = Derived class
#Example — Animals

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Some sound"

# Dog inherits from Animal
class Dog(Animal):
    def speak(self):
        return "Bark!"

# Cat inherits from Animal
class Cat(Animal):
    def speak(self):
        return "Meow"

dog = Dog("Rex")
cat = Cat("Luna")

print(dog.name, dog.speak())
print(cat.name, cat.speak())

#Output:
#Rex Bark!
#Luna Meow
#Key Points:
#Child class inherits attributes and methods from parent
#Child can override parent methods (polymorphism)
#Use super().__init__() if you want to call parent constructor

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed
        
#Polymorphism
#Polymorphism = same method name, different behavior depending on the object.
#It allows flexibility in OOP.
#Example — Animals Speak

class Dog:
    def speak(self):
        return "Bark!"

class Cat:
    def speak(self):
        return "Meow"

animals = [Dog(), Cat()]

for animal in animals:
    print(animal.speak())

#Output:
#Bark!
#Meow
#Both objects have a method speak(), but different outputs.
#Polymorphism with Inheritance

class Vehicle:
    def fuel_type(self):
        return "Generic fuel"

class Car(Vehicle):
    def fuel_type(self):
        return "Petrol"

class ElectricCar(Vehicle):
    def fuel_type(self):
        return "Electric"

vehicles = [Car(), ElectricCar()]

for v in vehicles:
    print(v.fuel_type())

#Output:
#Petrol
#Electric