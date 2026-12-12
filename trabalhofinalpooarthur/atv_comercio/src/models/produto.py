class Produto:
    def __init__(self, id, descricao, preco, estoque, id_categoria=0, foto=""):
        self.set_id(id)
        self.set_descricao(descricao)
        self.set_preco(preco)
        self.set_estoque(estoque)
        self.set_id_categoria(id_categoria)
        self.set_foto(foto)

    def get_id(self): return self.__id
    def get_descricao(self): return self.__descricao
    def get_preco(self): return self.__preco
    def get_estoque(self): return self.__estoque
    def get_id_categoria(self): return self.__id_categoria
    def get_foto(self): return self.__foto

    def set_id(self, id):
        if id < 0: raise ValueError("Id inválido")
        self.__id = id

    def set_descricao(self, descricao):
        if descricao == "": raise ValueError("Descrição não pode ser vazia")
        self.__descricao = descricao

    def set_preco(self, preco):
        if preco < 0: raise ValueError("Preço não pode ser negativo")
        self.__preco = preco

    def set_estoque(self, estoque):
        if estoque < 0: raise ValueError("Estoque não pode ser negativo")
        self.__estoque = estoque

    def set_id_categoria(self, id_categoria):
        self.__id_categoria = id_categoria

    def set_foto(self, foto):
        # nome do arquivo da imagem salvo em data/fotos ("" = sem foto)
        self.__foto = foto

    def __str__(self):
        return (f"{self.__id} - {self.__descricao} - R$ {self.__preco:.2f} - "
                f"estoque: {self.__estoque} - categoria: {self.__id_categoria}")

    def to_json(self):
        return {"id": self.__id, "descricao": self.__descricao,
                "preco": self.__preco, "estoque": self.__estoque,
                "id_categoria": self.__id_categoria,
                "foto": self.__foto}

    @staticmethod
    def from_json(dic):
        return Produto(dic["id"], dic["descricao"], dic["preco"],
                       dic["estoque"], dic["id_categoria"],
                       dic.get("foto", ""))
