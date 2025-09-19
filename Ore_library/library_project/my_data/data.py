# my_data/data.py - This will handle data storage

books = []

def add_book(title):
    books.append({"Title": title, "available":True})

def get_books():
    return books