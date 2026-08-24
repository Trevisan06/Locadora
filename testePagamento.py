from database import SessionLocal
from classes import pagamento  
session = SessionLocal()

novo_pagamento = pagamento(
    id_pagamento=1,
    valor="18981.89",
    forma_pagamento="cartão",
    data_pagamento="2010",
    status_pagamento="Pago",
)
session.add(novo_pagamento)
session.commit()
print("Pagamento inserido!")

session.close()