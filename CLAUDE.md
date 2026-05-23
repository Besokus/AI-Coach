# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Workflow Classification (L0–L3)

| Level | Scope | Auto-Confirm |
|-------|-------|-------------|
| **L0** | Read-only: docs, code reading, search, analysis | ✅ Auto |
| **L1** | Edit: single-file changes, tests, simple bug fixes | ✅ Auto |
| **L2** | Edit: multi-file changes, refactors, new features | ✅ Auto (within scope rules) |
| **L3** | Edit: cross-module, breaking changes, dependency changes | ❌ Confirm required |

For L3, pause and present a brief plan (scope, approach, risk) before acting.

## Project Overview

AI Coach 后端系统 (IntelliCore Tech) — 健身教练 AI 辅助平台。当前处于**架构设计与骨架落地阶段**，不是业务功能完整实现期。

后端采用 **Go 实时接入层 + Python 业务与 AI 中台**的双语言演进方向，通过事件总线（Kafka/Redis Stream）解耦。

## Quick Start

```bash
# 启动基础设施 (MySQL + Redis)
docker-compose up -d

# 启动 Python FastAPI 后端 (开发模式)
cd 04_后端API/backend
uvicorn app.main:app --reload --port 8000

# 或从项目根目录
cd 04_后端API/backend && python -m app.main
```

### Dependencies

```bash
cd 04_后端API/backend
pip install -r requirements.txt  # or pip install -e . if pyproject.toml exists
```

### Development

```bash
# 代码检查 - 编译验证
python -m compileall backend/app

# 代码格式化
black backend/app/
isort backend/app/

# 类型检查
mypy backend/app/ --ignore-missing-imports

# 测试
pytest backend/tests/ -v
pytest backend/tests/test_auth.py -v  # single test file
```

## Architecture

### Service Split

| Service | Language | Responsibility |
|---------|----------|----------------|
| Realtime Gateway | Go | Device high-concurrency access, WebSocket/MQTT, data validation, event production to Kafka |
| Business API | Python (FastAPI) | REST API for users, devices, training sessions, reports |
| AI Coach | Python | LLM orchestration, RAG, training report generation |
| Worker | Python | Async task consumer (Kafka/Redis Stream -> TimescaleDB/AI analysis) |

### Module Structure (Python)

```
backend/app/
├── main.py              # FastAPI app entry, CORS, startup events
├── config.py            # Settings via pydantic-settings + env variables
├── database.py          # Async SQLAlchemy engine, session factory, init/drop
├── models.py            # SQLAlchemy ORM models (User, EmailVerificationCode)
├── schemas.py           # Pydantic request/response schemas
├── auth.py              # Password hashing (bcrypt), JWT create/decode
├── utils.py             # Shared utility functions
├── routers/             # Route handlers (thin)
│   ├── auth.py          # /auth/register, /auth/login, /auth/me, /auth/verify-email
│   ├── users.py         # (skeleton)
│   ├── files.py         # (skeleton)
│   ├── admin.py         # (skeleton)
│   └── ws.py            # (skeleton)
└── services/            # Business logic layer
    ├── auth.py          # User registration, email verification, login (Redis + async SMTP)
    ├── ai_core.py       # (placeholder)
    ├── ai_proxy.py      # (placeholder)
    ├── ai_customer.py   # (placeholder)
    └── r2.py            # (placeholder - object storage)
```

### Domain Modules (skeletons, under `backend/app/modules/`)

- **identity** — Users, auth, RBAC, profiles
- **device** — Device registration, binding, auth, status
- **training** — Training plans, sessions, action library
- **metrics** — Time-series motion data, aggregation, cold/hot tiering
- **ai_coach** — AI Coach, report generation, LLM orchestration
- **rag** — Knowledge base, chunking, embedding, vector search
- **smartform** — SmartForm adapter, anti-corruption layer
- **reporting** — Reports, trend analysis, coach dashboard
- **notification** — Notifications, real-time feedback, push
- **shared** — Common events, error codes, idempotency, tracing

### Go Realtime Gateway (`services/go-realtime-gateway/`)

Reserved directory — not yet implemented. Planned tech: Go 1.22+, gorilla/websocket, Kafka (segmentio/kafka-go), MQTT via EMQX.

## Tech Stack

| Component | Technology |
|-----------|------------|
| REST API | Python FastAPI (async) |
| ORM | SQLAlchemy 2.0 (async) + aiomysql |
| Auth | bcrypt (passlib) + JWT (python-jose) |
| Cache/Session | Redis (aioredis) |
| Email | SMTP via QQ (aiosmtplib) |
| Realtime | Go WebSocket/MQTT (planned) |
| Event Bus | Kafka (long-term) / Redis Stream (transition) |
| Main DB | PostgreSQL (preferred) |
| Time-series | TimescaleDB |
| Vector DB | pgvector / Qdrant |
| Object Storage | Cloud R2 / S3 |

## Design Principles (from AGENTS.md)

- Architecture-first: all significant changes start with docs, not code
- Event-driven decoupling between Go and Python layers
- Modules communicate through service interfaces, events, and DTOs — not direct internal access
- LLM calls must NOT be synchronous dependencies in real-time feedback paths
- Every distributed operation considers: idempotency, retry, dead letter, timeout, circuit breaker, tracing

## Current Phase Constraints

- **Do NOT** implement complete business functions
- **Do NOT** connect to real production databases, Kafka, LLM, or SmartForm
- **OK to**: create module skeletons, interface contracts, DTOs, event models, abstract interfaces, placeholder implementations
- All code skeletons must be clearly marked as "design skeleton / example / placeholder, NOT complete implementation"

## Documentation

All backend docs are under `docs/` (project root):
- `architecture/` — Service split, data flow, deployment evolution
- `decisions/` — ADR records (ADR-0001 through ADR-0004)
- `modules/` — Per-module design docs
- `data-design/` — Business DB, time-series DB, vector DB, cold/hot tiering
- `api-events/` — REST spec, WebSocket/MQTT, internal events & topics
- `reliability/` — Concurrency, idempotency, circuit breaker, observability

Interview materials under `06_文档资料/` cover full business chain explanation, market analysis, and interview Q&A.

## Workflow Files

- `process.md` — Session-by-session progress log
- `findings.md` — Architectural findings and design decisions
- `task_plan.md` — Phase plans and task tracking

## Git Conventions

Commit messages in Chinese. Conventional commit format (`docs:`, `feat:`, `chore:`, `refactor:`, etc.). See `AGENTS.md` for details.

## Python Version

Python 3.10+ (venv at `04_后端API/venv/`).

## Agent skills

### Issue tracker

GitHub Issues on `Besokus/AI-Coach`. See `docs/agents/issue-tracker.md`.

### Triage labels

Five canonical labels: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context layout. `CONTEXT.md` at repo root. ADRs at `docs/decisions/`. See `docs/agents/domain.md`.
