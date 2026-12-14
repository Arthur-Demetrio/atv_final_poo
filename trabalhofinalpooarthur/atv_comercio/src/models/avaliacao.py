from datetime import datetime


class Avaliacao:
    """Avaliação (1 a 5 estrelas) que um cliente dá a um produto que comprou."""
    FORMATO_DATA = "%d/%m/%Y %H:%M"

    def __init__(self, id, nota, comentario=""):
        self.set_id(id)
        self.set_nota(nota)
        self.set_comentario(comentario)
        self.set_data(datetime.now())
        self.set_id_produto(0)
        self.set_id_cliente(0)

    def get_id(self): return self.__id
    def get_nota(self): return self.__nota
    def get_comentario(self): return self.__comentario
    def get_data(self): return self.__data
    def get_id_produto(self): return self.__id_produto
    def get_id_cliente(self): return self.__id_cliente

    def set_id(self, id):
        if id < 0: raise ValueError("Id inválido")
        self.__id = id

    def set_nota(self, nota):
        if nota < 1 or nota > 5: raise ValueError("Nota deve estar entre 1 e 5")
        self.__nota = nota

    def set_comentario(self, comentario):
        self.__comentario = comentario.strip()

    def set_data(self, data):
        self.__data = data

    def set_id_produto(self, id_produto):
        self.__id_produto = id_produto

    def set_id_cliente(self, id_cliente):
        self.__id_cliente = id_cliente

    def __str__(self):
        return (f"{self.__id} - {self.__nota} estrela(s) - produto: {self.__id_produto} - "
                f"cliente: {self.__id_cliente} - {self.__data.strftime(Avaliacao.FORMATO_DATA)}")

    def to_json(self):
        return {"id": self.__id, "nota": self.__nota, "comentario": self.__comentario,
                "data": self.__data.strftime(Avaliacao.FORMATO_DATA),
                "id_produto": self.__id_produto, "id_cliente": self.__id_cliente}

    @staticmethod
    def from_json(dic):
        a = Avaliacao(dic["id"], dic["nota"], dic.get("comentario", ""))
        a.set_data(datetime.strptime(dic["data"], Avaliacao.FORMATO_DATA))
        a.set_id_produto(dic["id_produto"])
        a.set_id_cliente(dic["id_cliente"])
        return a
