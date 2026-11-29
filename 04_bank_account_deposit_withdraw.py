"""
Question 4: Create a class with constructor (account_no, balance). Implement deposit and withdraw methods with the condition that balance should not go below 1000.
"""

class BankAccount:
    MINIMUM_BALANCE = 1000

    def __init__(self, account_no, balance):
        if balance < self.MINIMUM_BALANCE:
            raise ValueError("Opening balance must be at least 1000")
        self.account_no = account_no
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive")
            return
        self.balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive")
        elif self.balance - amount >= self.MINIMUM_BALANCE:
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
