1. Problem Statement

Managing books in a library manually is difficult and time-consuming. Librarians need a simple system to store and manage book records efficiently. Therefore, a basic Library Management System is required to perform operations like adding books, viewing available books, searching books, and removing books from the library database.

2. Objective

The main objectives of this project are:

To develop a simple Library Management System using Python.
To understand the use of functions in Python.
To perform basic operations such as:
Adding books
Viewing books
Searching books
Removing books
To create a menu-driven program for easy user interaction.
3. Tools Used
Programming Language: Python
Software: Python IDLE / VS Code / PyCharm
Platform: Windows
4. Description

The Library Management System is a simple Python-based program that helps manage books in a library. The program uses Python functions to perform different operations.

A list is used to store the names of books. The user is provided with a menu to select different options such as adding a book, viewing books, searching for a book, and removing a book.

Each operation is performed using separate functions, which makes the program easy to understand and maintain.

5. Algorithm
Start the program.
Create an empty list called library.
Define functions:
add_book() to add a new book.
view_books() to display all books.
search_book() to find a book.
remove_book() to delete a book.
Display menu options to the user.
Ask the user to enter a choice.
Perform the selected operation using functions.
Repeat the process until the user selects Exit.
Stop the program.
6. Program
# Library Management System

library = []

def add_book():
    book = input("Enter book name: ")
    library.append(book)
    print("Book added successfully")

def view_books():
    if len(library) == 0:
        print("No books in library")
    else:
        print("Books in Library:")
        for book in library:
            print(book)

def search_book():
    name = input("Enter book name to search: ")
    if name in library:
        print("Book found")
    else:
        print("Book not found")

def remove_book():
    name = input("Enter book name to remove: ")
    if name in library:
        library.remove(name)
        print("Book removed successfully")
    else:
        print("Book not found")

while True:
    print("\n1.Add Book")
    print("2.View Books")
    print("3.Search Book")
    print("4.Remove Book")
    print("5.Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_book()
    elif choice == 2:
        view_books()
    elif choice == 3:
        search_book()
    elif choice == 4:
        remove_book()
    elif choice == 5:
        print("Thank you")
        break
    else:
        print("Invalid choice")
7. Result

The program was executed successfully. The system allows the user to add, view, search, and remove books from the library using Python functions.

8. Conclusion

Thus, the Library Management System using Python was successfully designed and implemented. This project helped in understanding the concepts of Python functions, lists, and menu-driven programming.
