from datetime import datetime, timezone
from typing import Optional

from ...config import Settings
from ...db.sqlalchemy import SQLAlchemyDatabase
from ...schemas.indexing import HFIndexingResult
from ..storage.sqlalchemy import SQLAlchemyHFStorageRepository
from .base import BaseIndexingService
from .chunker import HFPaperChunker


class HFDailyIndexingService:
    """Load persisted HF papers for a date and index paper + chunk docs."""

    def __init__(
        self,
        settings: Settings,
        index_backend: BaseIndexingService,
        database: Optional[SQLAlchemyDatabase] = None,
        chunker: Optional[HFPaperChunker] = None,
        repository_factory: Optional[type[SQLAlchemyHFStorageRepository]] = None,
    ):
        self.settings = settings
        self.index_backend = index_backend
        self.database = database or SQLAlchemyDatabase(settings=settings)
        self.chunker = chunker or HFPaperChunker(settings=settings)
        self.repository_factory = repository_factory or SQLAlchemyHFStorageRepository
        self._owns_database = database is None
        self._started = False

    def startup(self) -> None:
        if not self._started:
            self.database.startup()
            self._started = True

    def shutdown(self) -> None:
        if self._owns_database and self._started:
            self.database.teardown()
            self._started = False

    def index_date(self, date_str: str) -> HFIndexingResult:
        started_at = datetime.now(timezone.utc)
        self.startup()
        try:
            with self.database.get_session() as session:
                repository = self.repository_factory(session=session)
                paper_rows = list(repository.list_papers_for_date(date_str))

            chunk_models = []
            for row in paper_rows:
                chunk_models.extend(self.chunker.chunk_paper_record(row))

            paper_documents = [self._paper_index_document(row) for row in paper_rows]
            chunk_documents = [self._chunk_index_document(chunk) for chunk in chunk_models]

            self.index_backend.ensure_indices()
            paper_count = self.index_backend.index_papers(paper_documents)
            chunk_count = self.index_backend.index_chunks(chunk_documents)

            return HFIndexingResult(
                snapshot_date=date_str,
                paper_documents_indexed=paper_count,
                chunk_documents_indexed=chunk_count,
                papers_loaded=len(paper_rows),
                chunks_created=len(chunk_documents),
                started_at=started_at,
                completed_at=datetime.now(timezone.utc),
            )
        finally:
            self.shutdown()

    def _paper_index_document(self, row: dict[str, object]) -> dict[str, object]:
        return {
            "source": row.get("source", "huggingface_daily_papers"),
            "paper_id": row.get("paper_id", ""),
            "snapshot_date": row.get("snapshot_date", ""),
            "title": row.get("title", ""),
            "abstract": row.get("abstract", ""),
            "summary": row.get("summary", row.get("abstract", "")),
            "authors": row.get("authors", []),
            "institutions": row.get("institutions", []),
            "hf_url": row.get("hf_url", ""),
            "github_url": row.get("github_url", ""),
            "upvotes": row.get("upvotes", 0),
            "github_stars": row.get("github_stars", 0),
        }

    def _chunk_index_document(self, chunk) -> dict[str, object]:
        data = chunk.model_dump()
        metadata = data.pop("metadata")
        data.update(metadata)
        return data
