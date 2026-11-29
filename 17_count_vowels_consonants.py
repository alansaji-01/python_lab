"""
Question 17: Write a function that accepts a string and returns a dictionary with count of vowels and consonants. Use control structures.
"""

def count_letters(s):
    vowels = 0
    consonants = 0
    for ch in s.lower():
        if ch.isalpha():
            if ch in "aeiou":
                vowels += 1
            else:
                consonants += 1
    return {"Vowels": vowels, "Consonants": consonants}

text = input("Enter a string: ")
print(count_letters(text))
