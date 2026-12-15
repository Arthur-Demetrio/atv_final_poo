# Telas do cliente
import streamlit as st
from service.service import Service
from models.venda import Venda
from templates.comum import (mostrar_foto, mostrar_itens, nome_cliente, nome_entregador, estrelas,
                             estrelas_produto, desenhar_estrelas)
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
                    media, qtd_aval = Service.produto_media(p.get_id())
                    st.write(estrelas_produto(media, qtd_aval))
                    st.write(f"R$ {p.get_preco():.2f} · estoque: {p.get_estoque()}")
                    if p.get_estoque() > 0:
                        qtd = st.number_input("Qtd", min_value=1, max_value=p.get_estoque(),
                                              value=1, key=f"qtd{p.get_id()}")
                        if st.button("🛒 Inserir no carrinho", key=f"add{p.get_id()}"):
                            executar(lambda: Service.carrinho_inserir(id_cliente, p.get_id(), int(qtd)),
                                     f"{p.get_descricao()} inserido no carrinho")
                    else:
                        st.caption("Sem estoque")
                    AvaliarProdutoUI.main(id_cliente, p)


class AvaliarProdutoUI:
    """Avaliações de um produto (5 estrelas), visíveis para todos os clientes no card
       do produto. Quem já recebeu o produto também pode avaliar ou alterar a sua avaliação."""
    VISIVEIS = 3   # avaliações mostradas direto no card; as demais ficam em "Ver todas"

    @staticmethod
    def main(id_cliente, p):
        avaliacoes = Service.produto_avaliacoes(p.get_id())
        st.write("**Avaliações dos clientes**")
        if len(avaliacoes) == 0:
            st.caption("Nenhuma avaliação ainda")
        for a in avaliacoes[:AvaliarProdutoUI.VISIVEIS]:
            AvaliarProdutoUI.mostrar(a)
        if len(avaliacoes) > AvaliarProdutoUI.VISIVEIS:
            resto = len(avaliacoes) - AvaliarProdutoUI.VISIVEIS
            with st.expander(f"Ver mais {resto} avaliação" if resto == 1 else f"Ver mais {resto} avaliações"):
                for a in avaliacoes[AvaliarProdutoUI.VISIVEIS:]:
                    AvaliarProdutoUI.mostrar(a)
        AvaliarProdutoUI.formulario(id_cliente, p)

    @staticmethod
    def mostrar(a):
        st.write(f"{desenhar_estrelas(a.get_nota())} · **{nome_cliente(a.get_id_cliente())}** · "
                 f"{a.get_data().strftime('%d/%m/%Y')}")
        if a.get_comentario(): st.caption(a.get_comentario())

    @staticmethod
    def formulario(id_cliente, p):
        if not Service.produto_comprado(id_cliente, p.get_id()):
            st.caption("Você poderá avaliar este produto depois de recebê-lo.")
            return
        minha = Service.avaliacao_do_cliente(id_cliente, p.get_id())
        with st.expander("✍️ Alterar sua avaliação" if minha else "✍️ Avaliar este produto"):
            chave = f"estrelas{p.get_id()}"
            if chave not in st.session_state and minha is not None:
                st.session_state[chave] = minha.get_nota() - 1   # st.feedback usa índice 0 a 4
            indice = st.feedback("stars", key=chave)
            comentario = st.text_input("Comentário (opcional)",
                                       minha.get_comentario() if minha else "",
                                       key=f"coment{p.get_id()}")
            if st.button("Enviar avaliação", key=f"avaliar{p.get_id()}"):
                if indice is None:
                    st.error("Escolha de 1 a 5 estrelas")
                else:
                    executar(lambda: Service.produto_avaliar(id_cliente, p.get_id(),
                                                             indice + 1, comentario),
                             "Obrigado pela avaliação!")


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
