import logging
import re

from ...config import Settings
from ...schemas.indexing import HFChunkMetadata, HFPaperChunk

logger = logging.getLogger(__name__)


class HFPaperChunker:
    """HF text chunker adapted for persisted daily paper records."""

    def __init__(self, settings: Settings):
        self.chunk_size = settings.chunking.chunk_size
        self.overlap_size = settings.chunking.overlap_size
        self.min_chunk_size = settings.chunking.min_chunk_size

        if self.overlap_size >= self.chunk_size:
            raise ValueError("Overlap size must be less than chunk size")

    def chunk_paper_record(self, paper_record: dict[str, object]) -> list[HFPaperChunk]:
        title = str(paper_record.get("title", ""))
        abstract = str(paper_record.get("abstract", ""))
        summary = str(paper_record.get("summary", "")) or abstract
        comments = paper_record.get("comments", [])

        full_text = self._build_source_text(title=title, abstract=abstract, summary=summary, comments=comments)
        words = self._split_into_words(full_text)
        if not words:
            return []

        if len(words) < self.min_chunk_size:
            return [
                HFPaperChunk(
                    paper_id=str(paper_record.get("paper_id", "")),
                    snapshot_date=str(paper_record.get("snapshot_date", "")),
                    title=title,
                    text=full_text,
                    abstract=abstract,
                    authors=list(paper_record.get("authors", [])),
                    institutions=list(paper_record.get("institutions", [])),
                    hf_url=str(paper_record.get("hf_url", "")),
                    github_url=str(paper_record.get("github_url", "")),
                    upvotes=int(paper_record.get("upvotes", 0)),
                    github_stars=int(paper_record.get("github_stars", 0)),
                    metadata=HFChunkMetadata(
                        chunk_index=0,
                        start_word=0,
                        end_word=len(words),
                        word_count=len(words),
                        overlap_with_previous=0,
                        overlap_with_next=0,
                    ),
                )
            ]

        chunks: list[HFPaperChunk] = []
        current_position = 0
        chunk_index = 0
        while current_position < len(words):
            chunk_start = current_position
            chunk_end = min(current_position + self.chunk_size, len(words))
            chunk_words = words[chunk_start:chunk_end]
            chunk_text = " ".join(chunk_words)

            chunks.append(
                HFPaperChunk(
                    paper_id=str(paper_record.get("paper_id", "")),
                    snapshot_date=str(paper_record.get("snapshot_date", "")),
                    title=title,
                    text=chunk_text,
                    abstract=abstract,
                    authors=list(paper_record.get("authors", [])),
                    institutions=list(paper_record.get("institutions", [])),
                    hf_url=str(paper_record.get("hf_url", "")),
                    github_url=str(paper_record.get("github_url", "")),
                    upvotes=int(paper_record.get("upvotes", 0)),
                    github_stars=int(paper_record.get("github_stars", 0)),
                    metadata=HFChunkMetadata(
                        chunk_index=chunk_index,
                        start_word=chunk_start,
                        end_word=chunk_end,
                        word_count=len(chunk_words),
                        overlap_with_previous=min(self.overlap_size, chunk_start) if chunk_start > 0 else 0,
                        overlap_with_next=self.overlap_size if chunk_end < len(words) else 0,
                    ),
                )
            )

            if chunk_end >= len(words):
                break

            current_position += self.chunk_size - self.overlap_size
            chunk_index += 1

        logger.info("Chunked HF paper %s into %s chunks", paper_record.get("paper_id", ""), len(chunks))
        return chunks

    def _build_source_text(self, title: str, abstract: str, summary: str, comments: object) -> str:
        sections = [f"Title: {title}"]
        if abstract:
            sections.append(f"Abstract: {abstract}")
        if summary and summary != abstract:
            sections.append(f"Summary: {summary}")

        if isinstance(comments, list) and comments:
            comment_texts = []
            for comment in comments[:5]:
                if isinstance(comment, dict):
                    text = str(comment.get("text", "")).strip()
                    if text:
                        comment_texts.append(text)
            if comment_texts:
                sections.append("Comments: " + " ".join(comment_texts))

        return "\n\n".join(section for section in sections if section.strip())

    def _split_into_words(self, text: str) -> list[str]:
        return re.findall(r"\S+", text)
