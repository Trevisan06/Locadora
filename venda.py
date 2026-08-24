from sqlalchemy import Column, String, Integer
from database import Base

class Venda(Base):  
    __tablename__= "venda"

    id_venda=  Column (Integer, primary_key=True, index= True)
    data_venda = Column(String(100), nullable=False)
    valor_total = Column(String(100), nullable=False)
    forma_entrega = Column(String(100), nullable=False)
    status_venda = Column(String(100), nullable=False)
