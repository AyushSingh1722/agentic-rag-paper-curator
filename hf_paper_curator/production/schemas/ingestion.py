from datetime import datetime

from pydantic import BaseModel, Field


class HFDailyIngestionResult(BaseModel):
    ingestion_date: str = Field(..., description="Target HF daily papers date")
    source_url: str = Field(..., description="HF daily papers URL used for ingestion")
    scraped_count: int = Field(..., description="Number of papers scraped from source")
    papers_saved: int = Field(..., description="Number of canonical papers upserted")
    snapshots_saved: int = Field(..., description="Number of daily snapshots upserted")
    comments_saved: int = Field(..., description="Number of comments upserted")
    started_at: datetime = Field(..., description="Ingestion start timestamp")
    completed_at: datetime = Field(..., description="Ingestion completion timestamp")
