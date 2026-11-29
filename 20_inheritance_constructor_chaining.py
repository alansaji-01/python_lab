"""
Question 20: Create a class with base constructor. Create derived class with additional attribute. Demonstrate constructor chaining.
"""

class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def __init__(self, name, course):
        super().__init__(name)
        self.course = course

    def display(self):
        print("Name:", self.name)
        print("Course:", self.course)

s = Student("Arun", "MCA")
s.display()
