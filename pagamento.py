from sqlalchemy import Column, String, Integer
from database import Base

class Pagamento(Base):  
    __tablename__= "pagamento"

    id_pagamento =  Column (Integer, primary_key=True, index= True)
    valor = Column(String(100), nullable=False)
    forma_pagamento = Column(String(100), nullable=False)
    data_pagamento = Column(String(100), nullable=False)
    status_pagamento = Column(String(100), nullable=False)
