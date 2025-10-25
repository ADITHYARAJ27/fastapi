from fastapi import FastAPI

app = FastAPI()  #uvicron understand that we are creating a new application of fastapi

BOOKS = []

@app.get("/BOOKS") # get request to read all books
async def read_all_books():
  return BOOKS