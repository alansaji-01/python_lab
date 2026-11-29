"""
Question 28: Design a class with methods for add, subtract, multiply, divide. Use constructor to initialize two numbers and handle division by zero inside method.
"""

class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b

    def subtract(self):
        return self.a - self.b

    def multiply(self):
        return self.a * self.b

    def divide(self):
        if self.b == 0:
            return "Cannot divide by zero"
        return self.a / self.b

c = Calculator(10, 5)
print("Addition:", c.add())
print("Subtraction:", c.subtract())
print("Multiplication:", c.multiply())
print("Division:", c.divide())
