from datetime import date, datetime, timezone

from sqlalchemy import JSON, Boolean, Date, DateTime, ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


class HFPaperModel(Base):
    __tablename__ = "hf_papers"
    __table_args__ = (UniqueConstraint("source", "paper_id", name="uq_hf_papers_source_paper_id"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    source: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    paper_id: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    arxiv_id: Mapped[str] = mapped_column(String(100), nullable=False, default="")
    title: Mapped[str] = mapped_column(String(1000), nullable=False)
    abstract: Mapped[str] = mapped_column(Text, nullable=False, default="")
    summary: Mapped[str] = mapped_column(Text, nullable=False, default="")
    authors: Mapped[list[str]] = mapped_column(JSON, nullable=False, default=list)
    institutions: Mapped[list[str]] = mapped_column(JSON, nullable=False, default=list)
    primary_institution: Mapped[str] = mapped_column(String(500), nullable=False, default="")
    organization_short: Mapped[str] = mapped_column(String(255), nullable=False, default="")
    published_at: Mapped[str] = mapped_column(String(100), nullable=False, default="")
    submitted_at: Mapped[str] = mapped_column(String(100), nullable=False, default="")
    arxiv_url: Mapped[str] = mapped_column(String(1000), nullable=False, default="")
    pdf_url: Mapped[str] = mapped_column(String(1000), nullable=False, default="")
    hf_url: Mapped[str] = mapped_column(String(1000), nullable=False, default="")
    github_url: Mapped[str] = mapped_column(String(1000), nullable=False, default="")
    project_url: Mapped[str] = mapped_column(String(1000), nullable=False, default="")
    thumbnail_url: Mapped[str] = mapped_column(String(1000), nullable=False, default="")
    media_urls: Mapped[list[str]] = mapped_column(JSON, nullable=False, default=list)
    raw_metadata: Mapped[dict] = mapped_column(JSON, nullable=False, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    snapshots: Mapped[list["HFPaperSnapshotModel"]] = relationship(
        back_populates="paper",
        cascade="all, delete-orphan",
    )


class HFPaperSnapshotModel(Base):
    __tablename__ = "hf_paper_snapshots"
    __table_args__ = (UniqueConstraint("paper_fk", "snapshot_date", name="uq_hf_paper_snapshot_per_day"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    paper_fk: Mapped[int] = mapped_column(ForeignKey("hf_papers.id", ondelete="CASCADE"), nullable=False, index=True)
    snapshot_date: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    scraped_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    daily_rank: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    upvotes: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    github_stars: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    num_comments: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    is_author_participating: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    submitted_by: Mapped[str] = mapped_column(String(255), nullable=False, default="")
    badges: Mapped[list[str]] = mapped_column(JSON, nullable=False, default=list)
    ai_summary: Mapped[str] = mapped_column(Text, nullable=False, default="")
    ai_keywords: Mapped[list[str]] = mapped_column(JSON, nullable=False, default=list)
    models_citing: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    datasets_citing: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    spaces_citing: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    collections: Mapped[list[str]] = mapped_column(JSON, nullable=False, default=list)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    paper: Mapped[HFPaperModel] = relationship(back_populates="snapshots")
    comments: Mapped[list["HFPaperCommentModel"]] = relationship(
        back_populates="snapshot",
        cascade="all, delete-orphan",
    )


class HFPaperCommentModel(Base):
    __tablename__ = "hf_paper_comments"
    __table_args__ = (UniqueConstraint("snapshot_fk", "comment_id", name="uq_hf_comment_per_snapshot"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    snapshot_fk: Mapped[int] = mapped_column(ForeignKey("hf_paper_snapshots.id", ondelete="CASCADE"), nullable=False, index=True)
    comment_id: Mapped[str] = mapped_column(String(100), nullable=False, default="")
    author: Mapped[str] = mapped_column(String(255), nullable=False, default="")
    author_username: Mapped[str] = mapped_column(String(255), nullable=False, default="")
    created_at: Mapped[str] = mapped_column(String(100), nullable=False, default="")
    text: Mapped[str] = mapped_column(Text, nullable=False, default="")
    edited: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)

    snapshot: Mapped[HFPaperSnapshotModel] = relationship(back_populates="comments")
