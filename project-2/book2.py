from fastapi import FastAPI

app = FastAPI()  #uvicron understand that we are creating a new application of fastapi

class Book:
  id = int
  title = str
  author = str
  description = str
  rating = float

  def __init__(self, id, title, author, description, rating):
    self.id = id
    self.title = title
    self.author = author
    self.description = drsription
    self.rating = rating


BOOKS = []

@app.get("/books") # get request to read all books
async def read_all_books():
  return BOOKS