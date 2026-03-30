# Bank API

Uma API bancária simples construída com FastAPI que simula operações financeiras como criação de contas, depósitos, saques, transferências e histórico de transações.

---

## 🚀 Funcionalidades

* Criar contas bancárias
* Depositar dinheiro
* Sacar dinheiro (com validação de saldo)
* Transferir entre contas
* Histórico de transações
* Deletar conta (apenas com saldo zero)

---

## 🧱 Estrutura do Projeto

```
app/
├── main.py        # Entrada da aplicação
├── database.py    # Configuração do banco (SQLite + SQLAlchemy)
├── models.py      # Modelos do banco
├── schemas.py     # Validação de dados (Pydantic)
├── users.py       # Rotas de contas
├── money.py       # Operações financeiras
```

---

## 🛠️ Tecnologias

* Python
* FastAPI
* SQLAlchemy
* SQLite
* Uvicorn

---

## 📦 Requisitos

* Python 3.10+

---

## ▶️ Como rodar o projeto

### 1. Clonar o repositório

```bash
git clone <url-do-repositorio>
cd bank-api
```

### 2. Criar ambiente virtual

```bash
python -m venv venv
```

### 3. Ativar ambiente virtual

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

Swagger:

```
http://127.0.0.1:8000/docs
```

---

## 🔥 Exemplos de uso

### Criar conta

```bash
curl -X POST http://127.0.0.1:8000/accounts \
-H "Content-Type: application/json" \
-d '{"owner": "Fernando"}'
```

### Depositar

```bash
curl -X POST http://127.0.0.1:8000/deposit \
-H "Content-Type: application/json" \
-d '{"account_id": 1, "amount": 100}'
```

---

## 📌 Observações

* Os dados são armazenados localmente em SQLite (`bank.db`)
* IDs são gerados automaticamente
* Transações são registradas para histórico

---

## 📈 Melhorias futuras

* Autenticação (JWT)
* Controle de concorrência
* Suporte a PostgreSQL
* Docker

---
