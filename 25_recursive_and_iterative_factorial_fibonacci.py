"""
Question 25: Write a recursive function to calculate factorial and Fibonacci series up to n terms. Compare with loop version.
"""

def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

def loop_factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def loop_fib(n):
    a, b = 0, 1
    result = []
    for i in range(n):
        result.append(a)
        a, b = b, a + b
    return result

n = 5
print("Recursive Factorial:", factorial(n))
print("Loop Factorial:", loop_factorial(n))
print("Recursive Fibonacci:", [fib(i) for i in range(n)])
print("Loop Fibonacci:", loop_fib(n))
