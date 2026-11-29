"""
Question 2: Develop a function that takes quantity and price per kg of vegetables as input. If quantity > 10kg, give 10% discount. Return total bill. Use different data types (int, float, string).
"""

def calculate_bill(quantity, price):
    total = quantity * price
    if quantity > 10:
        total = total - (total * 0.10)
    return total

quantity = int(input("Enter quantity: "))
price = float(input("Enter price per kg: "))
name = "Tomato"
bill = calculate_bill(quantity, price)
print("Vegetable:", name)
print("Total Bill:", bill)
