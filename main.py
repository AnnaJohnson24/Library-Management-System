import sqlite3

db = sqlite3.connect("library.db")
cur = db.cursor()
cur.execute("""CREATE TABLE IF NOT EXISTS books(
 id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, author TEXT,
 available INTEGER DEFAULT 1)""")
db.commit()

def add_book():
    title = input("Book title: ")
    author = input("Author: ")
    cur.execute("INSERT INTO books(title, author) VALUES(?, ?)", (title, author))
    db.commit()
    print("Book added.")

def view_books():
    for book in cur.execute("SELECT * FROM books"):
        print(book)

def borrow_book():
    book_id = input("Book ID: ")
    cur.execute("UPDATE books SET available=0 WHERE id=? AND available=1", (book_id,))
    db.commit()
    print("Book borrowed." if cur.rowcount else "Book not available.")

def return_book():
    book_id = input("Book ID: ")
    cur.execute("UPDATE books SET available=1 WHERE id=?", (book_id,))
    db.commit()
    print("Book returned." if cur.rowcount else "Book not found.")

while True:
    print("\n1.Add book  2.View books  3.Borrow  4.Return  5.Exit")
    choice = input("Choose: ")
    if choice == "1": add_book()
    elif choice == "2": view_books()
    elif choice == "3": borrow_book()
    elif choice == "4": return_book()
    elif choice == "5": break
    else: print("Invalid choice.")
db.close()
