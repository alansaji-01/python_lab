"""
Question 27: Create a class with constructor (id, name, disease, bill). Add method to calculate bill after 10% insurance deduction.
"""

class Patient:
    def __init__(self, id, name, disease, bill):
        self.id = id
        self.name = name
        self.disease = disease
        self.bill = bill

    def calculate_bill(self):
        return self.bill - (self.bill * 0.10)

    def display(self):
        print("Patient ID:", self.id)
        print("Name:", self.name)
        print("Disease:", self.disease)
        print("Final Bill:", self.calculate_bill())

p = Patient(101, "Arun", "Fever", 5000)
p.display()
