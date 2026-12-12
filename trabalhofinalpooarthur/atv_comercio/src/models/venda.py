from datetime import datetime


class Venda:
    FORMATO_DATA = "%d/%m/%Y %H:%M"

    # situações de um pedido
    CARRINHO = "Carrinho"
    REALIZADO = "Pedido realizado"
    ENVIADO = "Pedido enviado"
    ENTREGUE = "Pedido entregue"

    def __init__(self, id):
        self.set_id(id)
        self.set_data(datetime.now())
        self.set_carrinho(True)    # True = ainda é carrinho, False = venda finalizada
        self.set_total(0.0)
        self.set_id_cliente(0)
        self.set_situacao(Venda.CARRINHO)
        self.set_id_entregador(0)  # 0 = nenhum entregador atribuído
        self.set_nota(0)           # avaliação do cliente (0 = não avaliado, 1 a 5)
        self.set_comentario("")

    def get_id(self): return self.__id
    def get_data(self): return self.__data
    def get_carrinho(self): return self.__carrinho
    def get_total(self): return self.__total
    def get_id_cliente(self): return self.__id_cliente
    def get_situacao(self): return self.__situacao
    def get_id_entregador(self): return self.__id_entregador
    def get_nota(self): return self.__nota
    def get_comentario(self): return self.__comentario

    def set_id(self, id):
        if id < 0: raise ValueError("Id inválido")
        self.__id = id

    def set_data(self, data):
        self.__data = data

    def set_carrinho(self, carrinho):
        self.__carrinho = carrinho

    def set_total(self, total):
        if total < 0: raise ValueError("Total não pode ser negativo")
        self.__total = total

    def set_id_cliente(self, id_cliente):
        self.__id_cliente = id_cliente

    def set_situacao(self, situacao):
        if situacao not in (Venda.CARRINHO, Venda.REALIZADO, Venda.ENVIADO, Venda.ENTREGUE):
            raise ValueError("Situação inválida")
        self.__situacao = situacao

    def set_id_entregador(self, id_entregador):
        self.__id_entregador = id_entregador

    def set_nota(self, nota):
        if nota < 0 or nota > 5: raise ValueError("Nota deve estar entre 1 e 5")
        self.__nota = nota

    def set_comentario(self, comentario):
        self.__comentario = comentario

    def __str__(self):
        return (f"{self.__id} - {self.__data.strftime(Venda.FORMATO_DATA)} - "
                f"{self.__situacao} - R$ {self.__total:.2f} - "
                f"cliente: {self.__id_cliente} - entregador: {self.__id_entregador}")

    def to_json(self):
        return {"id": self.__id,
                "data": self.__data.strftime(Venda.FORMATO_DATA),
                "carrinho": self.__carrinho,
                "total": self.__total,
                "id_cliente": self.__id_cliente,
                "situacao": self.__situacao,
                "id_entregador": self.__id_entregador,
                "nota": self.__nota,
                "comentario": self.__comentario}

    @staticmethod
    def from_json(dic):
        v = Venda(dic["id"])
        v.set_data(datetime.strptime(dic["data"], Venda.FORMATO_DATA))
        v.set_carrinho(dic["carrinho"])
        v.set_total(dic["total"])
        v.set_id_cliente(dic["id_cliente"])
        padrao = Venda.CARRINHO if dic["carrinho"] else Venda.REALIZADO
        v.set_situacao(dic.get("situacao", padrao))
        v.set_id_entregador(dic.get("id_entregador", 0))
        v.set_nota(dic.get("nota", 0))
        v.set_comentario(dic.get("comentario", ""))
        return v
