from fastapi import FastAPI
from services import get_documents_service, post_document_service, del_document_service


app = FastAPI()

@app.get("/documents")
def get_documents():
    return get_documents_service()

@app.post("/documents")
def post_document(document: dict):
    return post_document_service(document)

@app.delete("/documents/{document_id}")
def del_document(document_id: int):
    return del_document_service(document_id)