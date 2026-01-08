from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
import requests
import models, schemas, database


models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Library Cloud API - Junior Portfolio")


def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home():
    return {"message": "API Online! Acesse /docs para a documentação."}


@app.post("/books/import/{isbn}", response_model=schemas.Book)
def import_book(isbn: str, db: Session = Depends(get_db)):
    
    url = f"https://www.googleapis.com/books/v1/volumes?q=isbn:{isbn}"
    response = requests.get(url).json()
    
    if "items" not in response:
        raise HTTPException(status_code=404, detail="Livro não encontrado no Google Books")
    
    info = response["items"][0]["volumeInfo"]
    
    
    new_book = models.Book(
        title=info.get("title"),
        author=", ".join(info.get("authors", ["Desconhecido"])),
        isbn=isbn,
        description=info.get("description", "")
    )
    
    
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book

@app.get("/books/", response_model=list[schemas.Book])
def list_books(db: Session = Depends(get_db)):
    return db.query(models.Book).all()