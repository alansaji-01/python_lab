"""
Question 11: Create a class with constructor (emp_id, name, salary). Add method which increases salary by 15% if salary < 20000.
"""

class Employee:
    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    def increase_salary(self):
        if self.salary < 20000:
            self.salary += self.salary * 0.15

    def display(self):
        print("ID:", self.emp_id)
        print("Name:", self.name)
        print("Salary:", self.salary)

e = Employee(101, "Arun", 18000)
e.increase_salary()
e.display()
