"""
Question 12: Create a class with constructor for length and breadth. Implement methods for area and perimeter. Create two objects and compare which has larger area.
"""

class Rectangle:
    def __init__(self, length, breadth):
        if length < 0 or breadth < 0:
            raise ValueError("Length and breadth cannot be negative")
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth

    def perimeter(self):
        return 2 * (self.length + self.breadth)


r1 = Rectangle(10, 5)
r2 = Rectangle(8, 4)

print("Area 1:", r1.area())
print("Perimeter 1:", r1.perimeter())
print("Area 2:", r2.area())
print("Perimeter 2:", r2.perimeter())

if r1.area() > r2.area():
    print("Rectangle 1 has larger area")
elif r2.area() > r1.area():
    print("Rectangle 2 has larger area")
else:
    print("Both rectangles have equal area")
