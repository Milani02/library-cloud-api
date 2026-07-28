# Library Cloud API

API RESTful desenvolvida com FastAPI para gestão de um acervo de livros, com importação automática de metadados via ISBN usando a Google Books API.

## Destaques técnicos

- Importação de livros por ISBN, buscando metadados na Google Books API
- ORM com SQLAlchemy (proteção contra SQL Injection)
- Validação de dados tipada com Pydantic
- Documentação automática via Swagger UI

## Tecnologias

- Python 3.10+
- FastAPI
- SQLAlchemy
- Pydantic
- SQLite
- `requests` (integração com Google Books API)

## Como executar

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/Mac
source .venv/bin/activate

pip install -r requirements.txt

uvicorn main:app --reload
```

Acesse a documentação interativa em `http://127.0.0.1:8000/docs`.
