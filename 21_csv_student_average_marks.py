"""
Question 21: Write a program to read a CSV file and calculate average marks of each student using module.
"""

# Input file marks.csv:
# Name,Maths,Science,English
# Arun,80,90,70
# Anu,90,85,95

import csv

with open("marks.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        total = int(row["Maths"]) + int(row["Science"]) + int(row["English"])
        average = total / 3
        print(row["Name"], "Average:", average)
