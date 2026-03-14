# Task Plan — Master Checklist

## Folder Structure

```
forum-site/
├── backend/
│   ├── venv/                    ← ✅ Criado (Step 0)
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              ← FastAPI app factory, CORS, routers
│   │   ├── config.py            ← Pydantic BaseSettings (.env)
│   │   ├── database.py          ← SQLAlchemy engine + SessionLocal
│   │   ├── models/
│   │   │   ├── __init__.py      ← Re-export Base + todos os models
│   │   │   ├── user.py
│   │   │   ├── topic.py
│   │   │   └── comment.py
│   │   ├── schemas/
│   │   │   ├── __init__.py
│   │   │   ├── user.py          ← UserBase, UserCreate, UserResponse, Token
│   │   │   ├── topic.py         ← TopicBase, TopicCreate, TopicUpdate, TopicResponse
│   │   │   └── comment.py       ← CommentBase, CommentCreate, CommentUpdate, CommentResponse
│   │   ├── routers/
│   │   │   ├── __init__.py
│   │   │   ├── auth.py          ← /auth/register, /auth/login, /auth/me
│   │   │   ├── topics.py        ← /topics CRUD
│   │   │   └── comments.py      ← /comments CRUD
│   │   ├── crud/
│   │   │   ├── __init__.py
│   │   │   ├── user.py
│   │   │   ├── topic.py
│   │   │   └── comment.py
│   │   └── dependencies/
│   │       ├── __init__.py
│   │       ├── database.py      ← get_db()
│   │       └── auth.py          ← get_current_user(), get_admin_user()
│   ├── alembic/
│   │   ├── versions/
│   │   └── env.py
│   ├── alembic.ini
│   ├── requirements.txt
│   └── .env                     ← Nunca commitar
│
├── frontend/
│   ├── app/
│   │   ├── layout.tsx
│   │   ├── page.tsx             ← Home: lista de tópicos
│   │   ├── topics/
│   │   │   └── [id]/
│   │   │       └── page.tsx     ← Detalhe do tópico + comentários
│   │   └── auth/
│   │       ├── login/
│   │       │   └── page.tsx
│   │       └── register/
│   │           └── page.tsx
│   ├── components/
│   │   ├── TopicCard.tsx
│   │   ├── CommentThread.tsx
│   │   ├── TopicForm.tsx
│   │   ├── CommentForm.tsx
│   │   ├── Navbar.tsx
│   │   └── AuthForm.tsx
│   ├── lib/
│   │   └── api.ts               ← Typed fetch wrapper c/ JWT
│   ├── types/
│   │   └── index.ts             ← TS interfaces espelhando schemas
│   ├── next.config.js
│   ├── package.json
│   └── tsconfig.json
│
├── forum.md                     ← ✅ Project Constitution
├── task_plan.md                 ← ✅ Este arquivo
├── progress.md                  ← ✅ Running Log
└── findings.md                  ← ✅ Research Vault
```

---

## Phase 1 — Foundation (Backend Setup)

- [ ] Instalar dependências: `pip install fastapi uvicorn sqlalchemy alembic psycopg2-binary pydantic pydantic-settings passlib[bcrypt] python-jose[cryptography] python-multipart`
- [ ] Criar `requirements.txt` com `pip freeze`
- [ ] Criar `app/__init__.py`
- [ ] Criar `app/config.py` — BaseSettings (DATABASE_URL, SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES)
- [ ] Criar `.env` com valores de desenvolvimento
- [ ] Criar `app/database.py` — engine, SessionLocal, Base

## Phase 2 — Organize (Models + Schemas + Migrations)

