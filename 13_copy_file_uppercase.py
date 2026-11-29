"""
Question 13: Write a program to copy content of one file to in uppercase using file handling.
"""

with open("source.txt", "r") as f:
    data = f.read()
with open("target.txt", "w") as f:
    f.write(data.upper())
print("File copied successfully")
