
from collections import deque
import time

# ==========================================
# GLOBAL DATA STRUCTURES
# ==========================================

books = {}
book_ids = set()
borrow_requests = deque()
search_history = []
categories = {"Library": {}}


# ==========================================
# 1. ADD BOOK
# Dictionary + Set
# ==========================================

def add_book():
    book_id = input("Enter Book ID: ").strip()

    if not book_id:
        print("Book ID cannot be empty!")
        return

    if book_id in book_ids:
        print("Error: Book ID already exists!")
        return

    title = input("Enter Book Title: ").strip()
    author = input("Enter Author: ").strip()
    category = input("Enter Category: ").strip()

    if not title or not author or not category:
        print("All fields are required!")
        return

    books[book_id] = {
        "title": title,
        "author": author,
        "category": category,
        "available": True
    }

    book_ids.add(book_id)

    # Add book to category tree
    if category not in categories["Library"]:
        categories["Library"][category] = {}

    categories["Library"][category][book_id] = title

    print("Book added successfully!")


# ==========================================
# 2. DISPLAY ALL BOOKS
# Dictionary
# ==========================================

def display_books():
    if not books:
        print("No books available!")
        return

    print("\n========== ALL BOOKS ==========")

    for book_id, details in books.items():

        status = "Available" if details["available"] else "Borrowed"

        print("\nBook ID:", book_id)
        print("Title:", details["title"])
        print("Author:", details["author"])
        print("Category:", details["category"])
        print("Status:", status)

    print("===============================")


# ==========================================
# 3. SEARCH BOOK
# Dictionary + Stack
# ==========================================

def search_book():
    book_id = input("Enter Book ID: ").strip()

    book = books.get(book_id)

    if book:
        status = "Available" if book["available"] else "Borrowed"

        print("\nBook Found!")
        print("Book ID:", book_id)
        print("Title:", book["title"])
        print("Author:", book["author"])
        print("Category:", book["category"])
        print("Status:", status)

        # Push successful search into stack
        search_history.append(book_id)

    else:
        print("Book not found!")


# ==========================================
# 4. ADD BORROWING REQUEST
# Queue
# ==========================================

def add_borrow_request():

    book_id = input("Enter Book ID: ").strip()

    if book_id not in books:
        print("Book does not exist!")
        return

    if not books[book_id]["available"]:
        print("Book is not available!")
        return

    if book_id in borrow_requests:
        print("Duplicate pending request!")
        return

    borrow_requests.append(book_id)

    print("Borrowing request added successfully!")


# ==========================================
# 5. PROCESS BORROWING REQUEST
# Queue - FIFO
# ==========================================

def process_borrow_request():

    if not borrow_requests:
        print("No borrowing requests available!")
        return

    book_id = borrow_requests.popleft()

    print("\nProcessing Request:", book_id)

    if books[book_id]["available"]:

        books[book_id]["available"] = False

        print("Book:", books[book_id]["title"])
        print("Status: Borrowed")

    else:
        print("Book is unavailable!")

    print("Remaining Requests:", len(borrow_requests))


# ==========================================
# 6. VIEW BORROWING REQUESTS
# Queue
# ==========================================

def view_borrow_requests():

    if not borrow_requests:
        print("No pending requests!")
        return

    print("\n======= PENDING REQUESTS =======")

    for i, book_id in enumerate(borrow_requests, start=1):

        print(
            i, ".",
            book_id, "-",
            books[book_id]["title"]
        )

    print("Total Pending Requests:", len(borrow_requests))


# ==========================================
# 7. VIEW SEARCH HISTORY
# Stack - LIFO
# ==========================================

def view_search_history():

    if not search_history:
        print("Search history is empty!")
        return

    print("\n======= SEARCH HISTORY =======")

    for i, book_id in enumerate(reversed(search_history), start=1):

        print(
            i, ".",
            book_id, "-",
            books[book_id]["title"]
        )


# ==========================================
# 8. GO BACK TO PREVIOUS SEARCH
# Stack - POP
# ==========================================