- [ ] Criar `app/models/__init__.py`
- [ ] Criar `app/models/user.py` — ORM User conforme forum.md
- [ ] Criar `app/models/topic.py` — ORM Topic conforme forum.md
- [ ] Criar `app/models/comment.py` — ORM Comment conforme forum.md
- [ ] Criar `app/schemas/__init__.py`
- [ ] Criar `app/schemas/user.py` — UserBase, UserCreate, UserResponse, Token, TokenData
- [ ] Criar `app/schemas/topic.py` — TopicBase, TopicCreate, TopicUpdate, TopicResponse, TopicListResponse
- [ ] Criar `app/schemas/comment.py` — CommentBase, CommentCreate, CommentUpdate, CommentResponse
- [ ] Inicializar Alembic: `alembic init alembic`
- [ ] Configurar `alembic.ini` — sqlalchemy.url do .env
- [ ] Configurar `alembic/env.py` — target_metadata = Base.metadata
- [ ] Gerar migração inicial: `alembic revision --autogenerate -m "initial"`
- [ ] Aplicar migração: `alembic upgrade head`

## Phase 3 — Route (Dependencies + CRUD + Routers)

- [ ] Criar `app/dependencies/__init__.py`
- [ ] Criar `app/dependencies/database.py` — get_db() com yield
- [ ] Criar `app/dependencies/auth.py` — oauth2_scheme, get_current_user, get_admin_user
- [ ] Criar `app/crud/__init__.py`
- [ ] Criar `app/crud/user.py` — create_user, get_user_by_email, get_user_by_username, authenticate_user
- [ ] Criar `app/crud/topic.py` — create_topic, get_topics, get_topic, update_topic, delete_topic
- [ ] Criar `app/crud/comment.py` — create_comment, get_comments_by_topic, update_comment, delete_comment
- [ ] Criar `app/routers/__init__.py`
- [ ] Criar `app/routers/auth.py` — POST /register, POST /login, GET /me
- [ ] Criar `app/routers/topics.py` — GET list, GET detail, POST, PUT, DELETE
- [ ] Criar `app/routers/comments.py` — GET by topic, POST, PUT, DELETE
- [ ] Criar `app/main.py` — FastAPI app, include_router, CORS middleware

## Phase 4 — Generate (Frontend)

- [ ] Inicializar Next.js: `npx create-next-app@latest ./frontend`  (→ considerar: ui-ux-pro-max)
- [ ] Criar `types/index.ts` — interfaces TS espelhando Pydantic schemas
- [ ] Criar `lib/api.ts` — fetch wrapper com JWT auth
- [ ] Criar `app/layout.tsx` — layout global com Navbar  (→ considerar: ui-ux-pro-max)
- [ ] Criar `components/Navbar.tsx` — nav com auth state  (→ considerar: ui-ux-pro-max)
- [ ] Criar `app/auth/login/page.tsx` — form de login  (→ considerar: ui-ux-pro-max)
- [ ] Criar `app/auth/register/page.tsx` — form de registro  (→ considerar: ui-ux-pro-max)
- [ ] Criar `components/AuthForm.tsx` — form reutilizável  (→ considerar: ui-ux-pro-max)
- [ ] Criar `app/page.tsx` — home com lista de tópicos  (→ considerar: ui-ux-pro-max)
- [ ] Criar `components/TopicCard.tsx` — card de tópico  (→ considerar: ui-ux-pro-max)
- [ ] Criar `components/TopicForm.tsx` — form criar/editar tópico  (→ considerar: ui-ux-pro-max)
- [ ] Criar `app/topics/[id]/page.tsx` — detalhe + comentários  (→ considerar: ui-ux-pro-max)
- [ ] Criar `components/CommentThread.tsx` — thread com replies  (→ considerar: ui-ux-pro-max)
- [ ] Criar `components/CommentForm.tsx` — form de comentário  (→ considerar: ui-ux-pro-max)

## Phase 5 — Execute (Integração + Testes + Polish)

- [ ] Testar fluxo completo: register → login → criar tópico → comentar → editar → deletar
- [ ] Testar auth guards: acesso sem token, token inválido, non-owner edit/delete
- [ ] Testar admin delete em tópico/comentário de outro user
- [ ] Testar paginação de tópicos
- [ ] Testar filtro por categoria
- [ ] Testar comentários com parent_id (replies)
- [ ] Verificar CORS entre frontend (3000) e backend (8000)
- [ ] Polish final do frontend  (→ considerar: ui-ux-pro-max)
- [ ] Atualizar `progress.md` e `findings.md` com resultados finais
