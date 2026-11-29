import math

def circle_area(r):
    return math.pi * r * r

def factorial(n):
    if n < 0:
        raise ValueError("Negative number not allowed")
    return math.factorial(n)
