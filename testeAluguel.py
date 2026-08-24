from database import SessionLocal
from aluguel import Aluguel  
session = SessionLocal()

novo_aluguel = Aluguel(
    id_aluguel= 1,
    data_inicio="2010",
    data_fim="2011",
    valor_locacao="2010",
    status_contrato="Locado",
)
session.add(novo_aluguel)
session.commit()
print("Aluguel inserido!")

session.close()

 