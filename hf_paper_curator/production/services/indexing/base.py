from abc import ABC, abstractmethod
from typing import Iterable, Mapping


class BaseIndexingService(ABC):
    """Interface for HF indexing implementations."""

    @abstractmethod
    def ensure_indices(self) -> None:
        """Create or validate required indices."""

    @abstractmethod
    def index_papers(self, papers: Iterable[Mapping[str, object]]) -> int:
        """Index normalized paper records and return indexed count."""

    @abstractmethod
    def index_chunks(self, chunks: Iterable[Mapping[str, object]]) -> int:
        """Index paper chunks and return indexed count."""
