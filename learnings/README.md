# Learnings

This folder documents the full journey of replicating, debugging, and deploying
the arXiv Paper Curator — from first infrastructure setup through to a working
Telegram bot. It is written after the system was built and operational, not as
a tutorial, but as an honest record of what was built, what broke, and what
each fix taught me.

## What's Here

### `01_tools_and_terminology.ipynb`
Every component in the stack explained in the context of this system — not
generic definitions, but why each tool was chosen, what tradeoff it involved,
and how it connects to everything else. Covers the two-layer Docker networking
model, environment variable configuration boundary, health-check-based
dependency ordering, FastAPI's async model and dependency injection, RRF fusion
vs weighted hybrid search, Docling's structured PDF parsing, Ollama's local
inference model, Redis exact-match caching strategy, LangGraph's typed state
graph, and Langfuse's self-hosted observability stack.

### `02_project_workflow_end_to_end.ipynb`
A complete walkthrough of the system as it runs — from Airflow DAG trigger
through to Telegram bot reply. Each stage references the exact class and method
responsible: `MetadataFetcher.fetch_and_process_papers()`, `TextChunker.chunk_paper()`,
`JinaEmbeddingsClient.embed_passages()`, `OpenSearchClient.bulk_index_chunks()`,
`AgenticRAGService._build_graph()`, `RAGTracer`, and so on. The goal is a
document precise enough to reconstruct what the system does without reading
source code.

### `03_errors_challenges_and_resolutions.ipynb`
Every failure encountered during replication, its root cause, and how it was
resolved. Covers async/sync mismatches, missing system libraries in Docker
images, Jina rate limit handling, OpenSearch disk watermark read-only blocks,
stale container images after source changes, agentic response bugs (empty
sources, wrong chunk counts), Telegram multi-worker polling conflicts, and
Langfuse trace ID propagation. This notebook is the most useful one for
understanding what production RAG systems actually break on.

### `04_runbook_and_operational_commands.ipynb`
Every command actually run during the project, annotated with what each was
used for. Covers stack startup, health checks, manual ingestion and indexing
via `docker exec` (bypassing the Airflow scheduler due to LocalExecutor fork
behavior in multithreaded contexts), corpus building across multiple dates,
API querying across all four endpoints, Langfuse trace inspection, and the
Athena Telegram bot operational sequence.

## Suggested Reading Order

1. `01_tools_and_terminology.ipynb` — understand the stack and why it is built
   this way
2. `02_project_workflow_end_to_end.ipynb` — understand how it runs end to end
3. `03_errors_challenges_and_resolutions.ipynb` — understand what broke and why
4. `04_runbook_and_operational_commands.ipynb` — understand how to operate it

## What These Notebooks Represent

I did not just run a tutorial. I replicated a 14-service production stack on a
shared GPU server, debugged infrastructure failures, async contract mismatches,
parser fragility, search index corruption, and agentic response bugs — and then
extended the system to a HuggingFace Daily Papers curator built from scratch.
These notebooks are the record of that work.
