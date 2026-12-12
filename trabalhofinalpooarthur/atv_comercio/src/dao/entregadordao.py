from dao.dao import DAO
from models.entregador import Entregador


class EntregadorDAO(DAO):
    arquivo = "entregadores.json"
    classe = Entregador
    objetos = []
