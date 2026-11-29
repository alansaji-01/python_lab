"""
Question 25: Write recursive functions to calculate factorial and Fibonacci series up to n terms. Compare them with loop versions.
"""

def validate_n(n):
    if n < 0:
        raise ValueError("n must be a non-negative integer")


def factorial(n):
    validate_n(n)
    if n == 0:
        return 1
    return n * factorial(n - 1)


def fib(n):
    validate_n(n)
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)


def loop_factorial(n):
    validate_n(n)
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def loop_fib(n):
    validate_n(n)
    a, b = 0, 1
    result = []
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    return result


n = 5
print("Recursive Factorial:", factorial(n))
print("Loop Factorial:", loop_factorial(n))
print("Recursive Fibonacci:", [fib(i) for i in range(n)])
print("Loop Fibonacci:", loop_fib(n))
