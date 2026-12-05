<p align="center">
  <img src="BookShelfDB/bookshelf.ico" width="50" style="vertical-align:middle">
  <h1 align="center">BookShelfDB</h1>
</p>


A simple desktop application to manage and track books using Python and SQLite.

<p align="center">
  <img src="https://img.shields.io/badge/python-3.10+-blue">
  <img src="https://img.shields.io/badge/license-MIT-green">
  <img src="https://img.shields.io/badge/status-stable-brightgreen">
  <img src="https://img.shields.io/badge/platform-windows%20%7C%20macOS-lightgrey">
</p>

## Download
Latest Release : https://github.com/laruellemarius/BookshelfDB/releases/tag/v1.0


## Screenshots

### Main interface
![Main UI](BookShelfDB/Screenshots/lightMode.png)

### Dark mode
![Dark mode](BookShelfDB/Screenshots/darkMode.png)


BookShelfDB

A simple desktop application to manage and track books using Python and SQLite.

Features :
- Add, edit, and delete books
- Track reading status
- Favorite system
- Search and sort functionality
- Dark mode
- Export, backup, and restore database
- Undo actions

The application uses a local SQLite database file:

books.db

It is created automatically on first launch.

Run the executable to use the app.


Notes :
- All data is stored locally
- No internet connection required
- Lightweight

## Run on macOS (from source)
1. Install Python 3.10+ from python.org (it includes Tkinter).
2. In Terminal: `cd BookShelfDB` and then `python3 main.py`.
3. Shortcuts use the Command key: Cmd+Z (Undo), Cmd+D (Dark mode).
