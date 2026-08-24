from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import SessionLocal
from aluguel import Aluguel
from pagamento import Pagamento
from anuncio import Anuncio_Recommerce
from venda import Venda
from manutencao import Manutencao
from estoque import Estoque
from maquina import Maquina
from vendedor import Vendedor
from cidade import Cidade

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)
@app.get("/aluguel")
def listarAluguel():
    session = SessionLocal()
    aluguels = session.query(Aluguel).all()
    resultado = [{"id_aluguel": i.id_aluguel, "data_inicio": i.data_inicio, "data_fim":   i.data_fim,"valor_locacao": i.valor_locacao, "status_contrato": i.status_contrato} 
                 for i in aluguels]
    session.close()
    return resultado

@app.get("/pagamento")
def listarPagamento():
    session = SessionLocal()
    pagamentinho = session.query(Pagamento).all()
    resultado = [{"id_pagamento": i.id_pagamento, "valor": i.valor, "forma_pagamento":   i.forma_pagamento,"data_pagamento": i.data_pagamento, "status_pagamento": i.status_pagamento}
                 for i in pagamentinho]
    session.close()
    return resultado

@app.get("/anunciorecommerce")
def listarAnuncio():
    session = SessionLocal()
    anuncioa = session.query(Anuncio_Recommerce).all()
    resultado = [{" id_anuncio": i.id_anuncio, "data_publicacao": i.data_publicacao, "preco_anunciado":   i.preco_anunciado,"descricao_estado": i.descricao_estado, "fotos_url": i.fotos_url} 
                 for i in anuncioa]
    session.close()
    return resultado

@app.get("/venda")
def listarVenda():
    session = SessionLocal()
    gu = session.query(Venda).all()
    resultado = [{" id_venda": i.id_venda, "data_venda": i.data_venda, "valor_total":   i.valor_total,"forma_entrega": i.forma_entrega, "status_venda": i.status_venda} 
                 for i in gu]
    session.close()
    return resultado

@app.get("/manutencao")
def listarVenda():
    session = SessionLocal()
    pu = session.query(Manutencao).all()
    resultado = [{" id_manutencao": i.id_manutencao, "data_manutencao": i.data_manutencao, "tipo_servico":   i.tipo_servico,"custo": i.custo, "status_tecnico": i.status_tecnico} 
                 for i in pu]
    session.close()
    return resultado

@app.get("/estoque")
def listarEstoque():
    session = SessionLocal()
    ass = session.query(Estoque).all()
    resultado = [{" id_estoque": i.id_estoque, "quantidade_disponivel": i.quantidade_disponivel, "localizacao_deposito":   i.localizacao_deposito,"data_atualizacao": i.data_atualizacao, "status_estoque": i.status_estoque} 
                 for i in ass]
    session.close()
    return resultado

@app.get("/maquina")
def listarMaquina():
    session = SessionLocal()
    ty = session.query(Maquina).all()
    resultado = [{" id_maquina": i.id_maquina, "nome": i.nome, "categoria":   i.categoria,"estado_conservacao": i.estado_conservacao, "valor_referencia": i.valor_referencia} 
                 for i in ty]
    session.close()
    return resultado

@app.get("/vendedor")
def listarVendedor():
    session = SessionLocal()
    tya = session.query(Vendedor).all()
    resultado = [{" id_vendedor": i.id_vendedor, "razao_social": i.razao_social, "cnpj":   i.cnpj,"telefone": i.telefone, "endereco": i.endereco} 
                 for i in tya]
    session.close()
    return resultado

@app.get("/cidade")
def listarCidade():
    session = SessionLocal()
    tyaa = session.query(Cidade).all()
    resultado = [{" id_cidade": i.id_cidade, "nome_cidade": i.nome_cidade, "estado":   i.estado,"regiao": i.regiao, "cep_base": i.cep_base} 
                 for i in tyaa]
    session.close()
    return resultado



    