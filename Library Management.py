class Library:
    def __init__(self, name):
        self.name = name
        self.books = {}
        self.borrowed_books = {}

    def add_book(self, title, quantity):
        self.books[title] = self.books.get(title, 0) + quantity
        print(f"Added {quantity} copies of '{title}' to the library.")

    def display_books(self):
        print(f"\nBooks available in {self.name}:")
        for title, quantity in self.books.items():
            print(f"  - {title}: {quantity} copies")
        if not self.books:
            print("  No books available.")

    def borrow_book(self, title, user):
        if self.books.get(title, 0) > 0:
            self.books[title] -= 1
            self.borrowed_books.setdefault(user, []).append(title)
            print(f"'{title}' has been borrowed by {user}.")
        else:
            print(f"Sorry, '{title}' is not available right now.")

    def return_book(self, title, user):
        if user in self.borrowed_books and title in self.borrowed_books[user]:
            self.borrowed_books[user].remove(title)
            self.books[title] = self.books.get(title, 0) + 1
            print(f"'{title}' has been returned by {user}.")
        else:
            print(f"{user} did not borrow '{title}'.")


if __name__ == "__main__":
    library = Library("City Library")
    library.add_book("Python Programming", 5)
    library.add_book("Data Science Handbook", 3)
    library.display_books()
    library.borrow_book("Python Programming", "Alice")
    library.borrow_book("Data Science Handbook", "Bob")
    library.display_books()
    library.return_book("Python Programming", "Alice")
    library.return_book("Data Science Handbook", "Bob")
    library.display_books()
