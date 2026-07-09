from database import Base
from sqlalchemy import Column, Integer, String 

class DocumentModel(Base):
    __tablename__ = "documents"
    id = Column(Integer, primary_key= True)
    title = Column(String, nullable= False)
    subject = Column(String, nullable= False)
    document_type = Column(String, nullable= False)
    file_url = Column(String, nullable= False)
    