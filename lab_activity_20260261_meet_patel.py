class Book:
    # Constructor to initialize book details
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        self.available = True

    # Method to display book information
    def display_book(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Year: {self.year}")
        print(f"Available: {self.available}")


class Patron:
    # Constructor to initialize patron details
    def __init__(self, name, patron_id):
        self.name = name
        self.patron_id = patron_id
        self.borrowed_books = []

    # Method to manage borrowed books
    def borrow_book(self, book):
        self.borrowed_books.append(book.title)
        print(f"{self.name} borrowed {book.title}")


class Library:
    # Constructor to store books and patrons
    def __init__(self):
        self.books = []
        self.patrons = []

    # Method to add books to the library
    def add_book(self, book):
        self.books.append(book)
        print(f"Book '{book.title}' added to library")

    # Method to register new patrons
    def register_patron(self, patron):
        self.patrons.append(patron)
        print(f"Patron '{patron.name}' registered")

    # Method to lend books to patrons
    def lend_book(self, book, patron):
        if book.available:
            book.available = False
            patron.borrow_book(book)
        else:
            print("Book not available")


# Creating Book objects
book1 = Book("Python Basics", "pinal shah", 2004)
book2 = Book("OOP Programming", "maulin patel", 2005)

# Creating Patron object
patron1 = Patron("Meet", 102)

# Creating Library object
library = Library()

# Adding books to the library
library.add_book(book1)
library.add_book(book2)

# Registering a patron
library.register_patron(patron1)

# Borrowing a book
library.lend_book(book1, patron1)

# Displaying book details
book1.display_book()