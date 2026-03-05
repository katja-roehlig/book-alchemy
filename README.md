# 📚 Book Alchemy

A personal library management system built with **Python**, **Flask**, and **SQLAlchemy (ORM)**. This project enables users to manage authors and their book collections within a relational SQLite database.

## ✨ Features

- **Author Management**: Add authors with biographical details. Integrated logic for "orphan removal" – authors are automatically deleted if their last remaining book is removed from the system.
- **Book Inventory**: Register books including ISBN, title, and publication year. 
- **Dynamic Cover Integration**: Automatic fetching and display of book covers via the **Open Library Covers API** based on the stored ISBN.
- **Search & Sort Functionality**: 
  - Keyword search within book titles.
  - Sorting the library by author names or book titles.
- **Modern Frontend**: 
  - design using CSS Flexbox.
  - Centralized layout system via **Jinja2 Template Inheritance** for consistent navigation across all pages.
 

## 🛠️ Tech Stack

- **Backend**: Python 3.x, Flask
- **Database**: SQLite3 & SQLAlchemy (ORM)
- **Frontend**: HTML5, CSS3 (Custom Styles), Jinja2 Templating
- **API**: Open Library (Covers)

## 🏗️ Project Structure

- `app.py`: The core application containing all routes (Search, Sort, Add, Delete).
- `data_models.py`: Definition of the database models (`Author` & `Book`) and their relationships.
- `static/css/`: Centralized stylesheet for the entire interface.
- `templates/`: 
    - `base.html`: The master layout skeleton.
    - `home.html`: Main library view
    - `add_author.html` & `add_book.html`: Forms for data entry.
