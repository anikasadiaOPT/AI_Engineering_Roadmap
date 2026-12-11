class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def find_book(self, title):
        for b in self.books:
            if b.title.lower() == title.lower():
                return b
        return None

    def borrow(self, title):
        book = self.find_book(title)              # fix 1: correct method name
        if book is None:
            print(f"Book '{title}' not found in the library.")
        elif book.is_borrowed:
            print(f"Book '{book.title}' is already borrowed.")   # fix 4: book.title
        else:
            book.is_borrowed = True
            print(f"You have borrowed '{book.title}'.")

    def return_book(self, title):                 # fix 3: missing method
        book = self.find_book(title)
        if book is None:
            print(f"Book '{title}' not found in the library.")
        elif not book.is_borrowed:
            print(f"Book '{book.title}' was not borrowed.")
        else:
            book.is_borrowed = False
            print(f"You have returned '{book.title}'.")

    def show_available(self):                     # fix 2: name matches the call
        available_books = [b for b in self.books if not b.is_borrowed]
        if not available_books:
            print("No books available.")
        else:
            print("Available books:")
            for b in available_books:
                print(f"- {b.title} by {b.author}")


lib = Library()
lib.add_book(Book("The Great Gatsby", "F. Scott Fitzgerald"))
lib.add_book(Book("Padma Nadir Majhi", "Manik Bandopadhyay"))

lib.borrow("The Great Gatsby")
lib.borrow("The Great Gatsby")
lib.borrow("Harry Potter")
lib.show_available()
lib.return_book("The Great Gatsby")
lib.return_book("Padma Nadir Majhi")
lib.show_available()