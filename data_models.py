from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Author(db.Model):
    __tablename__ = "authors"
    author_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String)
    birth_date = db.Column(db.String)
    date_of_death = db.Column(db.String)

    def __repr__(self):
        return f"Author {self.author_id: {self.name}}"

    def __str__(self):
        return f"Author: {self.name}, geboren: {self.birth_date}"


class Book(db.Model):
    __tablename__ = "books"
    book_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    author_id = db.Column(db.Integer, db.ForeignKey("authors.author_id"))
    isbn = db.Column(db.VARCHAR(13))
    title = db.Column(db.String(255), nullable=False)
    publication_year = db.Column(db.Integer)
    author = db.relationship(
        "Author", backref="books"
    )  # dient nur für die str-Funktion, um den author zu haben

    def __repr__(self):
        return f"Book {self.book_id: {self.title}}"

    def __str__(self):
        return f"'{self.title}' von {self.author.name}"
