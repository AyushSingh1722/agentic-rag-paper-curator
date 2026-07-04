from datetime import date
from typing import Iterable, Mapping, Sequence

from sqlalchemy import delete, select
from sqlalchemy.orm import Session, selectinload

from ...db.base import BaseRepository
from ...db.models import HFPaperCommentModel, HFPaperModel, HFPaperSnapshotModel
from ...schemas.papers import HFComment, HFDailyPaper, HFPaperRecord, HFPaperSnapshot
from .base import BaseStorageRepository


class SQLAlchemyHFStorageRepository(BaseRepository, BaseStorageRepository):
    """SQLAlchemy-backed HF storage repository."""

    def create(self, data: Mapping[str, object]) -> HFPaperModel:
        paper = HFPaperModel(**data)
        self.session.add(paper)
        self.session.flush()
        return paper

    def get_by_id(self, record_id: int) -> HFPaperModel | None:
        stmt = select(HFPaperModel).where(HFPaperModel.id == record_id)
        return self.session.scalar(stmt)

    def update(self, record_id: int, data: Mapping[str, object]) -> HFPaperModel | None:
        paper = self.get_by_id(record_id)
        if paper is None:
            return None
        for key, value in data.items():
            setattr(paper, key, value)
        self.session.flush()
        return paper

    def delete(self, record_id: int) -> bool:
        paper = self.get_by_id(record_id)
        if paper is None:
            return False
        self.session.delete(paper)
        self.session.flush()
        return True

    def list(self, limit: int = 100, offset: int = 0) -> Sequence[HFPaperModel]:
        stmt = select(HFPaperModel).order_by(HFPaperModel.updated_at.desc()).limit(limit).offset(offset)
        return list(self.session.scalars(stmt))

    def save_papers(self, papers: Iterable[Mapping[str, object]]) -> int:
        saved = 0
        for paper in papers:
            normalized = paper if isinstance(paper, HFPaperRecord) else HFPaperRecord.model_validate(paper)
            self._upsert_paper(normalized)
            saved += 1
        self.session.flush()
        return saved

    def save_daily_snapshots(self, snapshots: Iterable[Mapping[str, object]]) -> int:
        saved = 0
        for snapshot in snapshots:
            normalized = snapshot if isinstance(snapshot, HFPaperSnapshot) else HFPaperSnapshot.model_validate(snapshot)
            paper = self._paper_by_source_and_id(source="huggingface_daily_papers", paper_id=normalized.paper_id)
            if paper is None:
                raise ValueError(f"Cannot save snapshot for unknown paper_id={normalized.paper_id}")
            self._upsert_snapshot(paper, normalized)
            saved += 1
        self.session.flush()
        return saved

    def save_daily_papers(self, papers: Iterable[Mapping[str, object]]) -> Mapping[str, int]:
        paper_count = 0
        snapshot_count = 0
        comment_count = 0

        for entry in papers:
            normalized = entry if isinstance(entry, HFDailyPaper) else HFDailyPaper.model_validate(entry)
            paper_row = self._upsert_paper(normalized.paper)
            snapshot_row = self._upsert_snapshot(paper_row, normalized.snapshot)
            comment_count += self._replace_comments(snapshot_row, normalized.comments)
            paper_count += 1
            snapshot_count += 1

        self.session.flush()
        return {
            "papers_saved": paper_count,
            "snapshots_saved": snapshot_count,
            "comments_saved": comment_count,
        }

    def list_papers_for_date(self, date_str: str) -> Sequence[Mapping[str, object]]:
        snapshot_date = date.fromisoformat(date_str)
        stmt = (
            select(HFPaperSnapshotModel)
            .options(selectinload(HFPaperSnapshotModel.paper), selectinload(HFPaperSnapshotModel.comments))
            .where(HFPaperSnapshotModel.snapshot_date == snapshot_date)
            .order_by(HFPaperSnapshotModel.daily_rank.asc())
        )
        snapshots = list(self.session.scalars(stmt))
        return [self._serialize_snapshot(snapshot) for snapshot in snapshots]

    def _upsert_paper(self, paper: HFPaperRecord) -> HFPaperModel:
        existing = self._paper_by_source_and_id(source=paper.source, paper_id=paper.paper_id)
        data = paper.model_dump()
        if existing is None:
            created = HFPaperModel(**data)
            self.session.add(created)
            self.session.flush()
            return created

        for key, value in data.items():
            setattr(existing, key, value)
        self.session.flush()
        return existing

    def _upsert_snapshot(self, paper_row: HFPaperModel, snapshot: HFPaperSnapshot) -> HFPaperSnapshotModel:
        snapshot_date = date.fromisoformat(snapshot.snapshot_date)
        stmt = select(HFPaperSnapshotModel).where(
            HFPaperSnapshotModel.paper_fk == paper_row.id,
            HFPaperSnapshotModel.snapshot_date == snapshot_date,
        )
        existing = self.session.scalar(stmt)
        data = snapshot.model_dump(exclude={"paper_id", "snapshot_date"})
        data["snapshot_date"] = snapshot_date

        if existing is None:
            created = HFPaperSnapshotModel(paper_fk=paper_row.id, **data)
            self.session.add(created)
            self.session.flush()
            return created

        for key, value in data.items():
            setattr(existing, key, value)
        self.session.flush()
        return existing

    def _replace_comments(self, snapshot_row: HFPaperSnapshotModel, comments: Sequence[HFComment]) -> int:
        self.session.execute(delete(HFPaperCommentModel).where(HFPaperCommentModel.snapshot_fk == snapshot_row.id))
        for comment in comments:
            normalized = comment if isinstance(comment, HFComment) else HFComment.model_validate(comment)
            self.session.add(
                HFPaperCommentModel(
                    snapshot_fk=snapshot_row.id,
                    comment_id=normalized.id,
                    author=normalized.author,
                    author_username=normalized.author_username,
                    created_at=normalized.created_at,
                    text=normalized.text,
                    edited=normalized.edited,
                )
            )
        self.session.flush()
        return len(comments)

    def _paper_by_source_and_id(self, source: str, paper_id: str) -> HFPaperModel | None:
        stmt = select(HFPaperModel).where(HFPaperModel.source == source, HFPaperModel.paper_id == paper_id)
        return self.session.scalar(stmt)

    def _serialize_snapshot(self, snapshot: HFPaperSnapshotModel) -> Mapping[str, object]:
        return {
            "source": snapshot.paper.source,
            "paper_id": snapshot.paper.paper_id,
            "title": snapshot.paper.title,
            "abstract": snapshot.paper.abstract,
            "authors": snapshot.paper.authors,
            "institutions": snapshot.paper.institutions,
            "hf_url": snapshot.paper.hf_url,
            "github_url": snapshot.paper.github_url,
            "snapshot_date": snapshot.snapshot_date.isoformat(),
            "daily_rank": snapshot.daily_rank,
            "upvotes": snapshot.upvotes,
            "github_stars": snapshot.github_stars,
            "num_comments": snapshot.num_comments,
            "comments": [
                {
                    "comment_id": comment.comment_id,
                    "author": comment.author,
                    "author_username": comment.author_username,
                    "created_at": comment.created_at,
                    "text": comment.text,
                    "edited": comment.edited,
                }
                for comment in snapshot.comments
            ],
        }
