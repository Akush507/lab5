class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def display_info(self):
        print(f"Title: {self.title}, Author: {self.author}, Price: {self.price}")

    def update_price(self, new_price):
        self.price = new_price

book1 = Book("Python Basics", "John Doe", 350)
book1.display_info()
book1.update_price(400)
book1.display_info()
