from sqlalchemy import Column, String, Integer
from database import Base

class Aluguel(Base):  
    __tablename__= "aluguel"

    id_aluguel=  Column (Integer, primary_key=True, index= True)
    data_inicio = Column(String(100), nullable=False)
    data_fim = Column(String(100), nullable=False)
    valor_locacao = Column(String(100), nullable=False)
    status_contrato = Column(String(100), nullable=False)

