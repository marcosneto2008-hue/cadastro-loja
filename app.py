from datetime import datetime 
from sqlalchemy import (
    column, integer, string, foreingkey, datetime, numeric, checkconstra

)
from sqlalchemy orm import declarative_base, relationship 
from sqlalchemy import create_engine
from sqlachemy orm import sessionmaker

#base para criar  as tabelas como bancos de dados

base = declarative_base

# ----------------  MODELS ---------------

class clientes(base)
    __tablename__ = "cliente"

    id = column(Integer, primary_key=True)
    nome = column(String(120), nullable=False)
    email = column(String(22), nullable=False)
    telefone - Column(String(15), nullable=False)


pedidos = relationship("Pedido", back_populates="clientes", cascade="all, delete-orphan")

def__repr__(self):
return f"<Clienteid={self.id}, nome do cliente=(self.nome), email do cliente=(self.email!r)>"


import time


class MemcachedSimulado:
    def __init__(self):  # Corrigido para __init__
        self.cache = {}

    def set(self, chave, valor, ttl_segundos):
        """Armazena o valor com um tempo de vida (TTL)"""
        expira_em = time.time() + ttl_segundos
        self.cache[chave] = (valor, expira_em)
        print(f"[SET] Chave '{chave}' armazenada com TTL de {ttl_segundos}s")

    def get(self, chave):
        """Recupera o valor se ainda estiver válido"""
        if chave in self.cache:
            valor, expira_em = self.cache[chave]
            if time.time() < expira_em:
                print(f"[GET] Valor encontrado: {valor}")
                return valor
            else:
                print(f"[EXPIRED] Chave '{chave}' expirou.")
                del self.cache[chave]
        print(f"[MISS] Chave '{chave}' não encontrada.")
        return None

if __name__ == "__main__":

    print("=== Simulação de Memcached com TTL ===\n")

    cache = MemcachedSimulado()

    # Simulação automática
    chave = "usuario"
    valor = "Douglas"
    ttl = 5

    print(f"Armazenando chave '{chave}' com valor '{valor}' e TTL = {ttl}s\n")

    cache.set(chave, valor, ttl)
    time.sleep(1)
    cache.get(chave)

    print("\nAguardando expiração do cache...")
    time.sleep(ttl + 1)

    cache.get(chave)

    print("\n=== Fim da simulação ===")

    def get_engine(db_url): str = ("sqlite://loja_jogos.db"):
    return create_engime(db_url, echo=False, future=True)

def create_session
