books = {101: "Python", 102: "Java", 103: "C"}
book_ids = {101, 102, 103}
book = {}
queue = []
history = []

link_list = ["Python", "Java", "C"]

Category = {
    "Programming": ["Python", "Java", "C"],
    "Dataset": ["SQL", "DBMS", "HTML"]
}

while True:

    print("\n===== LIBRARY MANAGEMENT =====")
    print("1. Search Book")
    print("2. Show Book IDs")
    print("3. Borrow Book")
    print("4. Show Queue")
    print("5. Search History")
    print("6. Linked List")
    print("7. Categories")
    print("8. Add New Book")
    print("9. Filter_ name")
    print("10. Filter_ ID")
    print("11. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        id = int(input("Enter Book ID: "))

        if id in books:
            print("Book Found:", books[id])
            history.append(books[id])
        else:
            print("Book Not Found")

    elif choice == "2":
        print("Book IDs:", book_ids)

    elif choice == "3":
        id = int(input("Enter Book ID: "))

        if id in books:
            queue.append(books[id])
            print("Book Added to Queue")
        else:
            print("Invalid ID")

    elif choice == "4":
        print("Queue:", queue)

    elif choice == "5":
        print("Search History:", history)

    elif choice == "6":
        print("Linked List:", " > ".join(link_list))

    elif choice == "7":
        print("Categories:", Category)

    elif choice == "8":
        new_id = int(input("Enter Book ID: "))

        if new_id in books:
            print("Book ID Already Exists!")

        else:
            name = input("Enter Book Name: ")
            no = input("Enter Unique ID: ")

            books[new_id] = name
            book_ids.add(new_id)

            book[new_id] = {
                "Book Name": name,
                "Unique_ID": no
            }

            print("Book Added Successfully!")

    elif choice == "9":
            print("\nAll Book Names:")
            for name in books.values():
                print(name)

    elif choice == "10":
            print("\nAll Book IDs:")
            for id in books.keys():
                print(id)



    elif choice == "10":
        print("Thank You 👍")
        break

    else:
        print("Invalid Choice!")