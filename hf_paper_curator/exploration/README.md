# HF Paper Curator — Exploration Pipeline

A script-based pipeline for scraping, analyzing, clustering, and searching
HuggingFace Daily Papers. This is the first working version — built to
validate the full workflow end to end before moving toward a productionized
service.

## What This Does

**Scraping**
- Scrapes HF Daily Papers listing page via JSON extraction from embedded HTML —
  more reliable than DOM parsing since the structured data is already present
  in the page's `DailyPapers` component props
- Two modes: fast (single listing-page request, ~2s) and detailed (individual
  paper pages for comments, ~40–60s)
- Extracts upvotes, daily rank, authors, institutions, GitHub links, abstracts,
  badges, and comment counts per paper

**Analysis**
- Hybrid analysis mode (`smart`): papers with ≥20 upvotes get full PDF
  analysis (up to 10 pages, stopping before references); lower-upvote papers
  get abstract-only analysis
- LLM analysis via Azure OpenAI GPT-4o — structured output covering methods,
  datasets, metrics, ablations, and key findings
- `.pkl`-based cache for LLM responses — re-runs skip already-analyzed papers

**Clustering**
- LLM-based thematic clustering into 5 clusters per daily batch
- Produces `clustered_papers_{date}.json` and `insights_{date}.json` with
  aggregate stats

**Report Generation**
- 7 report types generated as markdown: executive summary, top papers by
  upvotes, thematic clusters, GitHub activity, institution spotlight,
  detailed analysis, and full analysis
- Reports for 3 real runs are in `data/reports/` (2025-12-28, 2025-12-29,
  2026-01-08)

**Semantic Search**
- Month-by-month scraping to build a searchable corpus
- LLM-powered relevance filtering across the corpus
- Query-specific report generation — example: "Verifiable Agentic Systems"
  search results in `data/search_results/`

## Real Runs

Three dates were fully processed through the pipeline:

| Date | Notes |
|------|-------|
| 2025-12-28 | First run — scraper debug run |
| 2025-12-29 | Second run |
| 2026-01-08 | Full run, 114 upvotes total, proper author/institution extraction |

Raw inputs in `data/input/`, analysis outputs in `data/analyzed/`, reports in
`data/reports/`, search results in `data/search_results/`.

## Structure

~~~
exploration/
├── scraper.py            # HF Daily Papers scraper (fast + detailed modes)
├── analyzer.py           # PDF download, LLM analysis, caching
├── report_generator.py   # 7 report types → markdown output
├── search_agent.py       # Month-by-month corpus builder + semantic search
├── main.py               # CLI orchestrator (daily/weekly/monthly)
├── database.py           # SQLite interface
├── config.py             # All settings (scraping, analysis, paths, LLM)
├── utils.py              # Shared utilities
├── example_search.py     # Example search query runner
├── run_search.py         # Search CLI
└── data/
    ├── input/            # Raw scraped JSON per date
    ├── analyzed/         # Clustered papers + insights JSON
    ├── reports/          # Generated markdown reports
    ├── search_results/   # Semantic search outputs
    └── cache/            # LLM response cache + PDFs (gitignored)
~~~

## Config

Key settings in `config.py`:

- `ANALYSIS_MODE = "smart"` — hybrid PDF/abstract strategy
- `FULL_PDF_THRESHOLD = 20` — upvote cutoff for full PDF analysis
- `NUM_CLUSTERS = 5`, `CLUSTERING_METHOD = "llm"`
- `SCRAPE_COMMENTS = False` — fast mode by default
