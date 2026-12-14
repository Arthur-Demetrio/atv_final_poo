# Camada de serviço: a UI chama o Service, o Service usa os modelos e os DAOs
import os
import uuid
from datetime import datetime

from models.cliente import Cliente
from models.entregador import Entregador
from models.categoria import Categoria
from models.produto import Produto
from models.venda import Venda
from models.vendaitem import VendaItem
from models.avaliacao import Avaliacao
from dao.dao import PASTA_DADOS
from dao.clientedao import ClienteDAO
from dao.entregadordao import EntregadorDAO
from dao.categoriadao import CategoriaDAO
from dao.produtodao import ProdutoDAO
from dao.vendadao import VendaDAO
from dao.vendaitemdao import VendaItemDAO
from dao.avaliacaodao import AvaliacaoDAO

PASTA_FOTOS = os.path.join(PASTA_DADOS, "fotos")


class Service:
    # ================= Login / conta =================
    @staticmethod
    def admin_criar():
        # garante que o usuário admin (e-mail "admin", senha "admin") exista
        for c in ClienteDAO.Listar():
            if c.get_email() == "admin": return
        ClienteDAO.Inserir(Cliente(0, "Administrador", "admin", "", "admin"))

    @staticmethod
    def autenticar(email, senha):
        """Retorna um dicionário com id, nome e tipo do usuário, ou None."""
        for c in ClienteDAO.Listar():
            if c.get_email() == email and c.get_senha() == senha:
                tipo = "admin" if c.is_admin() else "cliente"
                return {"id": c.get_id(), "nome": c.get_nome(), "tipo": tipo}
        for e in EntregadorDAO.Listar():
            if e.get_email() == email and e.get_senha() == senha:
                return {"id": e.get_id(), "nome": e.get_nome(), "tipo": "entregador"}
        return None

    @staticmethod
    def __validar_email(email, id_cliente=None, id_entregador=None):
        # o e-mail é o login: não pode repetir entre clientes e entregadores
        if email == "admin" and id_cliente is None:
            raise ValueError("E-mail reservado")
        for c in ClienteDAO.Listar():
            if c.get_email() == email and c.get_id() != id_cliente:
                raise ValueError("E-mail já cadastrado")
        for e in EntregadorDAO.Listar():
            if e.get_email() == email and e.get_id() != id_entregador:
                raise ValueError("E-mail já cadastrado")

    # ================= Cliente =================
    @staticmethod
    def cliente_inserir(nome, email, fone, senha):
        Service.__validar_email(email)
        ClienteDAO.Inserir(Cliente(0, nome, email, fone, senha))   # id gerado no DAO

    @staticmethod
    def cliente_listar():
        # o admin não aparece no cadastro de clientes
        return [c for c in ClienteDAO.Listar() if not c.is_admin()]

    @staticmethod
    def cliente_listar_id(id):
        return ClienteDAO.Listar_Id(id)

    @staticmethod
    def cliente_atualizar(id, nome, email, fone, senha):
        atual = ClienteDAO.Listar_Id(id)
        if atual is not None and atual.is_admin(): email = "admin"
        Service.__validar_email(email, id_cliente=id)
        ClienteDAO.Atualizar(Cliente(id, nome, email, fone, senha))

    @staticmethod
    def cliente_excluir(id):
        for v in VendaDAO.Listar():
            if v.get_id_cliente() == id and not v.get_carrinho():
                raise ValueError("Cliente possui compras e não pode ser excluído")
        ClienteDAO.Excluir(id)

    # ================= Entregador =================
    @staticmethod
    def entregador_inserir(nome, email, fone, senha, veiculo):
        Service.__validar_email(email)
        EntregadorDAO.Inserir(Entregador(0, nome, email, fone, senha, veiculo))

    @staticmethod
    def entregador_listar():
        return EntregadorDAO.Listar()

    @staticmethod
    def entregador_listar_id(id):
        return EntregadorDAO.Listar_Id(id)

    @staticmethod
    def entregador_atualizar(id, nome, email, fone, senha, veiculo):
        Service.__validar_email(email, id_entregador=id)
        EntregadorDAO.Atualizar(Entregador(id, nome, email, fone, senha, veiculo))

    @staticmethod
    def entregador_excluir(id):
        for v in VendaDAO.Listar():
            if v.get_id_entregador() == id and v.get_situacao() == Venda.ENVIADO:
                raise ValueError("Entregador possui entregas pendentes")
        EntregadorDAO.Excluir(id)

    # ================= Categoria =================
    @staticmethod
    def categoria_inserir(descricao):
        CategoriaDAO.Inserir(Categoria(0, descricao))

    @staticmethod
    def categoria_listar():
        return CategoriaDAO.Listar()

    @staticmethod
    def categoria_listar_id(id):
        return CategoriaDAO.Listar_Id(id)

    @staticmethod
    def categoria_atualizar(id, descricao):
        CategoriaDAO.Atualizar(Categoria(id, descricao))

    @staticmethod
    def categoria_excluir(id):
        for p in ProdutoDAO.Listar():
            if p.get_id_categoria() == id:
                raise ValueError("Categoria possui produtos e não pode ser excluída")
        CategoriaDAO.Excluir(id)

    # ================= Produto =================
    @staticmethod
    def foto_salvar(conteudo, nome_original):
        """Grava a imagem em data/fotos e retorna o nome do arquivo gerado."""
        if conteudo is None: return ""
        os.makedirs(PASTA_FOTOS, exist_ok=True)
        ext = os.path.splitext(nome_original)[1].lower() or ".png"
        nome = f"{uuid.uuid4().hex}{ext}"
        with open(os.path.join(PASTA_FOTOS, nome), "wb") as arq:
            arq.write(conteudo)
        return nome

    @staticmethod
    def foto_caminho(nome):
        """Caminho completo da foto, ou None se o produto não tem foto."""
        if not nome: return None
        caminho = os.path.join(PASTA_FOTOS, nome)
        return caminho if os.path.exists(caminho) else None

    @staticmethod
    def produto_inserir(descricao, preco, estoque, id_categoria, foto=""):
        Service.__validar_categoria(id_categoria)
        ProdutoDAO.Inserir(Produto(0, descricao, preco, estoque, id_categoria, foto))

    @staticmethod
    def produto_listar():
        return ProdutoDAO.Listar()

    @staticmethod
    def produto_listar_id(id):
        return ProdutoDAO.Listar_Id(id)

    @staticmethod
    def produto_atualizar(id, descricao, preco, estoque, id_categoria, foto=None):
        # foto=None mantém a foto atual
        Service.__validar_categoria(id_categoria)
        if foto is None:
            foto = ProdutoDAO.Listar_Id(id).get_foto()
        ProdutoDAO.Atualizar(Produto(id, descricao, preco, estoque, id_categoria, foto))

    @staticmethod
    def produto_excluir(id):
        ProdutoDAO.Excluir(id)
        # as avaliações do produto excluído também são removidas
        for a in list(AvaliacaoDAO.Listar()):
            if a.get_id_produto() == id:
                AvaliacaoDAO.Excluir(a.get_id())

    @staticmethod
    def produto_reajustar(percentual):
        # percentual positivo = reajuste, negativo = promoção (ex.: 10 ou -15)
        for p in ProdutoDAO.Listar():
            p.set_preco(round(p.get_preco() * (1 + percentual / 100), 2))
            ProdutoDAO.Atualizar(p)

    @staticmethod
    def __validar_categoria(id_categoria):
        if CategoriaDAO.Listar_Id(id_categoria) is None:
            raise ValueError(f"Categoria {id_categoria} não existe")

    # ================= Carrinho =================
    @staticmethod
    def __carrinho(id_cliente, criar=False):
        for v in VendaDAO.Listar():
            if v.get_id_cliente() == id_cliente and v.get_carrinho():
                return v
        if not criar: return None
        v = Venda(0)
        v.set_id_cliente(id_cliente)
        VendaDAO.Inserir(v)
        return v

    @staticmethod
    def __recalcular_total(venda):
        total = sum(i.get_qtd() * i.get_preco() for i in Service.venda_itens(venda.get_id()))
        venda.set_total(round(total, 2))
        VendaDAO.Atualizar(venda)

    @staticmethod
    def carrinho_inserir(id_cliente, id_produto, qtd):
        produto = ProdutoDAO.Listar_Id(id_produto)
        if produto is None: raise ValueError("Produto não encontrado")
        carrinho = Service.__carrinho(id_cliente, criar=True)
        # se o produto já está no carrinho, soma a quantidade
        for item in Service.venda_itens(carrinho.get_id()):
            if item.get_id_produto() == id_produto:
                if item.get_qtd() + qtd > produto.get_estoque():
                    raise ValueError("Quantidade maior que o estoque disponível")
                item.set_qtd(item.get_qtd() + qtd)
                item.set_preco(produto.get_preco())
                VendaItemDAO.Atualizar(item)
                break
        else:
            if qtd > produto.get_estoque():
                raise ValueError("Quantidade maior que o estoque disponível")
            item = VendaItem(0, qtd, produto.get_preco())
            item.set_id_venda(carrinho.get_id())
            item.set_id_produto(id_produto)
            VendaItemDAO.Inserir(item)
        Service.__recalcular_total(carrinho)

    @staticmethod
    def carrinho_listar(id_cliente):
        """Retorna (venda, itens) do carrinho do cliente, ou (None, [])."""
        carrinho = Service.__carrinho(id_cliente)
        if carrinho is None: return None, []
        return carrinho, Service.venda_itens(carrinho.get_id())

    @staticmethod
    def carrinho_remover_item(id_cliente, id_item):
        carrinho = Service.__carrinho(id_cliente)
        item = VendaItemDAO.Listar_Id(id_item)
        if carrinho is None or item is None or item.get_id_venda() != carrinho.get_id():
            raise ValueError("Item não está no carrinho")
        VendaItemDAO.Excluir(id_item)
        Service.__recalcular_total(carrinho)

    @staticmethod
    def carrinho_comprar(id_cliente):
        carrinho, itens = Service.carrinho_listar(id_cliente)
        if carrinho is None or len(itens) == 0:
            raise ValueError("Carrinho vazio")
        # confere o estoque de todos os itens antes de baixar
        for item in itens:
            p = ProdutoDAO.Listar_Id(item.get_id_produto())
            if p is None or item.get_qtd() > p.get_estoque():
                raise ValueError(f"Estoque insuficiente para o produto {item.get_id_produto()}")
        for item in itens:
            p = ProdutoDAO.Listar_Id(item.get_id_produto())
            p.set_estoque(p.get_estoque() - item.get_qtd())
            ProdutoDAO.Atualizar(p)
        carrinho.set_carrinho(False)
        carrinho.set_situacao(Venda.REALIZADO)
        carrinho.set_data(datetime.now())
        VendaDAO.Atualizar(carrinho)

    # ================= Vendas =================
    @staticmethod
    def venda_itens(id_venda):
        return [i for i in VendaItemDAO.Listar() if i.get_id_venda() == id_venda]

    @staticmethod
    def venda_listar():
        """Todas as vendas finalizadas (admin)."""
        return [v for v in VendaDAO.Listar() if not v.get_carrinho()]

    @staticmethod
    def minhas_compras(id_cliente):
        return [v for v in Service.venda_listar() if v.get_id_cliente() == id_cliente]

    # ================= Entregas =================
    @staticmethod
    def entrega_distribuir(id_venda, id_entregador):
        venda = VendaDAO.Listar_Id(id_venda)
        if venda is None or venda.get_carrinho():
            raise ValueError("Pedido não encontrado")
        if venda.get_situacao() != Venda.REALIZADO:
            raise ValueError("Só é possível distribuir pedidos na situação 'Pedido realizado'")
        if EntregadorDAO.Listar_Id(id_entregador) is None:
            raise ValueError("Entregador não encontrado")
        venda.set_id_entregador(id_entregador)
        venda.set_situacao(Venda.ENVIADO)
        VendaDAO.Atualizar(venda)

    @staticmethod
    def minhas_entregas(id_entregador):
        return [v for v in Service.venda_listar() if v.get_id_entregador() == id_entregador]

    @staticmethod
    def entrega_confirmar(id_entregador, id_venda):
        venda = VendaDAO.Listar_Id(id_venda)
        if venda is None or venda.get_id_entregador() != id_entregador:
            raise ValueError("Pedido não atribuído a este entregador")
        if venda.get_situacao() != Venda.ENVIADO:
            raise ValueError("Pedido não está na situação 'Pedido enviado'")
        venda.set_situacao(Venda.ENTREGUE)
        VendaDAO.Atualizar(venda)

    # ================= Nova funcionalidade: avaliar entrega =================
    @staticmethod
    def venda_avaliar(id_cliente, id_venda, nota, comentario):
        venda = VendaDAO.Listar_Id(id_venda)
        if venda is None or venda.get_id_cliente() != id_cliente:
            raise ValueError("Pedido não encontrado")
        if venda.get_situacao() != Venda.ENTREGUE:
            raise ValueError("Só é possível avaliar pedidos entregues")
        if nota < 1 or nota > 5:
            raise ValueError("Nota deve estar entre 1 e 5")
        venda.set_nota(nota)
        venda.set_comentario(comentario)
        VendaDAO.Atualizar(venda)

    @staticmethod
    def entregador_media(id_entregador):
        """Média das notas recebidas pelo entregador (0 se não houver)."""
        notas = [v.get_nota() for v in Service.minhas_entregas(id_entregador) if v.get_nota() > 0]
        return round(sum(notas) / len(notas), 1) if notas else 0

    # ================= Avaliação de produtos (5 estrelas) =================
    @staticmethod
    def produto_comprado(id_cliente, id_produto):
        """True se o cliente já recebeu (pedido entregue) o produto."""
        for v in Service.minhas_compras(id_cliente):
            if v.get_situacao() == Venda.ENTREGUE:
                for item in Service.venda_itens(v.get_id()):
                    if item.get_id_produto() == id_produto:
                        return True
        return False

    @staticmethod
    def avaliacao_do_cliente(id_cliente, id_produto):
        """Avaliação que o cliente já deu ao produto, ou None."""
        for a in AvaliacaoDAO.Listar():
            if a.get_id_cliente() == id_cliente and a.get_id_produto() == id_produto:
                return a
        return None

    @staticmethod
    def produto_avaliar(id_cliente, id_produto, nota, comentario=""):
        """Cria a avaliação do cliente para o produto ou atualiza a que já existe
           (cada cliente tem no máximo uma avaliação por produto)."""
        if ProdutoDAO.Listar_Id(id_produto) is None:
            raise ValueError("Produto não encontrado")
        if not Service.produto_comprado(id_cliente, id_produto):
            raise ValueError("Só é possível avaliar produtos de pedidos entregues")
        atual = Service.avaliacao_do_cliente(id_cliente, id_produto)
        if atual is None:
            a = Avaliacao(0, nota, comentario)   # id gerado no DAO
            a.set_id_produto(id_produto)
            a.set_id_cliente(id_cliente)
            AvaliacaoDAO.Inserir(a)
        else:
            atual.set_nota(nota)
            atual.set_comentario(comentario)
            atual.set_data(datetime.now())
            AvaliacaoDAO.Atualizar(atual)

    @staticmethod
    def produto_avaliacoes(id_produto):
        """Avaliações do produto, da mais recente para a mais antiga."""
        lista = [a for a in AvaliacaoDAO.Listar() if a.get_id_produto() == id_produto]
        return sorted(lista, key=lambda a: a.get_data(), reverse=True)

    @staticmethod
    def produto_media(id_produto):
        """Retorna (média das notas, quantidade de avaliações). Média 0 se não houver."""
        notas = [a.get_nota() for a in Service.produto_avaliacoes(id_produto)]
        media = round(sum(notas) / len(notas), 1) if notas else 0
        return media, len(notas)
