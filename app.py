from flask import Flask, flash, redirect, render_template, request, session, url_for
from flask_sqlalchemy import SQLAlchemy
import os
from data_models import db, Author, Book


app = Flask(__name__)
app.secret_key = "key_for_exercises"
basedir = os.path.abspath(os.path.dirname(__file__))
app.config["SQLALCHEMY_DATABASE_URI"] = (
    f"sqlite:///{os.path.join(basedir, 'data/library.sqlite')}"
)
db.init_app(app)


with app.app_context():
    db.create_all()


@app.route("/", methods=["GET"])
def home():
    sort_by = request.args.get("sort")
    search = request.args.get("search")

    if sort_by == "author":
        book_list = db.session.query(Book).join(Author).order_by(Author.name).all()
    elif sort_by == "title":
        book_list = db.session.query(Book).order_by(Book.title).all()
    elif search:
        book_list = db.session.query(Book).filter(Book.title.like(f"%{search}%"))

    else:
        book_list = db.session.query(Book).all()
    return render_template("home.html", books=book_list)


@app.route("/add_author", methods=["GET"])
def get_author():
    return render_template("add_author.html")


@app.route("/add_author", methods=["POST"])
def add_author():
    name = request.form.get("author_name")
    birth = request.form.get("birth")
    death = request.form.get("death")

    author = Author(name=name, birth_date=birth, date_of_death=death)
    db.session.add(author)
    db.session.commit()
    flash("The author was successfully added!")
    return render_template("add_author.html")


@app.route("/add_book", methods=["GET"])
def get_book():
    author_list = db.session.query(Author.author_id, Author.name).all()
    return render_template("add_book.html", authors=author_list)


@app.route("/add_book", methods=["POST"])
def add_book():
    author_id = request.form.get("author_name")
    title = request.form.get("title")
    isbn = request.form.get("isbn")
    publication = request.form.get("publication")

    book = Book(
        author_id=author_id, isbn=isbn, title=title, publication_year=publication
    )
    db.session.add(book)
    db.session.commit()

    flash("Book was successfully added!")
    author_list = db.session.query(Author.author_id, Author.name).all()
    return render_template("add_book.html", authors=author_list)


@app.route("/delete_book/<int:book_id>", methods=["POST"])
def delete_book(book_id):
    author_id = (
        db.session.query(Book.author_id).filter(Book.book_id == book_id).scalar()
    )
    delete_book = db.session.query(Book).filter(Book.book_id == book_id).one()
    db.session.delete(delete_book)
    remaining_books = (
        db.session.query(Book)
        .filter(Book.author_id == author_id and Book.book_id != book_id)
        .first()
    )
    if not remaining_books:
        author = db.session.query(Author).filter(Author.author_id == author_id).one()
        db.session.delete(author)
    db.session.commit()
    flash("Book was successfully deleted!")
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
