# 🏦 Sistema Bancário CLI

Sistema bancário via terminal desenvolvido em **Python** com persistência em **PostgreSQL**. Projeto criado como estudo prático de SQL, autenticação e organização de código em múltiplos módulos.

> Projeto pessoal desenvolvido durante o 2º semestre do curso de Ciência da Computação.

## ✨ Funcionalidades

- **Autenticação de usuários**
  - Registro e login com senhas protegidas por hash (Argon2)
  - Bloqueio automático de conta após tentativas de login inválidas
- **Operações bancárias**
  - Saque
  - Depósito
  - Transferência entre usuários
- **Painel administrativo**
  - Listagem de todos os usuários
  - Bloqueio/desbloqueio manual de contas
  - Reset de tentativas de login
  - Troca de senha de qualquer usuário
- **Auditoria**
  - Log de todas as transações realizadas
  - Log de todas as ações administrativas

## 🛠️ Tecnologias utilizadas

- Python 3
- PostgreSQL
- [psycopg](https://www.psycopg.org/) — driver de conexão com PostgreSQL
- [argon2-cffi](https://argon2-cffi.readthedocs.io/) — hash de senhas
- [colorama](https://pypi.org/project/colorama/) — cores no terminal
- [python-dotenv](https://pypi.org/project/python-dotenv/) — variáveis de ambiente

## 📋 Pré-requisitos

- Python 3.10+
- PostgreSQL instalado e rodando localmente
- Um banco de dados criado (ex: `login`)

## ⚙️ Como rodar o projeto

1. Clone o repositório
   ```bash
   git clone https://github.com/seu-usuario/seu-repositorio.git
   cd seu-repositorio
   ```

2. Crie um ambiente virtual (opcional, mas recomendado)
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate     # Windows
   ```

3. Instale as dependências
   ```bash
   pip install -r requirements.txt
   ```

4. Configure as variáveis de ambiente
   
   Copie o arquivo `.env.example` para `.env` e preencha com as suas credenciais do PostgreSQL:
   ```bash
   cp .env.example .env
   ```

5. Rode o projeto
   ```bash
   python main.py
   ```

   Na primeira execução, será solicitada a criação da senha do usuário administrador.

## 📁 Estrutura do projeto

```
├── main.py         # Ponto de entrada da aplicação
├── auth.py         # Login, registro e bloqueio de conta
├── admin.py        # Painel e funções administrativas
├── usuario.py       # Painel do usuário comum
├── transacoes.py    # Saque, depósito e transferência
├── database.py      # Conexão e queries com o PostgreSQL
├── logs.py          # Log de transações e ações administrativas
└── utils.py         # Funções utilitárias
```

## 🚧 Possíveis melhorias futuras

- [ ] Interface web (Flask/Django)
- [ ] Testes automatizados
- [ ] Uso de `NUMERIC` no lugar de `REAL` para valores monetários
- [ ] Suporte multiplataforma no limpar de tela (atualmente usa `cls`, específico do Windows)
- [ ] Separação mais clara entre camada de dados e camada de interface

## 📚 O que aprendi

Esse foi meu primeiro projeto utilizando um banco de dados relacional de verdade. Aprendi na prática sobre modelagem de tabelas, queries parametrizadas (proteção contra SQL Injection), hash seguro de senhas e organização de um projeto Python em múltiplos módulos.

## 📄 Licença

Este projeto é livre para fins de estudo.
