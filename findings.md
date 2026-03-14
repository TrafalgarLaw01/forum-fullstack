# Findings.md — Research Vault

## NotebookLM Status
- **Status**: ⚠ Indisponível (erro 400 persistente)
- **Fallback**: Pesquisa web utilizada como fonte secundária
- **Ação pendente**: Retentar NotebookLM quando disponível

---

## Pesquisas Realizadas

### Q1: Estrutura de Projeto FastAPI + SQLAlchemy + Alembic
- **Fonte**: Web search (NotebookLM indisponível)
- **Resposta resumida**:
  - Separação clara de concerns: `models/`, `schemas/`, `routers/`, `crud/`
  - Um arquivo por entidade em cada diretório
  - `config.py` com Pydantic `BaseSettings` para variáveis de ambiente
  - `database.py` centraliza engine, SessionLocal e Base
  - Alembic em diretório separado na raiz do backend
- **Impacto na decisão**: Adotaremos a estrutura modular com um arquivo por entidade em cada camada

### Q2: Schemas Pydantic v2 para CRUD
- **Fonte**: Web search (NotebookLM indisponível)
- **Resposta resumida**:
  - Schemas separados: `Base`, `Create`, `Update`, `Response` por entidade
  - `Update` schemas com todos os campos `Optional` para suportar PATCH
  - Usar `ConfigDict(from_attributes=True)` em vez do antigo `orm_mode=True` (Pydantic v2)
  - `Field()` para validação granular (min_length, max_length, etc.)
  - `extra='forbid'` no ConfigDict para rejeitar campos extras
  - Schemas separados dos modelos ORM — nunca misturar
- **Impacto na decisão**: Usaremos Pydantic v2 com `from_attributes=True` e schemas dedicados por operação CRUD

### Q3: Configuração Alembic env.py para PostgreSQL
- **Fonte**: Web search (NotebookLM indisponível)
- **Resposta resumida**:
  - Para async: usar `alembic init -t async` na criação
  - `target_metadata` deve importar `Base.metadata` de todos os models
  - `sqlalchemy.url` deve vir do `.env` via config
  - Para sync (mais simples para projetos iniciais): template padrão funciona bem
- **Impacto na decisão**: Começaremos com Alembic sync (mais simples), podendo migrar para async depois

### Q4: Dependency Injection para Database Sessions
- **Fonte**: Web search (NotebookLM indisponível)
- **Resposta resumida**:
  - Padrão session-per-request usando `Depends()` com yield
  - Função `get_db()` que yield SessionLocal e fecha no finally
  - Garante uma sessão fresca por request e cleanup automático
  - Nunca criar sessões globais ou compartilhadas entre requests
- **Impacto na decisão**: Usaremos `get_db` com yield como dependency padrão em todos os routers

---

## Versões de Referência Confirmadas (a validar com usuário)
| Componente | Versão Recomendada | Notas |
|---|---|---|
| Python | 3.13.3 | Confirmado no venv |
| FastAPI | ≥0.115 | Última estável |
| SQLAlchemy | ≥2.0 | ORM 2.0 style obrigatório |
| Pydantic | ≥2.0 | v2 com ConfigDict |
| Alembic | ≥1.13 | Template sync |
| PostgreSQL | ≥16 | Confirmar com usuário |
| Next.js | ≥14 | App Router |
| Node.js | ≥20 LTS | Confirmar com usuário |
