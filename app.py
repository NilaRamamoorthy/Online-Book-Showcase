from flask import Flask, render_template

app = Flask(__name__)

@app.route("/books")
def books():
    # Sample data (can be empty to test the no-books case)
    books = [
        {"name": "The Alchemist", "author": "Paulo Coelho", "image": "book1.jpg"},
        {"name": "Atomic Habits", "author": "James Clear", "image": "book2.jpg"},
        {"name": "1984", "author": "George Orwell", "image": "book3.jpg"},
    ]
    return render_template("books.html", books=books)

if __name__ == "__main__":
    app.run(debug=False)
