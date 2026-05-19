# Library Management System

## Purpose of the Project

The aim of this project is to develop a simple Library Management System using classes and objects in Python programming. This system provides the capability for librarians to maintain books, users and book borrowing. It shows how to use the concepts of Object Oriented Programming – classes, objects, attributes, methods.

The following classes are offered in the program:

### 1. Book Class

Each book in the library will be represented by the Book class.The class Book contains information about each book in the library.

It includes:
- Book title
- Author name
- Publication year
- Availability status

It also has a function called `display_book()` which displays details of a book.

### 2. Patron Class

The `Patron` class contains the details of users in the library.

It includes:
- Patron name
- Patron ID
- List of books borrowed

It also contains a method called `borrow_book()`, to store borrowed books in the patron's record.

### 3. Library Class

The `Library` class controls the library system as a whole.

It includes:
- A list of books
- A list of patrons

It has methods to:
- Add books to the library
- Register new patrons
- Take books back from patrons' hands

The following features have been completed so far:

The ongoing Library Management System contains the following features:

- Implemented the classes: `Book`, `Patron`, and `Library`
Included book information (availability, title, author, and year)
Patrons who are registered with name and ID are allowed.Registered patron with name and ID.
- Checked out books from the library
- Opened for borrowing books as they were available
Notified patrons of books borrowed from the library's collection when they are returned.
Wrote book information in a way that was shown.

The following are parts that still need improvement:

The system is still in its basic form, and can be improved in the future.

Further enhancements are suggested to include:

- Add a return book function
Search for books by title or author
- Display all available books
List all patrons who are registered.
- Do not allow a book to be checked out more than once
- Implement input validation.
Represent data permanently on a file or a database.
- Develop user-friendly menu system.
- Enhance output format to be more user-friendly

## Conclusion

This project is a preliminary design of a Library Management System. It demonstrates the use of Python OOP to structure and manipulate real-world data like books, patrons, borrowing history, etc.
