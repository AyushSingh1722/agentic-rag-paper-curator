from abc import ABC, abstractmethod
from typing import Iterable, Mapping, Sequence


class BaseStorageRepository(ABC):
    """Interface for HF metadata persistence implementations."""

    @abstractmethod
    def save_papers(self, papers: Iterable[Mapping[str, object]]) -> int:
        """Persist canonical paper records and return saved count."""

    @abstractmethod
    def save_daily_snapshots(self, snapshots: Iterable[Mapping[str, object]]) -> int:
        """Persist daily HF paper observations and return saved count."""

    @abstractmethod
    def list_papers_for_date(self, date_str: str) -> Sequence[Mapping[str, object]]:
        """Return papers observed for a given date."""

    @abstractmethod
    def save_daily_papers(self, papers: Iterable[Mapping[str, object]]) -> Mapping[str, int]:
        """Persist canonical HF papers plus their daily snapshots."""
