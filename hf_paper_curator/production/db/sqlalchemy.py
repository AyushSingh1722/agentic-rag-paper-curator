import logging
from contextlib import contextmanager
from typing import Generator, Optional

from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker

from ..config import Settings
from .base import Base, BaseDatabase

logger = logging.getLogger(__name__)


class SQLAlchemyDatabase(BaseDatabase):
    """HF SQLAlchemy database wrapper.

    Defaults to PostgreSQL settings in deployment, but can also run against
    SQLite for tests and local smoke validation.
    """

    def __init__(self, settings: Settings, database_url: Optional[str] = None):
        self.settings = settings
        self.database_url = database_url or settings.postgres.database_url
        self.engine: Optional[Engine] = None
        self.session_factory: Optional[sessionmaker[Session]] = None

    def startup(self) -> None:
        if self.engine is not None and self.session_factory is not None:
            return

        from . import models  # noqa: F401

        engine_kwargs = {
            "echo": self.settings.postgres.echo_sql,
            "pool_pre_ping": True,
        }
        if not self.database_url.startswith("sqlite"):
            engine_kwargs["pool_size"] = self.settings.postgres.pool_size
            engine_kwargs["max_overflow"] = self.settings.postgres.max_overflow

        self.engine = create_engine(self.database_url, **engine_kwargs)
        self.session_factory = sessionmaker(bind=self.engine, expire_on_commit=False)

        with self.engine.connect() as conn:
            conn.execute(text("SELECT 1"))

        Base.metadata.create_all(bind=self.engine)
        logger.info("HF database initialized at %s", self.database_url)

    def teardown(self) -> None:
        if self.engine is not None:
            self.engine.dispose()
            logger.info("HF database connections closed")

    @contextmanager
    def get_session(self) -> Generator[Session, None, None]:
        if self.session_factory is None:
            raise RuntimeError("Database not initialized. Call startup() first.")

        session = self.session_factory()
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()
