from sqlalchemy import Column, String, Integer
from database import Base

class Cidade(Base):  
    __tablename__= "cidade"

    id_cidade =  Column (Integer, primary_key=True, index= True)
    nome_cidade = Column(String(100), nullable=False)
    estado = Column(String(100), nullable=False)
    regiao = Column(String(100), nullable=False)
    cep_base = Column(String(100), nullable=False)