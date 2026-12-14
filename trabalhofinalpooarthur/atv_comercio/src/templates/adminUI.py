# Telas do administrador
import pandas as pd
import streamlit as st
from service.service import Service
from models.venda import Venda
from templates.comum import (mostrar_foto, mostrar_itens, nome_cliente, nome_entregador, estrelas,
                             estrelas_produto)


def tabela(dados):
    if len(dados) == 0: st.info("Nenhum registro cadastrado")
    else: st.dataframe(pd.DataFrame(dados), hide_index=True, width="stretch")


def executar(acao, mensagem):
    """Executa a ação do Service mostrando sucesso ou o erro de validação."""
    try:
        acao()
        st.session_state["mensagem"] = mensagem   # mostrada pelo index após o rerun
        st.rerun()
    except ValueError as erro:
        st.error(erro)


class ManterClienteUI:
    @staticmethod
    def main():
        st.header("Cadastro de clientes")
        listar, inserir, atualizar, excluir = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        clientes = Service.cliente_listar()
        with listar:
            tabela([{"id": c.get_id(), "nome": c.get_nome(), "e-mail": c.get_email(),
                     "fone": c.get_fone()} for c in clientes])
        with inserir:
            with st.form("cli_ins", clear_on_submit=True):
                nome, email = st.text_input("Nome"), st.text_input("E-mail")
                fone, senha = st.text_input("Fone"), st.text_input("Senha", type="password")
                if st.form_submit_button("Inserir"):
                    executar(lambda: Service.cliente_inserir(nome, email, fone, senha), "Cliente inserido")
        with atualizar:
            c = st.selectbox("Cliente", clientes, format_func=str, key="cli_sel_at")
            if c:
                with st.form("cli_at"):
                    nome = st.text_input("Nome", c.get_nome())
                    email = st.text_input("E-mail", c.get_email())
                    fone = st.text_input("Fone", c.get_fone())
                    senha = st.text_input("Senha", c.get_senha(), type="password")
                    if st.form_submit_button("Atualizar"):
                        executar(lambda: Service.cliente_atualizar(c.get_id(), nome, email, fone, senha),
                                 "Cliente atualizado")
        with excluir:
            c = st.selectbox("Cliente", clientes, format_func=str, key="cli_sel_ex")
            if c and st.button("Excluir", key="cli_ex"):
                executar(lambda: Service.cliente_excluir(c.get_id()), "Cliente excluído")


class ManterEntregadorUI:
    @staticmethod
    def main():
        st.header("Cadastro de entregadores")
        listar, inserir, atualizar, excluir = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        entregadores = Service.entregador_listar()
        with listar:
            tabela([{"id": e.get_id(), "nome": e.get_nome(), "e-mail": e.get_email(),
                     "fone": e.get_fone(), "veículo": e.get_veiculo(),
                     "avaliação média": Service.entregador_media(e.get_id()) or "—"}
                    for e in entregadores])
        with inserir:
            with st.form("ent_ins", clear_on_submit=True):
                nome, email = st.text_input("Nome"), st.text_input("E-mail")
                fone, senha = st.text_input("Fone"), st.text_input("Senha", type="password")
                veiculo = st.text_input("Veículo")
                if st.form_submit_button("Inserir"):
                    executar(lambda: Service.entregador_inserir(nome, email, fone, senha, veiculo),
                             "Entregador inserido")
        with atualizar:
            e = st.selectbox("Entregador", entregadores, format_func=str, key="ent_sel_at")
            if e:
                with st.form("ent_at"):
                    nome = st.text_input("Nome", e.get_nome())
                    email = st.text_input("E-mail", e.get_email())
                    fone = st.text_input("Fone", e.get_fone())
                    senha = st.text_input("Senha", e.get_senha(), type="password")
                    veiculo = st.text_input("Veículo", e.get_veiculo())
                    if st.form_submit_button("Atualizar"):
                        executar(lambda: Service.entregador_atualizar(e.get_id(), nome, email, fone,
                                                                      senha, veiculo),
                                 "Entregador atualizado")
        with excluir:
            e = st.selectbox("Entregador", entregadores, format_func=str, key="ent_sel_ex")
            if e and st.button("Excluir", key="ent_ex"):
                executar(lambda: Service.entregador_excluir(e.get_id()), "Entregador excluído")


class ManterCategoriaUI:
    @staticmethod
    def main():
        st.header("Cadastro de categorias")
        listar, inserir, atualizar, excluir = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        categorias = Service.categoria_listar()
        with listar:
            tabela([{"id": c.get_id(), "descrição": c.get_descricao()} for c in categorias])
        with inserir:
            with st.form("cat_ins", clear_on_submit=True):
                descricao = st.text_input("Descrição")
                if st.form_submit_button("Inserir"):
                    executar(lambda: Service.categoria_inserir(descricao), "Categoria inserida")
        with atualizar:
            c = st.selectbox("Categoria", categorias, format_func=str, key="cat_sel_at")
            if c:
                with st.form("cat_at"):
                    descricao = st.text_input("Descrição", c.get_descricao())
                    if st.form_submit_button("Atualizar"):
                        executar(lambda: Service.categoria_atualizar(c.get_id(), descricao),
                                 "Categoria atualizada")
        with excluir:
            c = st.selectbox("Categoria", categorias, format_func=str, key="cat_sel_ex")
            if c and st.button("Excluir", key="cat_ex"):
                executar(lambda: Service.categoria_excluir(c.get_id()), "Categoria excluída")


