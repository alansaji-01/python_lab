"""
Question 29: Write a program to create a log file and append current date-time and user activity each time program runs using module.
"""

import datetime

activity = input("Enter user activity: ")
with open("log.txt", "a") as f:
    f.write(str(datetime.datetime.now()) + " - " + activity + "\n")
print("Activity logged successfully")
