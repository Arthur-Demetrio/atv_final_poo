# Funções de apoio usadas por várias telas
import streamlit as st
from service.service import Service


def mostrar_foto(nome_foto, largura=120):
    caminho = Service.foto_caminho(nome_foto)
    if caminho: st.image(caminho, width=largura)
    else: st.caption("📷 sem foto")


def mostrar_itens(itens, permitir_remover=False, id_cliente=None):
    """Mostra os itens de uma venda/carrinho com a foto de cada produto."""
    for item in itens:
        p = Service.produto_listar_id(item.get_id_produto())
        c1, c2, c3 = st.columns([1, 3, 1])
        with c1: mostrar_foto(p.get_foto() if p else "", 90)
        with c2:
            st.write(f"**{p.get_descricao() if p else 'Produto removido'}**")
            st.write(f"{item.get_qtd()} x R$ {item.get_preco():.2f} = "
                     f"R$ {item.get_qtd() * item.get_preco():.2f}")
        if permitir_remover:
            with c3:
                if st.button("Remover", key=f"rem{item.get_id()}"):
                    Service.carrinho_remover_item(id_cliente, item.get_id())
                    st.rerun()


def nome_cliente(id):
    c = Service.cliente_listar_id(id)
    return c.get_nome() if c else f"#{id}"


def nome_entregador(id):
    if id == 0: return "—"
    e = Service.entregador_listar_id(id)
    return e.get_nome() if e else f"#{id}"


def estrelas(nota):
    return "⭐" * nota if nota else "não avaliado"


def desenhar_estrelas(cheias):
    """Desenha 5 estrelas: as cheias em laranja e as vazias em cinza (markdown do Streamlit)."""
    texto = ""
    if cheias > 0: texto += ":orange[" + "★" * cheias + "]"
    if cheias < 5: texto += ":gray[" + "☆" * (5 - cheias) + "]"
    return texto


def estrelas_produto(media, qtd=None):
    """Exibe a média em 5 estrelas, ex.: ★★★★☆ 4.3 (12 avaliações)."""
    if not media: return desenhar_estrelas(0) + " sem avaliações"
    texto = desenhar_estrelas(int(media + 0.5)) + f" **{media:.1f}**"   # arredonda 4.5 para 5
    if qtd is not None: texto += f" ({qtd} avaliação)" if qtd == 1 else f" ({qtd} avaliações)"
    return texto
