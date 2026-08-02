from fastapi import FastAPI,status,HTTPException
from schemas import BookResponse,BookCreate
app=FastAPI()
books_db=[{
    "id":1,
  "title": "Dế Mèn Phiêu Lưu Ký",
  "author": "Tô Hoài",
  "price": 45000,
  "pages": 200
},
          {
    "id": 2,
    "title": "Nhà Giả Kim",
    "author": "Paulo Coelho",
    "price": 1988,
    "pages": 300
}
]
@app.post("/api/v1/books",response_model=BookResponse)
def add_books(book:BookCreate):
    new_book={
        'id':len(books_db),
        'title':book.title,
        'author':book.author,
        'price':book.price,
        'pages':book.pages
    }
    books_db.append(new_book)
    return new_book
@app.get("/api/v1/books")
def show_all():
    return books_db
@app.get("/api/v1/books/{book_id}",response_model=BookResponse)
def get_books_by_id(id:int):
    for b in books_db:
        if id==b['id']:
            return b
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Không tồn tại")
@app.put("/api/v1/books/{book_id}",response_model=BookResponse)
def update_book(book_id:int,book:BookCreate):
    for b in books_db:
            if book_id==b['id']:
                b['title'] = book.title
                b['author'] = book.author
                b['price'] = book.price
                b['pages'] = book.pages
                return b
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Không tồn tại")
@app.delete("/api/v1/books/{book_id}")
def delete_book(book_id:int):
    for b in books_db:
            if book_id==b['id']:
                books_db.remove(b)
                return {"message": f"Đã xoá sách có id: {book_id}"}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Không tồn tại")