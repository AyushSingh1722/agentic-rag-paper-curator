from datetime import datetime, timezone
from typing import Callable, Optional

from ...config import Settings
from ...db.sqlalchemy import SQLAlchemyDatabase
from ...schemas.ingestion import HFDailyIngestionResult
from ..storage.sqlalchemy import SQLAlchemyHFStorageRepository
from .scraper import HuggingFaceDailyScraper


class HFDailyIngestionService:
    """Production-shaped HF daily ingestion service."""

    def __init__(
        self,
        settings: Settings,
        scraper: Optional[HuggingFaceDailyScraper] = None,
        database: Optional[SQLAlchemyDatabase] = None,
        repository_factory: Optional[Callable] = None,
    ):
        self.settings = settings
        self.scraper = scraper or HuggingFaceDailyScraper(settings=settings)
        self.database = database or SQLAlchemyDatabase(settings=settings)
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

    def ingest_date(self, date_str: str, max_papers: Optional[int] = None) -> HFDailyIngestionResult:
        started_at = datetime.now(timezone.utc)
        self.startup()

        try:
            papers = self.scraper.scrape_daily_papers(date_str=date_str, max_papers=max_papers)
            with self.database.get_session() as session:
                repository = self.repository_factory(session=session)
                save_result = repository.save_daily_papers(papers)

            return HFDailyIngestionResult(
                ingestion_date=date_str,
                source_url=self.scraper._build_daily_url(date_str),
                scraped_count=len(papers),
                papers_saved=save_result["papers_saved"],
                snapshots_saved=save_result["snapshots_saved"],
                comments_saved=save_result["comments_saved"],
                started_at=started_at,
                completed_at=datetime.now(timezone.utc),
            )
        finally:
            self.shutdown()
