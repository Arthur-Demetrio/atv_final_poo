from models.usuario import Usuario


class Cliente(Usuario):
    """Cliente do sistema. O admin é o cliente com e-mail 'admin'."""

    def __init__(self, id, nome, email, fone, senha):
        super().__init__(id, nome, email, fone, senha)

    def is_admin(self):
        return self.get_email() == "admin"

    @staticmethod
    def from_json(dic):
        return Cliente(dic["id"], dic["nome"], dic["email"], dic["fone"],
                       dic.get("senha", "1234"))
