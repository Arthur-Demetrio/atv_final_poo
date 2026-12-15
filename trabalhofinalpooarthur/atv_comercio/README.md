# Sistema de Comércio Eletrônico – Tarefa Final de POO

Aplicação em camadas (models → dao → service → templates) com interface em Streamlit.

## Como executar

```bash
pip install -r requirements.txt
cd src
streamlit run index.py
```

Login do administrador: e-mail **admin**, senha **admin** (criado automaticamente).
Os dados ficam em `src/data/` (JSON) e as fotos dos produtos em `src/data/fotos/`.

## Estrutura

| Pasta | Conteúdo |
|---|---|
| `src/models` | Entidades: `Usuario` (base) → `Cliente`, `Entregador`; `Categoria`, `Produto`, `Venda`, `VendaItem`, `Avaliacao` |
| `src/dao` | Persistência: `DAO` genérica e as filhas de cada entidade (Lista 12B) |
| `src/service` | Regras de negócio de todos os casos de uso |
| `src/templates` | Telas Streamlit por ator (visitante, admin, cliente, entregador, perfil) |
| `docs/diagramas.md` | Diagrama de casos de uso, de classes de domínio e da persistência |

## Casos de uso da tarefa final

| Item | Onde |
|---|---|
| I. Cadastro de produtos com imagem | Admin → Cadastro de produtos (upload da foto) |
| II. Listar produtos com imagem | Cliente → Listar produtos |
| III. Carrinho com imagem | Cliente → Visualizar carrinho |
| IV. Minhas compras com itens e imagens | Cliente → Minhas compras |
| V. Abrir conta de entregador | Visitante → Abrir conta → Entregador |
| VI. Perfil do entregador | Entregador → Meu perfil |
| VII. Cadastro de entregadores | Admin → Cadastro de entregadores |
| VIII. Distribuir entrega | Admin → Distribuir entregas (realizado → enviado) |
| IX. Listar as vendas com situação | Admin → Listar vendas |
| X. Minhas entregas | Entregador → Minhas entregas |
| XI. Confirmar entrega | Entregador → Confirmar entrega (enviado → entregue) |
| XII. Nova funcionalidade | **Avaliar entrega**: o cliente dá nota (1–5) e comentário a um pedido entregue; o entregador vê a avaliação e sua média, e o admin vê nas vendas e no cadastro de entregadores |
| XIII. Avaliar produtos (5 estrelas) | Cliente → Listar produtos: o card de cada produto mostra, para todos os clientes, a média e as avaliações em estrelas (as 3 mais recentes direto no card, as demais em "Ver mais"). Quem já recebeu o produto (pedido entregue) usa **✍️ Avaliar este produto** para dar de 1 a 5 estrelas e um comentário opcional (uma avaliação por cliente, que pode ser alterada). Cada produto mostra a média e o número de avaliações para os clientes e no cadastro de produtos do admin |
