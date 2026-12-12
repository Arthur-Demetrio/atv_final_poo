# Sistema de Comércio Eletrônico - execute com:  streamlit run index.py
import streamlit as st
from service.service import Service
from templates.visitanteUI import LoginUI, AbrirContaUI
from templates.perfilUI import PerfilUI
from templates.adminUI import (ManterClienteUI, ManterCategoriaUI, ManterProdutoUI, ReajustarPrecoUI,
                               ManterEntregadorUI, DistribuirEntregaUI, ListarVendasUI)
from templates.clienteUI import ListarProdutosUI, CarrinhoUI, MinhasComprasUI
from templates.entregadorUI import MinhasEntregasUI, ConfirmarEntregaUI


class IndexUI:
    MENUS = {
        "visitante": {"Entrar no sistema": LoginUI, "Abrir conta": AbrirContaUI},
        "admin": {"Cadastro de categorias": ManterCategoriaUI,
                  "Cadastro de produtos": ManterProdutoUI,
                  "Reajustar preços": ReajustarPrecoUI,
                  "Cadastro de clientes": ManterClienteUI,
                  "Cadastro de entregadores": ManterEntregadorUI,
                  "Distribuir entregas": DistribuirEntregaUI,
                  "Listar vendas": ListarVendasUI},
        "cliente": {"Listar produtos": ListarProdutosUI,
                    "Visualizar carrinho": CarrinhoUI,
                    "Minhas compras": MinhasComprasUI,
                    "Meu perfil": PerfilUI},
        "entregador": {"Minhas entregas": MinhasEntregasUI,
                       "Confirmar entrega": ConfirmarEntregaUI,
                       "Meu perfil": PerfilUI},
    }

    @staticmethod
    def sair_do_sistema():
        if st.sidebar.button("Sair do sistema"):
            del st.session_state["usuario"]
            st.rerun()

    @staticmethod
    def main():
        st.set_page_config(page_title="Comércio Eletrônico", page_icon="🛒", layout="wide")
        Service.admin_criar()
        usuario = st.session_state.get("usuario")
        tipo = usuario["tipo"] if usuario else "visitante"

        st.sidebar.title("🛒 Comércio Eletrônico")
        if usuario: st.sidebar.write(f"Olá, **{usuario['nome']}** ({tipo})")
        menu = IndexUI.MENUS[tipo]
        opcao = st.sidebar.radio("Menu", list(menu.keys()), key=f"menu_{tipo}")
        if usuario: IndexUI.sair_do_sistema()

        if "mensagem" in st.session_state:
            st.toast(st.session_state.pop("mensagem"), icon="✅")
        menu[opcao].main()


IndexUI.main()
