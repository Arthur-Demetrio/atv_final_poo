import streamlit as st
from service.service import Service


class LoginUI:
    @staticmethod
    def main():
        st.header("Entrar no sistema")
        with st.form("login"):
            email = st.text_input("E-mail")
            senha = st.text_input("Senha", type="password")
            if st.form_submit_button("Entrar"):
                usuario = Service.autenticar(email, senha)
                if usuario is None:
                    st.error("E-mail ou senha inválidos")
                else:
                    st.session_state["usuario"] = usuario
                    st.rerun()


class AbrirContaUI:
    @staticmethod
    def main():
        st.header("Abrir conta")
        tipo = st.radio("Tipo de conta", ["Cliente", "Entregador"], horizontal=True)
        with st.form("abrirconta", clear_on_submit=True):
            nome = st.text_input("Nome")
            email = st.text_input("E-mail")
            fone = st.text_input("Fone")
            senha = st.text_input("Senha", type="password")
            veiculo = st.text_input("Veículo (ex.: Moto - ABC1D23)") if tipo == "Entregador" else ""
            if st.form_submit_button("Criar conta"):
                try:
                    if tipo == "Cliente":
                        Service.cliente_inserir(nome, email, fone, senha)
                    else:
                        Service.entregador_inserir(nome, email, fone, senha, veiculo)
                    st.success(f"Conta de {tipo.lower()} criada! Agora é só entrar no sistema.")
                except ValueError as erro:
                    st.error(erro)
