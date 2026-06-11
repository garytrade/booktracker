from fastapi import FastAPI, HTTPException
from models import Book
from database import books_collection
from bson import ObjectId

app = FastAPI()

# Helper function to format MongoDB document
def book_helper(book) -> dict:
    return {
        "id": str(book["_id"]),
        "title": book["title"],
        "author": book["author"],
        "genre": book["genre"],
        "status": book["status"],
        "rating": book["rating"],
        "description": book["description"]
    }

# GET all books
@app.get("/books")
def get_books():
    books = []
    for book in books_collection.find():
        books.append(book_helper(book))
    return books

# GET one book by id
@app.get("/books/{id}")
def get_book(id: str):
    book = books_collection.find_one({"_id": ObjectId(id)})
    if book:
        return book_helper(book)
    raise HTTPException(status_code=404, detail="Book not found")

# POST add a new book
@app.post("/books")
def add_book(book: Book):
    new_book = books_collection.insert_one(book.dict())
    created = books_collection.find_one({"_id": new_book.inserted_id})
    return book_helper(created)

# PUT update a book
@app.put("/books/{id}")
def update_book(id: str, book: Book):
    books_collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": book.dict()}
    )
    updated = books_collection.find_one({"_id": ObjectId(id)})
    if updated:
        return book_helper(updated)
    raise HTTPException(status_code=404, detail="Book not found")

# DELETE a book
@app.delete("/books/{id}")
def delete_book(id: str):
    books_collection.delete_one({"_id": ObjectId(id)})
    return {"message": "Book deleted successfully"}