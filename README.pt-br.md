# Bank API

Uma API backend simples de banco desenvolvida com FastAPI que simula operações financeiras básicas, como criação de contas, depósitos, saques, transferências e histórico de transações.

---

## 🚀 Funcionalidades

- Criação de contas bancárias  
- Depósito de dinheiro  
- Saque (com validação de saldo)  
- Transferência entre contas  
- Registro de histórico de transações  
- Exclusão de conta (apenas se o saldo for zero)  
- Autenticação de usuários (JWT)  
- Hash de senha (armazenamento seguro)  
- Autorização: usuários só podem acessar suas próprias contas  

---

## 🧱 Estrutura do Projeto

```
app/
├── main.py        # Ponto de entrada da aplicação
├── database.py    # Configuração do banco de dados (SQLite + SQLAlchemy)
├── models.py      # Modelos do banco de dados
├── schemas.py     # Validação de dados (Pydantic)
├── users.py       # Rotas relacionadas aos usuários
├── money.py       # Operações financeiras
├── auth.py        # Autenticação de usuários
```

---

## 🛠️ Tecnologias

- Python  
- FastAPI  
- SQLAlchemy  
- SQLite  
- Uvicorn  
- Passlib (hash de senhas)  
- Python-JOSE (JWT)  

---

## 📦 Requisitos

- Python 3.10 ou superior  

---

## ▶️ Executando o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/Fernando-Ramon1/bank-api
cd bank-api
```

### 2. Criar ambiente virtual

```bash
python -m venv venv
```

### 3. Ativar o ambiente virtual

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/Mac:**

```bash
source venv/bin/activate
```

### 4. Instalar dependências

```bash
pip install -r requirements.txt
```

### 5. Rodar o servidor

```bash
uvicorn app.main:app --reload
```

---

## 📚 Documentação da API

Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

## 🔐 Autenticação

Esta API utiliza JWT (JSON Web Tokens):

1. Criar um usuário (`/auth/signup`)  
2. Fazer login (`/auth/login`)  
3. Utilizar o token no botão **Authorize** do Swagger  

---

## 📌 Observações

- Os dados são armazenados localmente usando SQLite (`bank.db`)  
- Os IDs são gerados automaticamente pelo banco de dados  
- Todas as transações são registradas para auditoria  

---

## 📈 Melhorias Futuras

- Controle de concorrência (transações/locking)  
- Suporte a PostgreSQL  
- Containerização com Docker  