# Diagramas – Sistema de Comércio Eletrônico

## 1. Diagrama de casos de uso

```mermaid
flowchart LR
    Visitante(("👤 Visitante"))
    Admin(("👤 Admin"))
    Cliente(("👤 Cliente"))
    Entregador(("👤 Entregador"))

    subgraph Sistema de Comércio Eletrônico
        UC1([Entrar no sistema])
        UC2([Abrir conta])
        UC3([Manter o cadastro de categorias])
        UC4([Manter o cadastro de produtos])
        UC5([Reajustar preço de produtos])
        UC6([Manter o cadastro de clientes])
        UC7([Manter o cadastro de entregadores])
        UC8([Distribuir entrega])
        UC9([Listar as vendas])
        UC10([Sair do sistema])
        UC11([Listar produtos])
        UC12([Inserir produto no carrinho])
        UC13([Visualizar o carrinho])
        UC14([Comprar o carrinho])
        UC15([Listar minhas compras])
        UC16([Visualizar perfil])
        UC17([Visualizar minhas entregas])
        UC18([Confirmar entrega])
        UC19([Avaliar entrega - nova funcionalidade])
        UC20([Avaliar produto - 5 estrelas])
    end

    Visitante --- UC1 & UC2
    Admin --- UC3 & UC4 & UC5 & UC6 & UC7 & UC8 & UC9 & UC10
    Cliente --- UC10 & UC11 & UC12 & UC13 & UC14 & UC15 & UC16 & UC19 & UC20
    Entregador --- UC10 & UC16 & UC17 & UC18
```

## 2. Diagrama de classes de domínio (entidades)

```mermaid
classDiagram
    class Usuario {
        -id : int
        -nome : str
        -email : str
        -fone : str
        -senha : str
        +Usuario(id, nome, email, fone, senha)
        +get_id() / set_id()
        +get_nome() / set_nome()
        +get_email() / set_email()
        +get_fone() / set_fone()
        +get_senha() / set_senha()
        +to_json() dict
        +__str__() str
    }
    class Cliente {
        +Cliente(id, nome, email, fone, senha)
        +is_admin() bool
        +from_json(dic)$ Cliente
    }
    class Entregador {
        -veiculo : str
        +Entregador(id, nome, email, fone, senha, veiculo)
        +get_veiculo() / set_veiculo()
        +to_json() dict
        +from_json(dic)$ Entregador
    }
    class Categoria {
        -id : int
        -descricao : str
    }
    class Produto {
        -id : int
        -descricao : str
        -preco : float
        -estoque : int
        -id_categoria : int
        -foto : str
    }
    class Venda {
        -id : int
        -data : datetime
        -carrinho : bool
        -total : float
        -id_cliente : int
        -situacao : str
        -id_entregador : int
        -nota : int
        -comentario : str
    }
    class VendaItem {
        -id : int
        -qtd : int
        -preco : float
        -id_venda : int
        -id_produto : int
    }

    class Avaliacao {
        -id : int
        -nota : int
        -comentario : str
        -data : datetime
        -id_produto : int
        -id_cliente : int
    }

    Usuario <|-- Cliente
    Usuario <|-- Entregador
    Categoria "1" <-- "*" Produto
    Cliente "1" <-- "*" Venda
    Entregador "0..1" <-- "*" Venda : entrega
    Venda "1" <-- "*" VendaItem
    Produto "1" <-- "*" VendaItem
    Produto "1" <-- "*" Avaliacao
    Cliente "1" <-- "*" Avaliacao
```

Situações de um pedido (`Venda.situacao`): **Carrinho → Pedido realizado → Pedido enviado → Pedido entregue**.

## 3. Diagrama de classes da camada de persistência (Lista 12B)

Todas as classes de persistência herdam da classe genérica `DAO`, que implementa o CRUD
e a gravação em JSON. Cada filha só informa o arquivo e a classe da entidade.

```mermaid
classDiagram
    class DAO {
        <<genérica>>
        #arquivo : str
        #classe : type
        #objetos : list
        +Inserir(obj)$
        +Listar()$ list
        +Listar_Id(id)$ obj
        +Atualizar(obj)$
        +Excluir(id)$
        +Abrir()$
        +Salvar()$
    }
    class ClienteDAO { arquivo = "clientes.json" }
    class EntregadorDAO { arquivo = "entregadores.json" }
    class CategoriaDAO { arquivo = "categorias.json" }
    class ProdutoDAO { arquivo = "produtos.json" }
    class VendaDAO { arquivo = "vendas.json" }
    class VendaItemDAO { arquivo = "vendaitens.json" }
    class AvaliacaoDAO { arquivo = "avaliacoes.json" }

    DAO <|-- ClienteDAO
    DAO <|-- EntregadorDAO
    DAO <|-- CategoriaDAO
    DAO <|-- ProdutoDAO
    DAO <|-- VendaDAO
    DAO <|-- VendaItemDAO
    DAO <|-- AvaliacaoDAO
```
