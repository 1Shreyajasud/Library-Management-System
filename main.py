Books = {}

Book_id = input("Enter Book ID: ")
Book_title = input("Enter Book title: ")
Book_author = input("Enter Book author: ")

Books[Book_id] = {
    "title": Book_title,
    "author": Book_author
}

print(Books)
search_id = input("Enter Book ID to search: ")

if search_id in Books:
    print("Book Found!")
    print(Books[search_id])
else:
    print("Book Not Found!")  

# Create a set of existing book IDs

book_ids = set(Books.keys())

# Add new book
new_id = input("Enter new Book ID: ")

if new_id in book_ids:
    print("Book ID already exists!")

else:
    new_title = input("Enter Book Title: ")
    new_author = input("Enter Book Author: ")

    Books[new_id] = {
        "title": new_title,
        "author": new_author
    }

    book_ids.add(new_id)

    print("Book added successfully!")

print(Books) 

from collections import deque

# Set all books as available initially
for book in Books.values():
    book.setdefault("available", True)

# Create borrowing queue
requests = deque()

# Take multiple borrowing requests
while True:
    student = input("\nEnter Student Name (or done to stop): ")

    if student.lower() == "done":
        break

    book_id = input("Enter Book ID: ")

    requests.append((student, book_id))

    print("Request added successfully!")

# Process all requests
print("\n--- Processing Borrowing Requests ---")

while requests:

    student, book_id = requests.popleft()

    if book_id not in Books:
        print(student, "- Book ID not found!")

    elif Books[book_id]["available"] == True:

        Books[book_id]["available"] = False

        print(student, "- Book borrowed successfully!")
        print("Book ID:", book_id)

    else:
        print(student, "- This book is currently not available!")

# Display book availability
print("\n--- Book Availability ---")

for book_id, details in Books.items():

    print("Book ID:", book_id)
    print("Title:", details["title"])
    print("Available:", details["available"])

    # Stack - Search History

history = []

while True:

    print("\n--- Search History Menu ---")
    print("1. Search Book")
    print("2. Go Back")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        book_id = input("Enter Book ID: ")

        if book_id in Books:

            history.append(book_id)

            print("Book Found!")
            print("Title:", Books[book_id]["title"])
            print("Author:", Books[book_id]["author"])

        else:
            print("Book Not Found!")

    elif choice == "2":

        if history:

            history.pop()

            if history:
                previous_id = history[-1]

                print("Previous Book:")
                print("Book ID:", previous_id)
                print("Title:", Books[previous_id]["title"])

            else:
                print("No previous search available!")

        else:
            print("Search History is empty!")

    elif choice == "3":
        print("Exiting Search History...")
        break

    else:
        print("Invalid Choice!")

# Linked List - Connect Books

class Node:

    def __init__(self, title):
        self.title = title
        self.next = None


# Create Nodes
first = Node("Python Basics")
second = Node("The Lost Key")
third = Node("World History")

# Connect Nodes
first.next = second
second.next = third

# Display Linked List
current = first

print("\n--- Linked List of Books ---")

while current is not None:

    print(current.title)

    current = current.next

print("End of Linked List")

# Tree - Book Categories

categories = {
    "Library": {
        "Science": ["Python Basics"],
        "Fiction": ["The Lost Key"],
        "History": ["World History"]
    }
}

# Display Categories

print("\n--- Library Book Categories ---")

for category, books in categories["Library"].items():

    print("\nCategory:", category)

    for book in books:
        print("Book:", book)

# Search Category

search_category = input("\nEnter Category Name: ")

if search_category in categories["Library"]:

    print("Books in", search_category, ":")

    for book in categories["Library"][search_category]:
        print(book)

else:
    print("Category Not Found!")

# Performance Test - 10,000 Books

test_books = {}

# Create 10,000 book records
for i in range(1, 10001):

    book_id = f"BK{i:05d}"

    test_books[book_id] = f"Book {i}"


# Display total books
print("Total Books:", len(test_books))


# Search a book
search_id = "BK09999"

result = test_books.get(search_id)

if result is not None:
    print("Search Result:", result)
else:
    print("Book Not Found!")
Books = {}

def add_book():
    book_id = input("Enter Book ID: ")

    if book_id in Books:
        print("Book ID already exists!")
        return

    title = input("Enter Book Title: ")
    author = input("Enter Book Author: ")
    category = input("Enter Book Category: ")

    Books[book_id] = {
        "title": title,
        "author": author,
        "category": category,
        "available": True
    }

    print("Book added successfully!")


def view_books():
    if not Books:
        print("No books available!")
        return

    print("\n--- All Books ---")

    for book_id, details in Books.items():
        print("\nBook ID:", book_id)
        print("Title:", details["title"])
        print("Author:", details["author"])
        print("Category:", details["category"])
        print("Available:", details["available"])


def search_book():
    book_id = input("Enter Book ID to search: ")

    if book_id in Books:
        print("\nBook Found!")
        print("Title:", Books[book_id]["title"])
        print("Author:", Books[book_id]["author"])
        print("Category:", Books[book_id]["category"])
        print("Available:", Books[book_id]["available"])
    else:
        print("Book Not Found!")


while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add New Book")
    print("2. View All Books")
    print("3. Search Book")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        view_books()

    elif choice == "3":
        search_book()

    elif choice == "4":
        print("Thank you for using Library System!")
        break

    else:
        print("Invalid Choice! Try Again.")    