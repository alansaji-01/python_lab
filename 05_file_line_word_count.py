"""
Question 5: Write a program to read a text file, count number of lines, words, and write the count into a new file.
"""

with open("input.txt", "r") as f:
    data = f.readlines()

lines = len(data)
words = sum(len(line.split()) for line in data)

with open("output.txt", "w") as f:
    f.write("Lines: " + str(lines) + "\n")
    f.write("Words: " + str(words))

print("Lines:", lines)
print("Words:", words)
print("Result saved to output.txt")
