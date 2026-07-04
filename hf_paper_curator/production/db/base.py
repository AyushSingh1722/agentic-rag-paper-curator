from abc import ABC, abstractmethod
from contextlib import AbstractContextManager
from typing import Any, Iterable, Mapping, Sequence

from sqlalchemy.orm import DeclarativeBase, Session


class Base(DeclarativeBase):
    """Declarative base for HF persistence models."""


class BaseDatabase(ABC):
    """Base class for HF database lifecycle management."""

    @abstractmethod
    def startup(self) -> None:
        """Initialize the database connection."""

    @abstractmethod
    def teardown(self) -> None:
        """Close the database connection."""

    @abstractmethod
    def get_session(self) -> AbstractContextManager[Session]:
        """Provide a managed session context."""


class BaseRepository(ABC):
    """Base repository pattern for HF data access."""

    def __init__(self, session: Session):
        self.session = session

    @abstractmethod
    def create(self, data: Mapping[str, Any]) -> Any:
        """Create a new record."""

    @abstractmethod
    def get_by_id(self, record_id: Any) -> Any | None:
        """Get a record by ID."""

    @abstractmethod
    def update(self, record_id: Any, data: Mapping[str, Any]) -> Any | None:
        """Update a record by ID."""

    @abstractmethod
    def delete(self, record_id: Any) -> bool:
        """Delete a record by ID."""

    @abstractmethod
    def list(self, limit: int = 100, offset: int = 0) -> Sequence[Any]:
        """List records with pagination."""

    @abstractmethod
    def save_daily_papers(self, papers: Iterable[Mapping[str, object]]) -> Mapping[str, int]:
        """Persist normalized HF daily papers."""
