
import requests

BASE_URL = "http://127.0.0.1:5000/api/books"


# GET all books
def get_books():

    response = requests.get(BASE_URL)

    print("\nAll Books:")
    print(response.json())


# GET one book
def get_one_book(book_id):

    response = requests.get(f"{BASE_URL}/{book_id}")

    print("\nSingle Book:")
    print(response.json())


# Search book
def search_book(title):

    response = requests.get(
        BASE_URL,
        params={"search": title}
    )

    print("\nSearch Result:")
    print(response.json())


# Filter by category
def filter_category(category):

    response = requests.get(
        BASE_URL,
        params={"category": category}
    )

    print("\nCategory Result:")
    print(response.json())


# Add new book
def add_book():

    book = {
        "title": "Web Development",
        "author": "Sakib",
        "category": "Programming",
        "price": 550
    }

    response = requests.post(BASE_URL, json=book)

    print("\nAdd Book:")
    print(response.status_code)
    print(response.json())


# Update book
def update_book(book_id):

    book = {
        "title": "Updated Python",
        "author": "Rahim",
        "category": "Programming",
        "price": 700
    }

    response = requests.put(
        f"{BASE_URL}/{book_id}",
        json=book
    )

    print("\nUpdate Book:")
    print(response.status_code)
    print(response.json())


# Delete book
def delete_book(book_id):

    response = requests.delete(
        f"{BASE_URL}/{book_id}"
    )

    print("\nDelete Book:")
    print(response.status_code)
    print(response.json())


# Main menu
while True:

    print("\n===== BOOK MANAGEMENT CLIENT =====")
    print("1. Show All Books")
    print("2. Show One Book")
    print("3. Search Book")
    print("4. Filter by Category")
    print("5. Add New Book")
    print("6. Update Book")
    print("7. Delete Book")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        get_books()

    elif choice == "2":
        book_id = int(input("Enter Book ID: "))
        get_one_book(book_id)

    elif choice == "3":
        title = input("Enter Book Title: ")
        search_book(title)

    elif choice == "4":
        category = input("Enter Category: ")
        filter_category(category)

    elif choice == "5":
        add_book()

    elif choice == "6":
        book_id = int(input("Enter Book ID: "))
        update_book(book_id)

    elif choice == "7":
        book_id = int(input("Enter Book ID: "))
        delete_book(book_id)

    elif choice == "8":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
