# Como executar o Sistema de Comércio Eletrônico

## 1. Pré-requisitos

- **Python 3.10 ou mais recente**. Para conferir, rode `python --version`.
- **pip**, que já vem junto com o Python.

## 2. Instalar as dependências

Abra um terminal na pasta raiz do projeto (a que contém o `requirements.txt`) e rode:

```bash
pip install -r requirements.txt
```

Isso instala o **Streamlit** (a interface) e o **pandas** (as tabelas).

## 3. Iniciar a aplicação

```bash
cd src
python -m streamlit run index.py
```

O navegador deve abrir sozinho. Se não abrir, entre em **http://localhost:8501**.

> Na primeira execução, o Streamlit pode pedir um e-mail no terminal. Deixe em branco e aperte **Enter**.

## 4. Entrar no sistema

| Usuário | Como acessar |
|---|---|
| **Admin** | e-mail `admin`, senha `admin`. Essa conta é criada sozinha na primeira execução. |
| **Cliente** | Crie a conta em **Abrir conta → Cliente** e depois entre com o e-mail e a senha cadastrados. |
| **Entregador** | Crie a conta em **Abrir conta → Entregador** e depois entre com o e-mail e a senha cadastrados. |

O menu lateral muda de acordo com o tipo de usuário que entrou. Para trocar de usuário, clique em **Sair do sistema**.

## 5. Onde ficam os dados

- Os cadastros, carrinhos e vendas são gravados em arquivos JSON na pasta `src/data/`.
- As fotos dos produtos ficam em `src/data/fotos/`.
- Para **começar do zero**, desligue a aplicação e apague a pasta `src/data/`. Na próxima execução, só o admin vai existir.

## 6. Encerrar a aplicação

Fechar a aba do navegador **não** desliga o servidor. No terminal onde o Streamlit está rodando, aperte **Ctrl+C**.

## Problemas comuns

| Problema | Solução |
|---|---|
| `No module named 'streamlit'` | Rode `pip install -r requirements.txt` de novo. |
| `streamlit: command not found` | Use `python -m streamlit run index.py`. |
| `No module named 'service'` ou `'models'` | Rode o comando de dentro da pasta `src`. |
| A aplicação abriu na porta 8502 | Já existe outro Streamlit usando a porta 8501. Feche o outro ou use o endereço com 8502. |
