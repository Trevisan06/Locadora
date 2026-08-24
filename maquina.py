from sqlalchemy import Column, String, Integer
from database import Base

class Maquina(Base):  
    __tablename__= "maquina"

    id_maquina =  Column (Integer, primary_key=True, index= True)
    nome = Column(String(100), nullable=False)
    categoria = Column(String(100), nullable=False)
    estado_conservacao = Column(String(100), nullable=False)
    valor_referencia = Column(String(100), nullable=False)
