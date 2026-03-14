# ⬡ Forum Site — Fullstack CRUD Project

Este é um projeto de um fórum de discussão simples e moderno, construído para demonstrar habilidades de desenvolvimento Fullstack.

## 🚀 Tecnologias Utilizadas

### Backend
*   **FastAPI**: Framework Python de alta performance para a API.
*   **SQLAlchemy 2.0**: ORM para comunicação com o banco de dados.
*   **PostgreSQL**: Banco de dados relacional robusto.
*   **Pydantic v2**: Validação de dados e schemas.
*   **JWT (JSON Web Tokens)**: Autenticação segura via tokens.
*   **Alembic**: Gerenciamento de migrações de banco de dados.

### Frontend
*   **Next.js 15+ (App Router)**: Framework React para o frontend.
*   **TypeScript**: Tipagem estática para maior segurança do código.
*   **Tailwind CSS**: Estilização moderna e responsiva com efeitos de Dark Mode e Glassmorphism.

---

## ✨ Funcionalidades

*   [x] **CRUD de Tópicos**: Criar, ler, editar e excluir discussões.
*   [x] **Sistema de Comentários**: Respostas em tópicos com suporte a replies aninhados.
*   [x] **Autenticação**: Registro e login de usuários com senhas criptografadas (bcrypt).
*   [x] **Moderação**: Sistema de Roles (Admin) que permite excluir qualquer conteúdo.
*   [x] **Paginação e Filtros**: Navegação eficiente por categorias e páginas.

---

## 🛠 Como Rodar o Projeto

### Pré-requisitos
*   Python 3.12+
*   Node.js 20+
*   PostgreSQL rodando localmente

### 1. Configuração do Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
pip install -r requirements.txt
# Crie um arquivo .env no backend baseando-se no .env.example
alembic upgrade head
uvicorn app.main:app --reload
```

### 2. Configuração do Frontend
```bash
cd frontend
npm install
npm run dev
```

O site estará disponível em `http://localhost:3000` e a documentação da API em `http://localhost:8000/docs`.
