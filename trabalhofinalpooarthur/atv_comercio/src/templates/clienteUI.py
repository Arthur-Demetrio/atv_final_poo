# Telas do cliente
import streamlit as st
from service.service import Service
from models.venda import Venda
from templates.comum import mostrar_foto, mostrar_itens, nome_entregador, estrelas
from templates.adminUI import executar


class ListarProdutosUI:
    @staticmethod
    def main():
        st.header("Produtos")
        id_cliente = st.session_state["usuario"]["id"]
        categorias = Service.categoria_listar()
        filtro = st.selectbox("Categoria", [None] + categorias,
                              format_func=lambda c: "Todas" if c is None else c.get_descricao())
        produtos = [p for p in Service.produto_listar()
                    if filtro is None or p.get_id_categoria() == filtro.get_id()]
        if len(produtos) == 0: st.info("Nenhum produto disponível")
        colunas = st.columns(3)
        for i, p in enumerate(produtos):
            with colunas[i % 3]:
                with st.container(border=True):
                    mostrar_foto(p.get_foto(), 180)
                    st.write(f"**{p.get_descricao()}**")
                    st.write(f"R$ {p.get_preco():.2f} · estoque: {p.get_estoque()}")
                    if p.get_estoque() > 0:
                        qtd = st.number_input("Qtd", min_value=1, max_value=p.get_estoque(),
                                              value=1, key=f"qtd{p.get_id()}")
                        if st.button("🛒 Inserir no carrinho", key=f"add{p.get_id()}"):
                            executar(lambda: Service.carrinho_inserir(id_cliente, p.get_id(), int(qtd)),
                                     f"{p.get_descricao()} inserido no carrinho")
                    else:
                        st.caption("Sem estoque")


class CarrinhoUI:
    @staticmethod
    def main():
        st.header("Meu carrinho")
        id_cliente = st.session_state["usuario"]["id"]
        carrinho, itens = Service.carrinho_listar(id_cliente)
        if carrinho is None or len(itens) == 0:
            st.info("Seu carrinho está vazio")
            return
        mostrar_itens(itens, permitir_remover=True, id_cliente=id_cliente)
        st.subheader(f"Total: R$ {carrinho.get_total():.2f}")
        if st.button("Comprar o carrinho", type="primary"):
            executar(lambda: Service.carrinho_comprar(id_cliente), "Compra realizada!")


class MinhasComprasUI:
    @staticmethod
    def main():
        st.header("Minhas compras")
        id_cliente = st.session_state["usuario"]["id"]
        compras = Service.minhas_compras(id_cliente)
        if len(compras) == 0:
            st.info("Você ainda não fez compras")
            return
        for v in reversed(compras):
            with st.container(border=True):
                st.write(f"**Pedido {v.get_id()}** · {v.get_data().strftime(Venda.FORMATO_DATA)} · "
                         f"R$ {v.get_total():.2f}")
                st.write(f"Situação: **{v.get_situacao()}** · entregador: "
                         f"{nome_entregador(v.get_id_entregador())}")
                mostrar_itens(Service.venda_itens(v.get_id()))
                # nova funcionalidade: avaliar a entrega
                if v.get_situacao() == Venda.ENTREGUE:
                    if v.get_nota() > 0:
                        st.write(f"Sua avaliação: {estrelas(v.get_nota())} {v.get_comentario()}")
                    else:
                        with st.form(f"aval{v.get_id()}"):
                            nota = st.slider("Avalie a entrega", 1, 5, 5)
                            comentario = st.text_input("Comentário (opcional)")
                            if st.form_submit_button("Enviar avaliação"):
                                executar(lambda: Service.venda_avaliar(id_cliente, v.get_id(),
                                                                       nota, comentario),
                                         "Obrigado pela avaliação!")
