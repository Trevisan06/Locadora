from sqlalchemy import Column, String, Integer
from database import Base

class Anuncio_Recommerce(Base):  
    __tablename__= "anuncio_recommerce"

    id_anuncio = Column (Integer, primary_key=True, index= True)
    data_publicacao = Column(String(100), nullable=False)   
    preco_anunciado = Column(String(100), nullable=False)  
    descricao_estado = Column(String(100), nullable=False)   
    fotos_url = Column(String(1000), nullable=False) 
