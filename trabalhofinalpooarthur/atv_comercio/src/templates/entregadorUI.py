# Telas do entregador
import streamlit as st
from service.service import Service
from models.venda import Venda
from templates.comum import mostrar_itens, estrelas
from templates.adminUI import executar


class MinhasEntregasUI:
    @staticmethod
    def main():
        st.header("Minhas entregas")
        id_entregador = st.session_state["usuario"]["id"]
        entregas = Service.minhas_entregas(id_entregador)
        if len(entregas) == 0:
            st.info("Nenhum pedido atribuído a você")
            return
        for v in entregas:
            cliente = Service.cliente_listar_id(v.get_id_cliente())
            with st.container(border=True):
                st.write(f"**Pedido {v.get_id()}** · {v.get_situacao()} · R$ {v.get_total():.2f}")
                if cliente:
                    st.write(f"Cliente: {cliente.get_nome()} · fone: {cliente.get_fone()}")
                mostrar_itens(Service.venda_itens(v.get_id()))
                if v.get_nota() > 0:
                    st.write(f"Avaliação do cliente: {estrelas(v.get_nota())} {v.get_comentario()}")


class ConfirmarEntregaUI:
    @staticmethod
    def main():
        st.header("Confirmar entrega")
        id_entregador = st.session_state["usuario"]["id"]
        pendentes = [v for v in Service.minhas_entregas(id_entregador)
                     if v.get_situacao() == Venda.ENVIADO]
        if len(pendentes) == 0:
            st.info("Não há entregas pendentes")
            return
        venda = st.selectbox("Pedido", pendentes,
                             format_func=lambda v: f"Pedido {v.get_id()} - R$ {v.get_total():.2f}")
        mostrar_itens(Service.venda_itens(venda.get_id()))
        if st.button("Confirmar entrega", type="primary"):
            executar(lambda: Service.entrega_confirmar(id_entregador, venda.get_id()),
                     f"Entrega do pedido {venda.get_id()} confirmada")
