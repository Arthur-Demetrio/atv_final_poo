from dao.dao import DAO
from models.avaliacao import Avaliacao


class AvaliacaoDAO(DAO):
    arquivo = "avaliacoes.json"
    classe = Avaliacao
    objetos = []
