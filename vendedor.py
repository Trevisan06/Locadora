from sqlalchemy import Column, String, Integer
from database import Base

class Vendedor(Base):  
    __tablename__= "vendedor"

    id_vendedor =  Column (Integer, primary_key=True, index= True)
    razao_social = Column(String(100), nullable=False)
    cnpj = Column(String(100), nullable=False)
    telefone = Column(String(100), nullable=False)
    endereco = Column(String(100), nullable=False)