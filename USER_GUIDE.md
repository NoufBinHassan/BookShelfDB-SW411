# BookShelfDB – User Guide

BookShelfDB is a small desktop app for keeping a list of your books. You can add, edit and delete books, mark favourites and track your reading status. The list is saved in a local SQLite database.

## How to run from source
1. Install Python 3.10 or later. Tkinter is included with the python.org installer.
2. Open a terminal in the `BookShelfDB` folder.
3. Run `python3 main.py` (on Windows: `python main.py`).

The database file `books.db` is created next to `main.py` the first time the app runs.

## How to use
| To… | Do this |
|---|---|
| Add a book | Fill in Name, Author, Genre, Status and Price, then click **Add** |
| Edit a book | Select it in the table, type the new values, click **Edit** |
| Change only the status | Select the book, choose a status, click **Status** |
| Mark a favourite | Select the book and click **Fav** (★ / ☆) |
| Delete a book | Select it and click **Delete** |
| Search | Type in the Search box (the table filters on the next refresh) |
| Dark mode | Click **Dark** or press Ctrl+D |
| Undo | Edit → Undo, or Ctrl+Z |
| Export / backup | File → Export CSV, Save Backup (.json) or Load Backup |
| Delete everything | File → Reset Database |

## Files
- `main.py`: the window, buttons, table, menus and actions.
- `db.py`: all functions that read and write the `books` table.
