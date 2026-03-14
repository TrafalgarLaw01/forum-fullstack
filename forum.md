# Forum.md — Project Constitution

## Stack & Versions

| Componente    | Versão         | Notas                                       |
|--------------|----------------|---------------------------------------------|
| Python       | 3.13.3         | Confirmado no venv                           |
| FastAPI      | ≥0.115         | Última estável, com OAuth2PasswordBearer     |
| SQLAlchemy   | ≥2.0           | ORM 2.0 style, mapped_column                 |
| Pydantic     | ≥2.0           | v2 com ConfigDict, from_attributes=True      |
| Alembic      | ≥1.13          | Template sync, migrações manuais             |
| PostgreSQL   | ≥16            | ✅ Rodando localmente                        |
| Next.js      | ≥14            | App Router + TypeScript + ESLint + Tailwind  |
| Node.js      | 24.12.0        | ✅ Confirmado na máquina                     |
| npm          | 11.6.3         | ✅ Confirmado na máquina                     |
| Tailwind CSS | ≥4.0           | Incluído via create-next-app                 |
| passlib      | ≥1.7           | bcrypt hashing                               |
| python-jose  | ≥3.3           | JWT encode/decode                            |

---

## Data Models

### User
```
Tabela: users

| Campo           | Tipo              | Constraints                    |
|-----------------|-------------------|--------------------------------|
| id              | Integer (PK)      | autoincrement                  |
| username        | String(50)        | unique, not null, indexed      |
| email           | String(255)       | unique, not null, indexed      |
| hashed_password | String(255)       | not null                       |
| is_admin        | Boolean           | default=False                  |
| is_active       | Boolean           | default=True                   |
| created_at      | DateTime(tz)      | server_default=now()           |
```

**Pydantic Schemas:**
- `UserBase`: username, email
- `UserCreate`: username, email, password (min 8 chars)
- `UserResponse`: id, username, email, is_admin, is_active, created_at (from_attributes=True)
- `Token`: access_token, token_type
- `TokenData`: user_id (Optional[int])

---

### Topic
```
Tabela: topics

| Campo      | Tipo              | Constraints                     |
|------------|-------------------|---------------------------------|
| id         | Integer (PK)      | autoincrement                   |
| title      | String(200)       | not null                        |
| content    | Text              | not null                        |
| category   | String(50)        | not null, indexed               |
| author_id  | Integer (FK)      | → users.id, not null            |
| created_at | DateTime(tz)      | server_default=now()            |
| updated_at | DateTime(tz)      | onupdate=now(), nullable        |
```

**Categorias válidas** (Enum string, validadas no Pydantic):
- `general`, `technology`, `off-topic`, `announcements`, `help`

**Relacionamentos:**
- `author` → User (many-to-one, back_populates="topics")
- `comments` → Comment (one-to-many, back_populates="topic", cascade="all, delete-orphan")

**Pydantic Schemas:**
- `TopicBase`: title (min 3, max 200), content (min 1), category
- `TopicCreate(TopicBase)`: herda tudo
- `TopicUpdate`: title (Optional), content (Optional), category (Optional)
- `TopicResponse(TopicBase)`: id, author_id, created_at, updated_at, author (UserResponse), comment_count (int)
- `TopicListResponse`: list[TopicResponse], total (int), page (int), per_page (int)

---

### Comment
```
Tabela: comments

| Campo      | Tipo              | Constraints                     |
|------------|-------------------|---------------------------------|
| id         | Integer (PK)      | autoincrement                   |
| content    | Text              | not null                        |
| topic_id   | Integer (FK)      | → topics.id, not null           |
| author_id  | Integer (FK)      | → users.id, not null            |
| parent_id  | Integer (FK)      | → comments.id, nullable         |
| created_at | DateTime(tz)      | server_default=now()            |
| updated_at | DateTime(tz)      | onupdate=now(), nullable        |
```

**Relacionamentos:**
- `topic` → Topic (many-to-one, back_populates="comments")
- `author` → User (many-to-one, back_populates="comments")
- `parent` → Comment (self-referential, many-to-one, remote_side=[id])
- `replies` → Comment (one-to-many, back_populates="parent")

