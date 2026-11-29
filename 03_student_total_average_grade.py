"""
Question 3: Create a class with constructor to initialize name and 3 subject marks. Add methods to calculate total, average and display grade (A/B/C).
"""

class Student:
    def __init__(self, name, m1, m2, m3):
        self.name = name
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3

    def total(self):
        return self.m1 + self.m2 + self.m3

    def average(self):
        return self.total() / 3

    def grade(self):
        avg = self.average()
        if avg >= 80:
            return "A"
        elif avg >= 60:
            return "B"
        else:
            return "C"

    def display(self):
        print("Name:", self.name)
        print("Total:", self.total())
        print("Average:", self.average())
        print("Grade:", self.grade())

s = Student("Arun", 85, 90, 80)
s.display()
