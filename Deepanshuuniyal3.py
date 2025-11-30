"""
(a) Differentiate between method overriding and method overloading with an example.

Method Overloading

Definition: Method overloading means having multiple methods with the same name but different parameters in the same class.

Python Note: Python does NOT support true method overloading like Java/C++; instead, we simulate it using default parameters or *args.

Example of Method Overloading (simulated in Python):
"""
class Mathops:
    def add(self, a, b, c=0):
        return a + b + c
    obj = MathOps()
    print(obj.add(2, 3))  # Output: 5
    print(obj.add(2, 3, 4)) # Output: 9

"""
Method Overriding

Definition: Method overriding means defining a method in the child class with the same name as in the parent class, replacing parent behavior.

Used in: Inheritance and Polymorphism.


Example of Method Overriding:
""" 
class Animal:
    def sound(self):
        return "Some sound"

class Dog(Animal):
    def sound(self):
        return "Bark"

obj = Dog()
print(obj.sound())   # Output: Bark

"""
Difference Table

Feature	Method Overloading	Method Overriding

Location	Same class	Parent & Child classes
Parameters	Must be different	Must be same
Purpose	Compile-time polymorphism (simulated in Python)	Runtime polymorphism
Python support	Not directly	Fully supported
"""

"""
(b) Describe the role and types of constructors in Python with a suitable example.

Role of Constructors

A constructor is a special method used to initialize objects.
In Python, the constructor method is named init().

Types of Constructors in Python

1. Default Constructor

Does not take any parameters except self.
"""

class Student:
    def init(self):
        print("This is a default constructor.")

obj = Student()

"""
2. Parameterized Constructor

Accepts parameters to initialize object attributes.
"""

class Student:
    def init(self, name, roll):
        self.name = name
        self.roll = roll

obj = Student("Deepanshu",6)
print(obj.name, obj.roll)