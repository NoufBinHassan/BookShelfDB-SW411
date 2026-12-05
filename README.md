<p align="center">
  <img src="BookShelfDB/bookshelf.ico" width="50" style="vertical-align:middle">
  <h1 align="center">BookShelfDB</h1>
</p>

A simple desktop application to manage and track books, built with Python, Tkinter and SQLite.

<p align="center">
  <img src="https://img.shields.io/badge/python-3.10+-blue">
  <img src="https://img.shields.io/badge/license-MIT-green">
  <img src="https://img.shields.io/badge/platform-windows%20%7C%20macOS-lightgrey">
</p>

> **SW 411 – Software Maintenance and Evolution (PNU, 2026).**
> This repository is a maintained version of the open-source project
> [laruellemarius/book-manager-desktop](https://github.com/laruellemarius/book-manager-desktop) (MIT licence).
> Team: Nouf, Ghalia, Ajwan and Lujain.

## Features
- Add, edit and delete books (name, author, genre, status, price)
- Track reading status and mark favourites
- Live search
- Dark mode
- Export to CSV, save and load a JSON backup, reset the database
- Undo (up to 20 steps)

## How to run
1. Install Python 3.10 or later from python.org (Tkinter is included).
2. Open a terminal and run:
   ```
   cd BookShelfDB
   python3 main.py
   ```
   On Windows use `python main.py`.

The database file `books.db` is created next to `main.py` on first launch. All data stays on your computer.

Full instructions: **[User Guide](USER_GUIDE.md)**.

## Shortcuts
| Action | Windows / Linux | macOS |
|---|---|---|
| Undo | Ctrl+Z | Cmd+Z |
| Dark mode | Ctrl+D | Cmd+D |

## Maintenance work (SW 411)
Each change request was made on its own branch and merged into `main`.
The original code is tagged `before-maintenance`.

| CR | Type | Branch | Change |
|---|---|---|---|
| CR-1 | Corrective | `cr1-fix-undo` | Undo now works; Undo, Load Backup and Reset use the same database file as `db.py` |
| CR-2 | Adaptive | `cr2-macos-support` | Command-key shortcuts on macOS; ttk buttons so dark mode works on macOS |
| CR-3 | Perfective | `cr3-live-search-and-fill` | Search filters while typing; selecting a book fills the form |
| CR-4 | Preventive | `cr4-refactor-db-access` | All database code in `db.py` behind one helper; removed unused code |

## Project structure
```
BookShelfDB/
├── main.py   # window, buttons, table, menus and actions
└── db.py     # all database access (SQLite)
USER_GUIDE.md # how to use the app
```

## Screenshots (original version)
![Main UI](BookShelfDB/Screenshots/lightMode.png)
![Dark mode](BookShelfDB/Screenshots/darkMode.png)

## Credits
Original app by [Marius Laruelle](https://github.com/laruellemarius) – MIT licence (see `LICENSE`).
