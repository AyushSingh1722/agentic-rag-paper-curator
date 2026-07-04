from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class HFComment(BaseModel):
    id: str = ""
    author: str = ""
    author_username: str = ""
    created_at: str = ""
    text: str = ""
    edited: bool = False


class HFPaperRecord(BaseModel):
    source: str = Field(default="huggingface_daily_papers")
    paper_id: str
    arxiv_id: str = ""
    title: str
    abstract: str = ""
    summary: str = ""
    authors: list[str] = Field(default_factory=list)
    institutions: list[str] = Field(default_factory=list)
    primary_institution: str = ""
    organization_short: str = ""
    published_at: str = ""
    submitted_at: str = ""
    arxiv_url: str = ""
    pdf_url: str = ""
    hf_url: str = ""
    github_url: str = ""
    project_url: str = ""
    thumbnail_url: str = ""
    media_urls: list[str] = Field(default_factory=list)
    raw_metadata: dict[str, Any] = Field(default_factory=dict)


class HFPaperSnapshot(BaseModel):
    paper_id: str
    snapshot_date: str
    scraped_at: datetime
    daily_rank: int = 0
    upvotes: int = 0
    github_stars: int = 0
    num_comments: int = 0
    is_author_participating: bool = False
    submitted_by: str = ""
    badges: list[str] = Field(default_factory=list)
    ai_summary: str = ""
    ai_keywords: list[str] = Field(default_factory=list)
    models_citing: int = 0
    datasets_citing: int = 0
    spaces_citing: int = 0
    collections: list[str] = Field(default_factory=list)


class HFDailyPaper(BaseModel):
    paper: HFPaperRecord
    snapshot: HFPaperSnapshot
    comments: list[HFComment] = Field(default_factory=list)

    @property
    def paper_id(self) -> str:
        return self.paper.paper_id
