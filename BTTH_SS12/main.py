from fastapi import FastAPI, HTTPException, status, Depends
from services import get_documents_service, post_document_service, del_document_service
from schemas import DocumentCreate
from sqlalchemy.orm import Session
from database import Base, engine, get_db

Base.metadata.create_all(bind=engine)
app = FastAPI()

@app.get("/documents")
def get_documents(db: Session = Depends(get_db)):
    return get_documents_service(db)

@app.post("/documents", status_code=status.HTTP_201_CREATED)
def post_document(document: DocumentCreate, db: Session =Depends(get_db)):
    return post_document_service(document, db)

@app.delete("/documents/{document_id}")
def del_document(document_id: int, db: Session = Depends(get_db)):
    return del_document_service(document_id, db)
