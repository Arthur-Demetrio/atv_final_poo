import streamlit as st
from service.service import Service


class PerfilUI:
    """Visualizar perfil: serve para cliente e para entregador."""
    @staticmethod
    def main():
        usuario = st.session_state["usuario"]
        st.header("Meu perfil")
        entregador = usuario["tipo"] == "entregador"
        obj = (Service.entregador_listar_id(usuario["id"]) if entregador
               else Service.cliente_listar_id(usuario["id"]))
        if entregador:
            st.metric("Minha avaliação média", Service.entregador_media(obj.get_id()) or "—")
        with st.form("perfil"):
            nome = st.text_input("Nome", obj.get_nome())
            email = st.text_input("E-mail", obj.get_email(), disabled=usuario["tipo"] == "admin")
            fone = st.text_input("Fone", obj.get_fone())
            senha = st.text_input("Senha", obj.get_senha(), type="password")
            veiculo = st.text_input("Veículo", obj.get_veiculo()) if entregador else ""
            if st.form_submit_button("Salvar"):
                try:
                    if entregador:
                        Service.entregador_atualizar(obj.get_id(), nome, email, fone, senha, veiculo)
                    else:
                        Service.cliente_atualizar(obj.get_id(), nome, email, fone, senha)
                    usuario["nome"] = nome
                    st.success("Dados atualizados")
                except ValueError as erro:
                    st.error(erro)
