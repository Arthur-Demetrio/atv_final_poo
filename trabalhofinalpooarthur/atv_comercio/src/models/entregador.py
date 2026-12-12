from models.usuario import Usuario


class Entregador(Usuario):
    """Entregador: especializa Usuario com o veículo usado nas entregas."""

    def __init__(self, id, nome, email, fone, senha, veiculo):
        super().__init__(id, nome, email, fone, senha)
        self.set_veiculo(veiculo)

    def get_veiculo(self): return self.__veiculo

    def set_veiculo(self, veiculo):
        if veiculo.strip() == "": raise ValueError("Veículo não pode ser vazio")
        self.__veiculo = veiculo

    def __str__(self):
        return super().__str__() + f" - veículo: {self.__veiculo}"

    def to_json(self):
        dic = super().to_json()
        dic["veiculo"] = self.__veiculo
        return dic

    @staticmethod
    def from_json(dic):
        return Entregador(dic["id"], dic["nome"], dic["email"], dic["fone"],
                          dic["senha"], dic["veiculo"])
