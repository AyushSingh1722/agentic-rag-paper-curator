# HF Paper Curator

## What is HuggingFace Daily Papers?

HuggingFace Daily Papers is a community-curated platform that highlights
trending AI research, updated daily and curated by AK and the broader research
community. Each entry is an arXiv preprint — not a conference-published paper
— which means the research is available the same week it is produced, often
months before a camera-ready version appears at NeurIPS, ICML, or ICLR.
The platform has grown to over 12,000 subscribers and has featured more than
3,700 papers since launch.

With upvote counts serving as a lightweight proxy for community attention, HF
Daily Papers surfaces roughly 2–3% of all arXiv submissions — a focused,
high-signal stream from the roughly 30,000 papers arXiv receives every month.
Each paper listing includes the abstract, author affiliations, GitHub
repository links where available, upvote counts, and community comments.

## Why This Project

Staying current with AI research is a daily tax for anyone working in the
field. The problem is not access — arXiv is open — it is volume and signal.
Reading everything is impossible; knowing what to read requires knowing what
matters, which requires reading.

HF Daily Papers solves the discovery problem: the community does the initial
filtering through upvotes. But browsing the page daily is still a manual,
unstructured process. There is no way to ask "what has been happening in
reasoning models over the past two months?" or "which institutions are leading
on multimodal retrieval?" without reading dozens of papers yourself.

As a researcher at Fujitsu, literature review is a recurring cost — before
starting a new project, writing a related work section, or scoping a PoC, I
need a structured picture of what has been published recently and what the
community considers high-signal. I built this curator to turn the HF Daily
Papers feed into a structured, queryable research intelligence layer — one
that generates thematic reports across time horizons and supports semantic
search over an accumulated corpus, cutting the time spent on literature review
significantly.

## What I Built

The project runs in two phases:

**Exploration pipeline** (`exploration/`) — a fully working script-based
system that scrapes HF Daily Papers by date, runs hybrid LLM analysis (full
PDF for high-upvote papers, abstract-only for the rest), clusters papers into
thematic groups, generates 7 report types as markdown, and supports semantic
search over a month-scale corpus. Three dates were fully processed end-to-end:
2025-12-28, 2025-12-29, and 2026-01-08.

**Production service** (`production/`) — a FastAPI backend that reimplements
the ingestion and indexing pipeline as a proper service with PostgreSQL
storage, OpenSearch vector index, and a production-grade scraper with retry
logic and rate limiting. Ingestion and indexing are implemented; retrieval
and query endpoints are next.

## Structure

~~~
hf_paper_curator/
├── exploration/    # Script-based pipeline — scraping, analysis, reports, search
└── production/     # FastAPI service — ingestion and indexing pipelines
~~~

See each folder's README for full details.
