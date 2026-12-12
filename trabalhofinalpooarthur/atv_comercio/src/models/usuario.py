class Usuario:
    """Classe base para os usuários do sistema (Cliente e Entregador)."""

    def __init__(self, id, nome, email, fone, senha):
        self.set_id(id)
        self.set_nome(nome)
        self.set_email(email)
        self.set_fone(fone)
        self.set_senha(senha)

    # ---------- get / set ----------
    def get_id(self): return self.__id
    def get_nome(self): return self.__nome
    def get_email(self): return self.__email
    def get_fone(self): return self.__fone
    def get_senha(self): return self.__senha

    def set_id(self, id):
        if id < 0: raise ValueError("Id inválido")
        self.__id = id

    def set_nome(self, nome):
        if nome.strip() == "": raise ValueError("Nome não pode ser vazio")
        self.__nome = nome

    def set_email(self, email):
        if email.strip() == "": raise ValueError("E-mail não pode ser vazio")
        self.__email = email

    def set_fone(self, fone):
        self.__fone = fone

    def set_senha(self, senha):
        if senha == "": raise ValueError("Senha não pode ser vazia")
        self.__senha = senha

    # ---------- ToString ----------
    def __str__(self):
        return f"{self.__id} - {self.__nome} - {self.__email} - {self.__fone}"

    # ---------- dicionário ----------
    def to_json(self):
        return {"id": self.__id, "nome": self.__nome, "email": self.__email,
                "fone": self.__fone, "senha": self.__senha}
