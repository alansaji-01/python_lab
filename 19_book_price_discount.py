"""
Question 19: Create a class with constructor (title, author, price). Add method to apply 20% discount if price > 1000 and display final price.
"""

class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def discount(self):
        if self.price > 1000:
            self.price = self.price - (self.price * 0.20)

    def display(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Final Price:", self.price)

b = Book("Python", "Guido", 1500)
b.discount()
b.display()
