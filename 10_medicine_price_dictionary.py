"""
Question 10: Develop a program using dictionary to store price of 5 medicines. Ask user for medicine name and display price, if not found display "Medicine not available".
"""

medicines = {
    "Paracetamol": 20,
    "Dolo": 30,
    "Cetirizine": 15,
    "Amoxicillin": 50,
    "Vitamin C": 40
}
name = input("Enter medicine name: ")
if name in medicines:
    print("Price:", medicines[name])
else:
    print("Medicine not available")
