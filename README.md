# Agentic RAG — arXiv Paper Curator

A production-grade agentic RAG system built on arXiv CS.AI papers, extended
with a HuggingFace Daily Papers curator for structured research intelligence.

## Why This Project

Keeping up with AI research is a real cost for anyone doing applied work. arXiv
receives roughly 30,000 submissions a month. Conference-accepted papers often
take months to appear as camera-ready versions — but the same work is usually
on arXiv the week it is done. The gap between "research exists" and "research
is discoverable" is an infrastructure problem, not an access problem.

I wanted to understand how production RAG systems are actually built — not the
tutorial version, but the full stack: ingestion pipelines, hybrid search,
local LLM inference, caching, observability, agentic workflows, and a
deployable interface. I replicated and extended a production RAG course
codebase, debugged significant infrastructure and code issues along the way,
deployed a working Telegram bot named **Athena**, and then extended the project
to a HuggingFace Daily Papers curator — a more research-relevant tool that
turns the daily trending paper feed into a structured, queryable intelligence
layer.

## Part 1 — Agentic RAG System (arXiv)

A 14-service Docker stack that ingests arXiv CS.AI papers, indexes them into
OpenSearch, and serves queries through a LangGraph agentic pipeline via
FastAPI and Telegram.

### Infrastructure

All 14 services run on a single host via Docker Compose with port remapping
throughout — standard ports were occupied on the shared server, so every
service runs on a non-default host port while containers communicate internally
via Docker service names on `rag-network`. All port mappings are configured in
`compose.yml`. Persistent data (paper metadata, indexed chunks, model weights,
Airflow logs) lives in named volumes so `docker compose down && up` restarts
everything without data loss.

| Container | Role | Standard Port |
|-----------|------|---------------|
| rag-api | FastAPI backend | 8000 |
| rag-airflow | Ingestion DAG scheduler | 8080 |
| rag-postgres | Paper metadata + parsed text | 5432 |
| rag-opensearch | BM25 + vector hybrid index | 9200 |
| rag-redis | Exact-query response cache | 6379 |
| rag-ollama | Local LLM inference | 11434 |
| rag-telegram-bot | Athena bot (dedicated process) | — |
| rag-langfuse-web | Tracing UI | 3000 |
| rag-langfuse-worker | Langfuse background processor | — |
| rag-langfuse-postgres | Langfuse metadata store | 5433 |
| rag-langfuse-redis | Langfuse queue | 6380 |
| rag-clickhouse | Langfuse analytics backend | — |
| rag-langfuse-minio | Langfuse object store | 9001 |
| rag-opensearch-dashboards | OpenSearch UI | 5601 |

### Ingestion Pipeline

The `arxiv_paper_ingestion` DAG runs Monday–Friday at 6 AM UTC
(`schedule="0 6 * * 1-5"`, `max_active_runs=1`). Five tasks run in strict
sequence with inter-task results passed via Airflow XCom:

~~~
setup_environment → fetch_daily_papers → index_papers_hybrid →
generate_daily_report → cleanup_temp_files
~~~

`fetch_daily_papers` calls `MetadataFetcher.fetch_and_process_papers()`:
`ArxivClient.fetch_papers()` queries the arXiv Atom API for `cat:cs.AI` with
date-range filtering → `_process_pdfs_batch()` downloads and parses PDFs
concurrently using two `asyncio.Semaphore` objects (one capping downloads, one
capping Docling parses) → `PaperRepository.upsert()` writes metadata and
parsed text into PostgreSQL with `parsed`/`indexed` state flags so re-runs
skip already-processed papers rather than reprocessing the full corpus.

### Parsing

Docling extracts structured document models — section headers, paragraphs,
tables — enabling section-aware chunking rather than blind token splitting.
PDFs are capped at 30 pages to keep parsing time bounded. A fallback parser
handles documents Docling cannot process. Corrupted cached PDFs trigger a
force redownload and retry before the paper is abandoned.

### Indexing and Hybrid Search

`HybridIndexingService.index_paper()` runs three steps per paper:

**Chunking** — `TextChunker.chunk_paper()` produces 600-word chunks with
100-word overlap, respecting Docling's section boundaries when available.
Each chunk carries `ChunkMetadata` recording chunk index, word count, char
offsets, and section title.

**Embedding** — `JinaEmbeddingsClient.embed_passages()` sends chunks to
Jina's API in batches of 20 (1024-dim vectors from `jina-embeddings-v3`).
Batch size of 20 was the fix for `429 Too Many Requests` failures; the client
also implements exponential backoff for 429 and 5xx responses.

**Indexing** — `OpenSearchClient.bulk_index_chunks()` writes each chunk to
`arxiv-papers-chunks` with `chunk_text` analyzed for BM25 and `embedding`
stored as a `knn_vector`. Paper metadata is denormalized into each chunk
document to avoid Postgres joins at query time.

