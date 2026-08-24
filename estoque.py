from sqlalchemy import Column, String, Integer
from database import Base

class Estoque(Base):  
    __tablename__= "estoque"

    id_estoque =  Column (Integer, primary_key=True, index= True)
    quantidade_disponivel = Column(String(100), nullable=False)
    localizacao_deposito = Column(String(100), nullable=False)
    data_atualizacao = Column(String(100), nullable=False)
    status_estoque = Column(String(100), nullable=False)
