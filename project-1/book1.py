"""
Book Management API - FastAPI Application
==========================================
A RESTful API for managing a collection of books with CRUD operations.

This is a beginner-friendly FastAPI project that demonstrates:
- GET requests (retrieve data)
- POST requests (create data)
- PUT requests (update data)
- DELETE requests (remove data)
- Path parameters and query parameters
- Pydantic models for data validation

"""

from fastapi import FastAPI
from fastapi.params import Body



app = FastAPI()  #let uvicron understand that we are creating a new application of fastapi

BOOKS = [
  {'title': 'Title One', 'author': 'Author One', 'category': 'science'},
  {'title': 'Title two', 'author': 'Author two', 'category': 'science'},
  {'title': 'Title three', 'author': 'Author three', 'category': 'history'},
  {'title': 'Title four', 'author': 'Author four', 'category': 'math'},
  {'title': 'Title five', 'author': 'Author five', 'category': 'math'},
  {'title': 'Title six', 'author': 'Author six', 'category': 'math'},
]

@app.get("/BOOKS")
async def read_all_books():
  return BOOKS



@app.get("/BOOKS/{book_title}")
async def read_book(book_title: str):
  for book in BOOKS:
    if book.get('title').casefold() == book_title.casefold():
      return book
  
@app.get("/BOOKS/")
async def read_book_by_category(category: str):
  books_to_return = []
  for book in BOOKS:
    if book.get('category').casefold() == category.casefold():
      books_to_return.append(book)
  return books_to_return

@app.get("/books/{book_author}/")
async def read_author_category_by_query(book_author: str, category: str):
  books_to_return = []
  for book in BOOKS:
    if book.get('author').casefold() == book_author.casefold() and book.get('category').casefold() == category.casefold():
      books_to_return.append(book)

  return books_to_return


@app.post("/BOOKS/create_book/")
async def create_book(new_book:Body()):
  BOOKS.append(new_book)

@app.put("/BOOKS/update_book")
async def update_book(update_book=Body()):
  for i in range(len(BOOKS)):
    if BOOKS[i].get('title').casefold() == update_book.get('title').casefold():
      BOOKS[i] = update_book   

@app.delete("/BOOKS/delete_book/{book_title}")
async def delete_book(book_title: str):
  for i in range(len(BOOKS)):
    if BOOKS[i].get('title').casefold() == book_title.casefold():
      del BOOKS[i]
      break


@app.get("/books/byauthor/{author}")
async def read_books_by_author_path(author: str):
  books_to_return = []
  for book in BOOKS:
    if book.get('author').casefold() == author.casefold():
      books_to_return.append(boook)
  return books_to_return