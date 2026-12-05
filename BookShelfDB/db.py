import sqlite3
import os
from contextlib import closing

# ---------------- SAFE DB PATH (IMPORTANT FOR EXE) ----------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "books.db")

# CR-4: every database operation in the app now goes through this module.
# _execute() opens the connection, commits and closes it in one place,
# instead of repeating connect/commit/close in every function.


def connect():
    return sqlite3.connect(DB_PATH)


def _execute(sql, params=()):
    """Run one SQL statement, commit, and return any rows."""
    with closing(connect()) as conn, conn:
        return conn.execute(sql, params).fetchall()


# ---------------- TABLE ----------------

_execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    author TEXT,
    genre TEXT,
    status TEXT,
    price REAL NOT NULL,
    favorite INTEGER DEFAULT 0
)
""")


# ---------------- CREATE ----------------

def addBook(name, author, genre, status, price):
    _execute("""
    INSERT INTO books (name, author, genre, status, price, favorite)
    VALUES (?, ?, ?, ?, ?, 0)
    """, (name, author, genre, status, price))


# ---------------- READ ----------------

def getBooks():
    return _execute("SELECT * FROM books")


# ---------------- UPDATE ----------------

def updateBook(book_id, name, author, genre, status, price):
    _execute("""
    UPDATE books
    SET name = ?, author = ?, genre = ?, status = ?, price = ?
    WHERE id = ?
    """, (name, author, genre, status, price, book_id))


def updateStatus(book_id, new_status):
    _execute("UPDATE books SET status = ? WHERE id = ?", (new_status, book_id))


def toggleFavorite(book_id):
    _execute("""
    UPDATE books
    SET favorite = CASE WHEN favorite = 1 THEN 0 ELSE 1 END
    WHERE id = ?
    """, (book_id,))


# ---------------- DELETE ----------------

def deleteBook(book_id):
    _execute("DELETE FROM books WHERE id = ?", (book_id,))


def deleteAllBooks():
    _execute("DELETE FROM books")


# ---------------- RESTORE (used by Undo and Load Backup) ----------------

def replaceAllBooks(rows):
    """Replace the whole table with the given rows in one transaction."""
    with closing(connect()) as conn, conn:
        conn.execute("DELETE FROM books")
        conn.executemany("INSERT INTO books VALUES (?, ?, ?, ?, ?, ?, ?)", rows)
