"""
Question 4: Create a class with constructor (account_no, balance). Implement methods and with condition that balance should not go below 1000.
"""

class BankAccount:
    def __init__(self, account_no, balance):
        self.account_no = account_no
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if self.balance - amount >= 1000:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")

    def display(self):
        print("Account No:", self.account_no)
        print("Balance:", self.balance)

a = BankAccount(101, 5000)
a.deposit(1000)
a.withdraw(2000)
a.display()
