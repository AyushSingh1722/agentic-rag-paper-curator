from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class HFChunkMetadata(BaseModel):
    chunk_index: int
    start_word: int
    end_word: int
    word_count: int
    overlap_with_previous: int
    overlap_with_next: int
    section_title: Optional[str] = None


class HFPaperChunk(BaseModel):
    source: str = "huggingface_daily_papers"
    paper_id: str
    snapshot_date: str
    title: str
    text: str
    abstract: str = ""
    authors: list[str] = Field(default_factory=list)
    institutions: list[str] = Field(default_factory=list)
    hf_url: str = ""
    github_url: str = ""
    upvotes: int = 0
    github_stars: int = 0
    metadata: HFChunkMetadata


class HFIndexingResult(BaseModel):
    snapshot_date: str
    paper_documents_indexed: int
    chunk_documents_indexed: int
    papers_loaded: int
    chunks_created: int
    started_at: datetime
    completed_at: datetime
