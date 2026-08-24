from sqlalchemy import Column, String, Integer
from database import Base

class Manutencao(Base):  
    __tablename__= "manutencao"

    id_manutencao =  Column (Integer, primary_key=True, index= True)
    data_manutencao = Column(String(100), nullable=False)
    tipo_servico = Column(String(100), nullable=False)
    custo = Column(String(100), nullable=False)
    status_tecnico = Column(String(100), nullable=False)
