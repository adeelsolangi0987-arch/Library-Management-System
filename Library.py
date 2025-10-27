
import pickle
from Book import Book
from User import User

class Library:
    def __init__(self):
        
        self.books = self.load_data("books.pkl")
        self.users = self.load_data("users.pkl")

        
        if not self.books:
            self.books = [
                Book(1, "Harry Potter and the Sorcerer's Stone", "J.K. Rowling", 5),
                Book(2, "The Hobbit", "J.R.R. Tolkien", 3),
                Book(3, "1984", "George Orwell", 4),
                Book(4, "To Kill a Mockingbird", "Harper Lee", 2)
            ]
            self.save_data("books.pkl", self.books)  # Save these books to file

        # If no users found, add one default user
        if not self.users:
            self.users = [User(1, "Alice")]
            self.save_data("users.pkl", self.users)

    # ---------- Book and User Management ----------
    def add_book(self, book):
        """Add a new book and save permanently"""
        self.books.append(book)
        self.save_data("books.pkl", self.books)
        print(f"Book '{book.title}' added and saved successfully!")

    def list_books(self):
        """Show all books available in the library"""
        if not self.books:
            print("No books available.")
        else:
            for book in self.books:
                book.display_book_info()

    def search_book_by_title(self, title):
        """Search books by title (case-insensitive)"""
        return [book for book in self.books if title.lower() in book.title.lower()]

    def register_user(self, user):
        """Register a new user and save permanently"""
        if any(u.user_id == user.user_id for u in self.users):
            print("User ID already exists!")
        else:
            self.users.append(user)
            self.save_data("users.pkl", self.users)
            print(f"User {user.name} registered successfully and saved!")

    # ---------- Borrow & Return ----------
    def borrow_book(self, user_id, book_id):
        """Allow a user to borrow a book if available"""
        # Find user and book using their IDs
        user = next((u for u in self.users if u.user_id == user_id), None)
        book = next((b for b in self.books if b.book_id == book_id), None)

        if user and book:
            user.borrow_book(book)  # Borrow the book
            # Save updated data
            self.save_data("books.pkl", self.books)
            self.save_data("users.pkl", self.users)
        else:
            print("Invalid User ID or Book ID.")

    def return_book(self, user_id, book_id):
        """Allow a user to return a borrowed book"""
        user = next((u for u in self.users if u.user_id == user_id), None)
        book = next((b for b in self.books if b.book_id == book_id), None)

        if user and book:
            user.return_book(book)  # Return the book
            # Save updated data
            self.save_data("books.pkl", self.books)
            self.save_data("users.pkl", self.users)
        else:
            print("Invalid User ID or Book ID.")

    # ---------- Pickle Save & Load ----------
    def save_data(self, filename, data):
        """Save any object (books/users) to file using pickle"""
        with open(filename, "wb") as f:
            pickle.dump(data, f)

    def load_data(self, filename):
        """Load data from a pickle file, return empty list if not found"""
        try:
            with open(filename, "rb") as f:
                return pickle.load(f)
        except FileNotFoundError:
            return []


# ---------- MAIN PROGRAM ----------
def main():
    library = Library()  # Create library object

    while True:
        # Display menu options
        print("\n Library Management System ")
        print("1. View All Books")
        print("2. Add Book")
        print("3. Search Book by Title")
        print("4. Register User")
        print("5. Borrow Book")
        print("6. Return Book")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            library.list_books()

        elif choice == '2':
            # Get book details from user
            book_id = int(input("Enter Book ID: "))
            title = input("Enter Title: ")
            author = input("Enter Author: ")
            quantity = int(input("Enter Quantity: "))
            library.add_book(Book(book_id, title, author, quantity))

        elif choice == '3':
            # Search book by title
            title = input("Enter Title to Search: ")
            results = library.search_book_by_title(title)
            if results:
                for book in results:
                    book.display_book_info()
            else:
                print("No matching books found.")

        elif choice == '4':
            # Register a new user
            user_id = int(input("Enter User ID: "))
            name = input("Enter User Name: ")
            library.register_user(User(user_id, name))

        elif choice == '5':
            # Borrow a book
            user_id = int(input("Enter User ID: "))
            book_id = int(input("Enter Book ID to Borrow: "))
            library.borrow_book(user_id, book_id)

        elif choice == '6':
            # Return a book
            user_id = int(input("Enter User ID: "))
            book_id = int(input("Enter Book ID to Return: "))
            library.return_book(user_id, book_id)

        elif choice == '7':
            # Exit program
            print(" Exiting... All data saved permanently. ")
            break

        else:
            print("Invalid choice! Try again.")


# Run the program
if __name__ == "__main__":
    main()