**Pydantic Schemas:**
- `CommentBase`: content (min 1)
- `CommentCreate(CommentBase)`: topic_id (int), parent_id (Optional[int])
- `CommentUpdate`: content (Optional)
- `CommentResponse(CommentBase)`: id, topic_id, author_id, parent_id, created_at, updated_at, author (UserResponse)

---

## API Contract

### Auth Endpoints

| Method | Path             | Auth       | Request Body  | Response          | Success | Errors          |
|--------|------------------|------------|---------------|-------------------|---------|-----------------|
| POST   | `/auth/register` | Public     | UserCreate    | UserResponse      | 201     | 400, 409        |
| POST   | `/auth/login`    | Public     | OAuth2 Form   | Token             | 200     | 401             |
| GET    | `/auth/me`       | Protected  | —             | UserResponse      | 200     | 401             |

**Dependency**: `get_current_user` → OAuth2PasswordBearer + JWT decode

---

### Topics Endpoints

| Method | Path             | Auth         | Request Body  | Response             | Success | Errors          |
|--------|------------------|------------- |---------------|----------------------|---------|-----------------|
| GET    | `/topics`        | Public       | —             | TopicListResponse    | 200     | —               |
| GET    | `/topics/{id}`   | Public       | —             | TopicResponse        | 200     | 404             |
| POST   | `/topics`        | Protected    | TopicCreate   | TopicResponse        | 201     | 401, 422        |
| PUT    | `/topics/{id}`   | Owner        | TopicUpdate   | TopicResponse        | 200     | 401, 403, 404   |
| DELETE | `/topics/{id}`   | Owner+Admin  | —             | {"detail": "ok"}     | 200     | 401, 403, 404   |

**Query params GET /topics**: `category` (str, optional), `page` (int, default=1), `per_page` (int, default=20)

---

### Comments Endpoints

| Method | Path               | Auth         | Request Body   | Response           | Success | Errors          |
|--------|---------------------|------------- |----------------|--------------------|---------|-----------------|
| GET    | `/comments`         | Public       | —              | list[CommentResponse] | 200  | —               |
| POST   | `/comments`         | Protected    | CommentCreate  | CommentResponse    | 201     | 401, 404, 422   |
| PUT    | `/comments/{id}`    | Owner        | CommentUpdate  | CommentResponse    | 200     | 401, 403, 404   |
| DELETE | `/comments/{id}`    | Owner+Admin  | —              | {"detail": "ok"}   | 200     | 401, 403, 404   |

**Query params GET /comments**: `topic_id` (int, required)

---

## Architectural Rules

1. **Schema-First**: forum.md é finalizado antes de qualquer arquivo .py ser criado
2. **Pydantic antes do Router**: schema definido antes da rota que o usa
3. **ORM antes do CRUD**: modelo definido antes da função que o consulta
4. **Session-per-Request**: `get_db()` com yield como dependency em todos os routers
5. **Separação de camadas**: models/ ≠ schemas/ ≠ crud/ ≠ routers/
6. **Um arquivo por entidade** em cada camada (user.py, topic.py, comment.py)
7. **Sem lógica de negócio nos modelos**: Pydantic só valida, lógica fica no CRUD/router
8. **Alembic para todas as migrações**: nunca alterar schema via create_all() em produção

---

## Behavioral Constraints

1. ❌ **SEM** provedores de auth externos (Auth0, Firebase, etc.)
2. ❌ **SEM** Docker (desenvolvimento local com venv apenas)
3. ❌ **SEM** over-engineering (sem Closure Tables, sem event sourcing)
4. ❌ **SEM** rich text/HTML nos posts (texto simples ou Markdown apenas)
5. ❌ **SEM** bibliotecas extras não aprovadas (stack travada conforme acima)
6. ✅ **Auth local**: passlib/bcrypt para hash + python-jose para JWT
7. ✅ **Adjacency List**: parent_id para respostas a comentários (1 nível simples)
8. ✅ **Categorias como string/Enum**: validadas no Pydantic, sem tabela extra
9. ✅ **PostgreSQL local ou cloud dev**: sem requisito de container

---

## Maintenance Log

| Data       | Alteração                          | Autor   |
|------------|------------------------------------|---------|
| 2026-03-13 | Criação inicial — escopo completo  | FORGE   |
