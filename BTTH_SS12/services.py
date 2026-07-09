from sqlalchemy.orm import Session
from fastapi import HTTPException, status, Depends
from models import DocumentModel
from database import get_db
from schemas import DocumentCreate


def get_documents_service(db: Session = Depends(get_db)):
    return db.query(DocumentModel).all()

def post_document_service(document: DocumentCreate, db: Session = Depends(get_db)):
    new_document = DocumentModel(
        title = document.title,
        subject = document.subject,
        document_type = document.document_type,
        file_url = document.file_url
    )

    db.commit()
    db.refresh(new_document)

    return{
        "message": "Them tai lieu thanh cong",
        "data": new_document
    }

def del_document_service(document_id: int, db: Session = Depends(get_db)):
    document = db.query(DocumentModel).filter(DocumentModel.id == document_id).first()

    if document is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="khong tim thay ma tai lieu"
        )
    
    db.delete(document)
    db.commit()

    return{
        "message": "xoa tai lieu thanh cong",
        "data": document
    }
    

