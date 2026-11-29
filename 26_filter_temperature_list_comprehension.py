"""
Question 26: Create a function that takes a list of temperatures and returns list of only those temperatures between 20 and 35 degrees using list comprehension.
"""

def filter_temp(temps):
    return [t for t in temps if 20 <= t <= 35]

temps = [15, 22, 30, 40, 25, 18, 35]
print("Filtered Temperatures:", filter_temp(temps))
