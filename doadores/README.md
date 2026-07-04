# 🩸 HemoVida — Sistema de Registro de Doadores de Sangue

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.x-000000?logo=flask&logoColor=white)
![JSON](https://img.shields.io/badge/Persist%C3%AAncia-JSON-yellow)
![Status](https://img.shields.io/badge/status-projeto%20acad%C3%AAmico-blue)

Sistema web para gerenciamento de doadores de sangue, desenvolvido em **Flask** com persistência em arquivo JSON. Projeto acadêmico desenvolvido em grupo, com login de acesso, cadastro de doadores e consulta com filtros.

> 📚 **Projeto acadêmico em grupo.** Desenvolvido em conjunto por todos os integrantes listados abaixo, como parte de um trabalho de faculdade/curso.

## 🔗 Acesso rápido

- [Visão geral](#-visão-geral)
- [Screenshots](#-screenshots)
- [Tecnologias](#-tecnologias)
- [Funcionalidades](#-funcionalidades)
- [Como rodar](#-como-rodar-no-vs-code)
- [Estrutura do projeto](#-estrutura-de-arquivos)
- [Integrantes](#-integrantes-do-grupo)

---

## 🎯 Visão geral

O **HemoVida** é um sistema de cadastro e consulta de doadores de sangue, pensado para bancos de sangue ou postos de coleta organizarem seus registros de forma simples. O sistema conta com:

- **Login de acesso** para proteger a área de gestão
- **Cadastro de doadores** com dados de contato, tipo sanguíneo e histórico de doação
- **Consulta com filtros** por nome, cidade e tipo sanguíneo
- **Exclusão de registros**

---

## 📸 Screenshots

> 🚧 Screenshots em breve — telas de login, cadastro e consulta.

<!--
**Tela de login**
![Login](assets/login.png)

**Cadastro de doadores**
![Cadastro](assets/cadastro.png)

**Consulta e filtros**
![Consulta](assets/consulta.png)
-->

---

## 🛠️ Tecnologias

| Camada | Tecnologia |
|---|---|
| Backend | Python 3, Flask |
| Persistência | Arquivo JSON (`doadores.json`) |
| Frontend | HTML5, CSS3, Jinja2 (templates) |
| Sessão | Flask session (login simples) |

---

## 📱 Funcionalidades

- ✅ Login com autenticação de usuário
- ✅ Menu principal com painel de informações
- ✅ Cadastro de doadores (nome, tipo sanguíneo, data de nascimento, telefone, e-mail, cidade, última doação)
- ✅ Consulta com filtro por nome, cidade e tipo sanguíneo
- ✅ Exclusão de doadores
- ✅ Persistência simples em arquivo JSON, sem necessidade de banco de dados

---

## ✅ Como rodar no VS Code

### 1. Pré-requisitos
- Python 3.8 ou superior instalado
- Abra a pasta `doadores` no VS Code

### 2. Instalar dependências

Abra o terminal no VS Code (Ctrl + `) e rode:

```bash
pip install -r requirements.txt
```

### 3. Rodar o sistema

```bash
python app.py
```

### 4. Acessar

- **Sistema:** http://localhost:5000
- **Usuário:** `admin`
- **Senha:** `1234`

> ⚠️ Credenciais fixas no código — indicado apenas para fins acadêmicos/demonstração. Veja a seção [Melhorias futuras](#-melhorias-futuras) para o que seria necessário antes de um uso real.

---

## 📁 Estrutura de arquivos

```
doadores/
├── app.py                  # Servidor Flask (backend)
├── doadores.json           # Arquivo de dados (criado automaticamente)
├── requirements.txt        # Dependências Python
├── README.md               # Este arquivo
├── assets/                 # Imagens usadas no README (screenshots)
├── templates/
│   ├── login.html          # Tela de login
│   ├── menu.html           # Menu principal
│   ├── cadastro.html       # Formulário de cadastro
│   └── consulta.html       # Relatório de doadores
└── static/
    └── css/
        └── estilo.css      # Estilos da interface
```

---

## 🚀 Melhorias futuras

- Migrar a persistência de JSON para um banco de dados relacional (SQLite/PostgreSQL)
- Hash de senha em vez de usuário/senha fixos no código
- Validação de campos no backend (e-mail, telefone, datas)
- Edição de doadores já cadastrados (hoje só é possível cadastrar ou excluir)
- Testes automatizados

---

## 👥 Integrantes do grupo

- Gabriel Rodrigues Freitas
- Msilva261 ([GitHub](https://github.com/marymours013))
- Rafael Porto Barbosa ([GitHub](https://github.com/RafaelPorto10))