Hybrid retrieval uses `HYBRID_RRF_PIPELINE` with `rank_constant=60`. RRF
scores each candidate as `1 / (k + rank)` — BM25 and k-NN each produce
independent ranked lists, and per-document scores are summed. RRF sidesteps
score normalization entirely because it operates on rank positions, not raw
scores — BM25 scores and cosine similarities are on incompatible scales, and
RRF avoids that problem cleanly. BM25 and vector search fail on complementary
query types: BM25 reliably retrieves exact technical terms (model names,
dataset acronyms, method names) that embedding space can miss for rare tokens;
vector search handles semantic paraphrase that keyword matching misses.

### RAG Pipeline

**Standard RAG (`/ask`):**
Redis cache check (6-hour TTL, exact parameter match) → `embed_query()` →
`search_unified()` (hybrid BM25 + k-NN, fallback to BM25-only if Jina fails)
→ `RAGPromptBuilder.create_structured_prompt()` → `OllamaClient.generate_rag_answer()`
→ cache store → response. End-to-end latency: 7.7s on llama3.2:1b. Cache hit
latency: 131ms.

**Streaming RAG (`/stream`):**
Identical retrieval path, but generation calls `generate_rag_answer_stream()`
— an async generator yielding Ollama's partial tokens as they arrive. Response
is server-sent events: a metadata event (`sources`, `chunks_used`,
`search_mode`) → one `data:` event per token → a final `done: true` event.
Time to first token: 3.7s. Cache hits are also served through SSE, splitting
the cached answer word-by-word to maintain a consistent streaming contract
regardless of whether the response is live-generated or cached.

**Agentic RAG (`/ask-agentic`):**
`AgenticRAGService.ask()` compiles and runs a `StateGraph(AgentState)` with
seven nodes:

| Node | Role |
|------|------|
| `guardrail` | Scores query for topic relevance; routes in-scope to `retrieve`, out-of-scope to early exit |
| `out_of_scope` | Returns a response without retrieval and terminates |
| `retrieve` | Issues a LangGraph tool call to the retriever |
| `tool_retrieve` | `ToolNode` executing the retriever against OpenSearch |
| `grade_documents` | LLM binary judgment on combined retrieved context; routes to `generate_answer` or `rewrite_query` |
| `rewrite_query` | LLM reformulates the query and loops back to `retrieve` |
| `generate_answer` | Generates final grounded answer and terminates |

The routing from `grade_documents` creates the retry loop — if retrieved
context is judged not relevant, the query is rewritten and retrieval runs
again, tracked by `retrieval_attempts` in `AgentState`. Each response returns
`answer`, `sources`, `chunks_used`, `reasoning_steps`, and a `trace_id` for
Langfuse lookup.

Two LLM models available via Ollama: `llama3.2:1b` (default, speed) and
`qwen2.5:7b` (quality).

### Observability

Every request through `/ask`, `/stream`, and `/ask-agentic` is traced in
Langfuse. Standard RAG traces use `RAGTracer` with explicit child spans:
`trace_embedding`, `trace_search`, `trace_prompt_construction`,
`trace_generation`. Agentic traces use `langfuse.langchain.CallbackHandler()`
attached to the graph invocation config — nodes are captured automatically
because the handler inherits the active span context without explicit threading
through individual nodes. The `trace_id` returned in agentic responses maps
directly to the corresponding Langfuse trace for post-hoc inspection of which
documents were retrieved, what prompt was assembled, and where time was spent.
A `/feedback` endpoint accepts a `trace_id` and records a user score against
that trace.

### Telegram Bot — Athena

Athena runs as a dedicated single-process container (`rag-telegram-bot`),
entirely separate from the API worker pool. The reason: Telegram's long-polling
model allows exactly one active consumer per bot token. When the bot was
embedded in the multi-worker API process, each Uvicorn worker started its own
polling loop and Telegram rejected all but the first with `409 Conflict`.
Isolating it into its own container eliminated the conflict permanently.

Athena supports `/search <keywords>` (hybrid retrieval, up to 5 results) and
free-text questions (full RAG pipeline: cache check → embedding → OpenSearch
→ prompt → Ollama → cache store → reply). The bot calls service objects
directly rather than the FastAPI HTTP API.

### Replication Challenges

The replication was not straightforward. Key issues encountered and resolved:

- **Async/sync mismatches** — coroutine passed instead of parsed content
  where an async function was called without `await`; Docling's synchronous
  implementation wrapped in a thread to fit the async pipeline cleanly
- **Missing system library** — Docling required `libGL.so.1` absent from
  the Airflow container; fixed by updating the Airflow Dockerfile
- **OpenSearch disk watermark** — index became read-only when disk usage
  crossed the flood-stage watermark; not a code failure, an infrastructure one
- **Jina 429 rate limits** — fixed by capping batch size to 20 and adding
  exponential backoff (`base_backoff * 2^attempt`) for 429 and 5xx responses
- **Stale Docker images** — source fixes had no effect on running containers
  until images were explicitly rebuilt; a systematic rebuild discipline was
  adopted
- **Agentic response bugs** — empty `sources` and wrong `chunks_used` fixed
  by parsing `ToolMessage` objects directly from graph state via
  `extract_sources_from_tool_messages()` and `count_retrieved_documents_from_tool_messages()`
