"""
Question 1: Write a Python program to check if a given list of crop names contains duplicate entries. If duplicate exists, remove it and display the unique list sorted alphabetically. Use function.
"""

def unique_crops(crops):
    return sorted(set(crops))

crops = ["Rice", "Wheat", "Maize", "Rice", "Coconut", "Wheat"]
print("Unique Crops:", unique_crops(crops))