class ManterProdutoUI:
    @staticmethod
    def main():
        st.header("Cadastro de produtos")
        listar, inserir, atualizar, excluir = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        produtos = Service.produto_listar()
        categorias = Service.categoria_listar()
        with listar:
            if len(produtos) == 0: st.info("Nenhum produto cadastrado")
            for p in produtos:
                c1, c2 = st.columns([1, 4])
                with c1: mostrar_foto(p.get_foto(), 100)
                with c2:
                    cat = Service.categoria_listar_id(p.get_id_categoria())
                    st.write(f"**{p.get_id()} - {p.get_descricao()}**")
                    st.write(f"R$ {p.get_preco():.2f} · estoque: {p.get_estoque()} · "
                             f"categoria: {cat.get_descricao() if cat else '—'}")
                    st.write(estrelas_produto(*Service.produto_media(p.get_id())))
                st.divider()
        with inserir:
            if len(categorias) == 0:
                st.warning("Cadastre uma categoria antes de inserir produtos")
            else:
                with st.form("pro_ins", clear_on_submit=True):
                    descricao = st.text_input("Descrição")
                    preco = st.number_input("Preço", min_value=0.0, step=1.0, format="%.2f")
                    estoque = st.number_input("Estoque", min_value=0, step=1)
                    cat = st.selectbox("Categoria", categorias, format_func=str)
                    foto = st.file_uploader("Foto do produto", type=["png", "jpg", "jpeg", "webp"])
                    if st.form_submit_button("Inserir"):
                        def inserir_produto():
                            nome = Service.foto_salvar(foto.getvalue(), foto.name) if foto else ""
                            Service.produto_inserir(descricao, preco, int(estoque), cat.get_id(), nome)
                        executar(inserir_produto, "Produto inserido")
        with atualizar:
            p = st.selectbox("Produto", produtos, format_func=str, key="pro_sel_at")
            if p:
                mostrar_foto(p.get_foto(), 150)
                with st.form("pro_at"):
                    descricao = st.text_input("Descrição", p.get_descricao())
                    preco = st.number_input("Preço", min_value=0.0, value=float(p.get_preco()),
                                            step=1.0, format="%.2f")
                    estoque = st.number_input("Estoque", min_value=0, value=p.get_estoque(), step=1)
                    ids = [c.get_id() for c in categorias]
                    idx = ids.index(p.get_id_categoria()) if p.get_id_categoria() in ids else 0
                    cat = st.selectbox("Categoria", categorias, index=idx, format_func=str)
                    foto = st.file_uploader("Nova foto (deixe vazio para manter a atual)",
                                            type=["png", "jpg", "jpeg", "webp"])
                    if st.form_submit_button("Atualizar"):
                        def atualizar_produto():
                            nome = Service.foto_salvar(foto.getvalue(), foto.name) if foto else None
                            Service.produto_atualizar(p.get_id(), descricao, preco, int(estoque),
                                                      cat.get_id(), nome)
                        executar(atualizar_produto, "Produto atualizado")
        with excluir:
            p = st.selectbox("Produto", produtos, format_func=str, key="pro_sel_ex")
            if p and st.button("Excluir", key="pro_ex"):
                executar(lambda: Service.produto_excluir(p.get_id()), "Produto excluído")


class ReajustarPrecoUI:
    @staticmethod
    def main():
        st.header("Reajustar preço de produtos")
        percentual = st.number_input("Percentual (ex.: 10 para reajuste, -10 para promoção)",
                                     step=1.0)
        if st.button("Reajustar"):
            executar(lambda: Service.produto_reajustar(percentual), "Preços reajustados")
        tabela([{"id": p.get_id(), "produto": p.get_descricao(), "preço": f"R$ {p.get_preco():.2f}"}
                for p in Service.produto_listar()])


class DistribuirEntregaUI:
    @staticmethod
    def main():
        st.header("Distribuir entregas")
        pendentes = [v for v in Service.venda_listar() if v.get_situacao() == Venda.REALIZADO]
        entregadores = Service.entregador_listar()
        if len(pendentes) == 0:
            st.info("Não há pedidos aguardando distribuição")
            return
        if len(entregadores) == 0:
            st.warning("Não há entregadores cadastrados")
            return
        venda = st.selectbox("Pedido", pendentes,
                             format_func=lambda v: f"Pedido {v.get_id()} - {nome_cliente(v.get_id_cliente())}"
                                                   f" - R$ {v.get_total():.2f}")
        mostrar_itens(Service.venda_itens(venda.get_id()))
        entregador = st.selectbox("Entregador", entregadores,
                                  format_func=lambda e: f"{e.get_nome()} ({e.get_veiculo()})")
        if st.button("Enviar pedido para o entregador"):
            executar(lambda: Service.entrega_distribuir(venda.get_id(), entregador.get_id()),
                     "Pedido enviado")


class ListarVendasUI:
    @staticmethod
    def main():
        st.header("Vendas")
        vendas = Service.venda_listar()
        if len(vendas) == 0:
            st.info("Nenhuma venda realizada")
            return
        tabela([{"pedido": v.get_id(), "data": v.get_data().strftime(Venda.FORMATO_DATA),
                 "cliente": nome_cliente(v.get_id_cliente()), "total": f"R$ {v.get_total():.2f}",
                 "situação": v.get_situacao(), "entregador": nome_entregador(v.get_id_entregador()),
                 "avaliação": estrelas(v.get_nota())} for v in vendas])
        st.subheader("Itens dos pedidos")
        for v in vendas:
            with st.expander(f"Pedido {v.get_id()} - {nome_cliente(v.get_id_cliente())} - "
                             f"{v.get_situacao()}"):
                mostrar_itens(Service.venda_itens(v.get_id()))
                if v.get_comentario(): st.write(f"💬 {v.get_comentario()}")