- **Langfuse trace_id returning null** — fixed by aligning env variable naming
  and adding `trace_id` explicitly to the agentic response schema

All issues, root causes, and resolutions are documented in detail in
`learnings/03_errors_challenges_and_resolutions.ipynb`.

---

## Part 2 — HuggingFace Daily Papers Curator (Extension)

After deploying Athena, I extended the project to a more research-relevant
tool built entirely from scratch.

HF Daily Papers is curated by AK and the broader research community — it
surfaces roughly 2–3% of all arXiv submissions daily, filtered by community
upvotes, with each listing including abstracts, author affiliations, GitHub
links, upvote counts, and community comments. Papers appear the same week they
are produced, often months before a camera-ready conference version exists.

Browsing the page daily is still a manual, unstructured process. There is no
way to ask "what has been happening in reasoning models over the past two
months?" or "which institutions are publishing the most on multimodal
retrieval?" without reading dozens of papers yourself. As a researcher at
Fujitsu, literature review is a recurring cost — before starting a new project,
writing a related work section, or scoping a PoC, I need a structured picture
of what the community considers high-signal recently. I built this curator to
turn that daily feed into a queryable research intelligence layer.

### Exploration Pipeline (`hf_paper_curator/exploration/`)

A fully working script-based system validated end-to-end across three real
runs (2025-12-28, 2025-12-29, 2026-01-08):

**Scraping** — extracts structured paper data via JSON extraction from the
page's embedded `DailyPapers` component props — more reliable than DOM parsing
since the data is already structured. Two modes: fast (single listing-page
request, ~2s) and detailed (individual paper pages for comments, ~40–60s).
Extracts upvotes, daily rank, authors, institutions, GitHub links, abstracts,
badges, and comment counts.

**Hybrid LLM analysis** — `smart` mode: papers with ≥20 upvotes get full PDF
analysis (up to 10 pages, stopping before references); lower-upvote papers get
abstract-only analysis. LLM analysis via Azure OpenAI GPT-4o produces
structured output covering methods, datasets, metrics, ablations, and key
findings. LLM responses are cached as `.pkl` files — re-runs skip
already-analyzed papers.

**Clustering** — LLM-based thematic clustering into 5 clusters per daily
batch, producing `clustered_papers_{date}.json` and `insights_{date}.json`
with aggregate stats.

**Report generation** — 7 report types as markdown: executive summary, top
papers by upvotes, thematic clusters, GitHub activity, institution spotlight,
detailed analysis, full analysis. Reports for all three real runs are in
`data/reports/`.

**Semantic search** — month-by-month corpus scraping, LLM relevance filtering
across the accumulated corpus, query-specific report generation. Example:
"Verifiable Agentic Systems" search results are in `data/search_results/`.

### Production Service (`hf_paper_curator/production/`)

A FastAPI backend that reimplements the pipeline as a proper service —
production-grade scraper with rate limiting and retry logic, PostgreSQL storage
via SQLAlchemy, OpenSearch vector index (1024-dim), abstract model provider
interface swappable between Ollama and Azure OpenAI via config. Ingestion and
indexing pipelines are implemented; retrieval and query endpoints are next.

See [`hf_paper_curator/`](./hf_paper_curator/) for full details.

---

## Repository Structure

~~~
production-agentic-rag-paper-curator/
├── src/                  # Core RAG application (FastAPI, routers, services)
├── hf_paper_curator/     # HF Daily Papers curator
│   ├── exploration/      # Script-based pipeline — scraping, analysis, search
│   └── production/       # FastAPI service — ingestion and indexing
├── learnings/            # Four notebooks documenting the full journey
├── notebooks/            # Course foundation notebooks (week1–week7)
├── airflow/              # Ingestion DAG and Dockerfile
├── static/               # Architecture diagrams
├── tests/                # API, integration, and unit tests
└── compose.yml           # 14-service Docker stack
~~~

## Learnings

The `learnings/` folder documents the full replication and deployment journey:

- `01_tools_and_terminology.ipynb` — every component explained in the context
  of this system: why it was chosen, what tradeoffs it involved, how it fits
  the stack
- `02_project_workflow_end_to_end.ipynb` — full pipeline walkthrough from
  Airflow DAG trigger through to Telegram bot reply, with exact class and
  method references
- `03_errors_challenges_and_resolutions.ipynb` — every failure encountered,
  its root cause, and how it was fixed
- `04_runbook_and_operational_commands.ipynb` — every command actually run
  during the project, annotated with what each was useful for

## Running

```bash
cp .env.example .env
# Add JINA_API_KEY and TELEGRAM_BOT_TOKEN to .env
docker compose up -d postgres redis opensearch ollama api airflow \
  telegram-bot langfuse-web langfuse-worker
```

## Acknowledgement

The arXiv RAG system is built on the jamwithai production RAG course codebase,
used as a learning and replication foundation. The HuggingFace Paper Curator
is original work built from scratch.
