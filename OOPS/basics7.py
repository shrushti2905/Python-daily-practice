# Create a Book class with title and author.
# Use a class variable to count the total number of books created.

class Book:
    count = 0

    def __init__(self, title, author):
        self.title = title
        self.author = author
        Book.count += 1

    def display(self):
        print(self.title, "-", self.author)

b1 = Book("Python Basics", "John")
b2 = Book("Java Programming", "David")
b3 = Book("Data Structures", "Smith")

b1.display()
b2.display()
b3.display()

print("Total Books:", Book.count)