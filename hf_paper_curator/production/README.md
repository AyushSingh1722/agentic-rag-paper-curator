# HF Paper Curator — Production Service

A FastAPI-based production backend for ingesting, indexing, and serving
HuggingFace Daily Papers. This is a work in progress — the ingestion and
indexing pipelines are implemented; retrieval and query endpoints are next.

## What's Built

**App layer**
- FastAPI application with lifespan management and versioned routing (`/api/v1`)
- Pydantic-settings config with environment-prefixed nested settings for every
  service dependency — HF source, PostgreSQL, OpenSearch, Ollama, Langfuse,
  Telegram, chunking, and data paths
- Dependency injection via `SettingsDep` for clean per-request settings access

**Ingestion pipeline**
- HF Daily Papers scraper rewritten as a production service
  (`services/ingestion/scraper.py`) — rate limiting, retry logic, configurable
  comment scraping, raw response persistence
- `HFDailyIngestionService` orchestrates scraping and storage for a given date
- CLI runner: `python -m hf_paper_curator.production.run_ingestion --date YYYY-MM-DD`

**Indexing pipeline**
- `HFDailyIndexingService` with an `OpenSearchHFIndexBackend` — chunks papers
  and writes to OpenSearch with 1024-dim vector index
- CLI runner: `python -m hf_paper_curator.production.run_indexing --date YYYY-MM-DD`

**Storage and model interfaces**
- SQLAlchemy-based storage layer with PostgreSQL models (`db/`)
- Abstract model provider interface with Ollama backend (`services/models/`) —
  swappable to Azure OpenAI or Anthropic via config

**Schemas**
- Pydantic schemas for normalized HF paper representation, ingestion results,
  and indexing results (`schemas/`)

## What's Not Yet Built

- Retrieval service and semantic search endpoints
- Report generation service
- Telegram bot integration (config scaffolded, not wired)
- API endpoints beyond `/api/v1/health`

## Structure

```
production/
├── main.py               # FastAPI app and lifespan
├── config.py             # Nested pydantic-settings config
├── dependencies.py       # SettingsDep injection
├── run_ingestion.py      # Ingestion CLI runner
├── run_indexing.py       # Indexing CLI runner
├── routers/
│   └── health.py
├── schemas/
│   ├── papers.py         # Normalized HF paper schema
│   ├── ingestion.py      # Ingestion result schema
│   └── indexing.py       # Indexing result schema
├── services/
│   ├── ingestion/        # Scraper + ingestion service
│   ├── indexing/         # Chunker + OpenSearch backend
│   ├── models/           # Abstract model provider + Ollama
│   └── storage/          # Abstract storage + SQLAlchemy
└── db/
    ├── models.py          # SQLAlchemy ORM models
    └── sqlalchemy.py      # Session and engine setup
```

## Config

All settings are environment-variable driven with `HF__` prefix for top-level
and nested prefixes per service (e.g. `HF_OPENSEARCH__HOST`,
`HF_OLLAMA__ANALYSIS_MODEL`). Copy `.env.example` from the repo root and set
values before running.
