"""
Question 18: Develop a program using list and function to separate even and odd numbers from a list of 15 numbers into two separate lists.
"""

def separate(numbers):
    even = []
    odd = []
    for n in numbers:
        if n % 2 == 0:
            even.append(n)
        else:
            odd.append(n)
    return even, odd

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
even, odd = separate(numbers)
print("Even Numbers:", even)
print("Odd Numbers:", odd)