def previous_search():

    if len(search_history) < 2:
        print("No previous search available!")
        return

    # Remove latest search
    search_history.pop()

    # Get previous search
    previous_id = search_history[-1]

    book = books[previous_id]

    print("\nPrevious Search:")

    print("Book ID:", previous_id)
    print("Title:", book["title"])
    print("Author:", book["author"])
    print("Category:", book["category"])

    status = "Available" if book["available"] else "Borrowed"
    print("Status:", status)


# ==========================================
# 9. LINKED LIST IMPLEMENTATION
# ==========================================

class Node:

    def __init__(self, book_id, title):

        self.book_id = book_id
        self.title = title
        self.next = None


class LinkedList:

    def __init__(self):
        self.head = None

    def append(self, book_id, title):

        new_node = Node(book_id, title)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next is not None:
            current = current.next

        current.next = new_node

    def display(self):

        if self.head is None:
            print("Linked List is empty!")
            return

        current = self.head

        print("\nHEAD", end="")

        while current is not None:

            print(
                " ->", current.title,
                "(" + current.book_id + ")",
                end=""
            )

            current = current.next

        print(" -> None")


# ==========================================
# DISPLAY BOOKS USING LINKED LIST
# ==========================================

def display_linked_list():

    linked_list = LinkedList()

    for book_id, details in books.items():

        linked_list.append(
            book_id,
            details["title"]
        )

    linked_list.display()


# ==========================================
# 10. DISPLAY BOOKS BY CATEGORY
# Tree - Nested Dictionary
# ==========================================

def display_categories():

    if not categories["Library"]:
        print("No categories available!")
        return

    print("\n========== LIBRARY ==========")

    for category, category_books in categories["Library"].items():

        print("|--", category)

        for book_id, title in category_books.items():

            print("|   |--", title, "(" + book_id + ")")


# ==========================================
# 11. PERFORMANCE TEST
# 10,000 BOOK RECORDS
# ==========================================

def performance_test():

    print("\nGenerating 10,000 book records...")

    test_books = {}

    for i in range(10000):

        book_id = f"BK{i:05d}"

        test_books[book_id] = {
            "title": f"Book {i}"
        }

    print("Total Records:", len(test_books))

    search_id = "BK09999"

    print("Search Book ID:", search_id)

    # Dictionary search

    start = time.perf_counter()

    for _ in range(1000):
        result = test_books.get(search_id)

    dictionary_time = time.perf_counter() - start

    print("Book Found:", result["title"])

    # Linear search using list traversal

    book_list = list(test_books.items())

    start = time.perf_counter()

    for _ in range(1000):

        result = None

        for book_id, details in book_list:

            if book_id == search_id:
                result = details
                break

    linear_time = time.perf_counter() - start

    print(
        "Dictionary Search Time:",
        round(dictionary_time, 6), "seconds"
    )

    print(
        "Linear Search Time:",
        round(linear_time, 6), "seconds"
    )


# ==========================================
# MAIN MENU
# ==========================================

def main():

    print("\nLibrary Management System Started Successfully!")

    while True:

        print("\n")
        print("====================================")
        print("       LIBRARY MANAGEMENT SYSTEM")
        print("====================================")

        print("1. Add Book")
        print("2. Display All Books")
        print("3. Search Book")
        print("4. Add Borrowing Request")
        print("5. Process Borrowing Request")
        print("6. View Borrowing Requests")
        print("7. View Search History")
        print("8. Go Back to Previous Search")
        print("9. Display Books Using Linked List")
        print("10. Display Books by Category")
        print("11. Test 10,000 Book Records")
        print("12. Exit")

        print("====================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_book()

        elif choice == "2":
            display_books()

        elif choice == "3":
            search_book()

        elif choice == "4":
            add_borrow_request()

        elif choice == "5":
            process_borrow_request()

        elif choice == "6":
            view_borrow_requests()

        elif choice == "7":
            view_search_history()

        elif choice == "8":
            previous_search()

        elif choice == "9":
            display_linked_list()

        elif choice == "10":
            display_categories()

        elif choice == "11":
            performance_test()

        elif choice == "12":
            print("Thank you for using Library Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


# ==========================================
# PROGRAM EXECUTION
# ==========================================

if __name__ == "__main__":
    main()
