import logging
from typing import Iterable, Mapping, Optional

from opensearchpy import OpenSearch

from ...config import Settings
from .base import BaseIndexingService

logger = logging.getLogger(__name__)

HF_PAPER_INDEX_MAPPING = {
    "settings": {"index": {"number_of_shards": 1, "number_of_replicas": 0}},
    "mappings": {
        "properties": {
            "source": {"type": "keyword"},
            "paper_id": {"type": "keyword"},
            "snapshot_date": {"type": "date"},
            "title": {"type": "text"},
            "abstract": {"type": "text"},
            "summary": {"type": "text"},
            "authors": {"type": "keyword"},
            "institutions": {"type": "keyword"},
            "hf_url": {"type": "keyword"},
            "github_url": {"type": "keyword"},
            "upvotes": {"type": "integer"},
            "github_stars": {"type": "integer"},
        }
    },
}

HF_CHUNK_INDEX_MAPPING = {
    "settings": {"index": {"number_of_shards": 1, "number_of_replicas": 0}},
    "mappings": {
        "properties": {
            "source": {"type": "keyword"},
            "paper_id": {"type": "keyword"},
            "snapshot_date": {"type": "date"},
            "title": {"type": "text"},
            "text": {"type": "text"},
            "abstract": {"type": "text"},
            "authors": {"type": "keyword"},
            "institutions": {"type": "keyword"},
            "hf_url": {"type": "keyword"},
            "github_url": {"type": "keyword"},
            "upvotes": {"type": "integer"},
            "github_stars": {"type": "integer"},
            "chunk_index": {"type": "integer"},
            "word_count": {"type": "integer"},
        }
    },
}


class OpenSearchHFIndexBackend(BaseIndexingService):
    """HF OpenSearch indexing backend."""

    def __init__(self, settings: Settings, client: Optional[OpenSearch] = None):
        self.settings = settings
        self.client = client or OpenSearch(
            hosts=[settings.opensearch.host],
            use_ssl=settings.opensearch.use_ssl,
            verify_certs=settings.opensearch.verify_certs,
            ssl_show_warn=False,
        )

    def ensure_indices(self) -> None:
        self._ensure_index(self.settings.opensearch.paper_index_name, HF_PAPER_INDEX_MAPPING)
        self._ensure_index(self.settings.opensearch.chunk_index_name, HF_CHUNK_INDEX_MAPPING)

    def index_papers(self, papers: Iterable[Mapping[str, object]]) -> int:
        indexed = 0
        for paper in papers:
            paper_id = str(paper.get("paper_id", ""))
            snapshot_date = str(paper.get("snapshot_date", ""))
            document_id = f"{paper_id}:{snapshot_date}"
            self.client.index(
                index=self.settings.opensearch.paper_index_name,
                id=document_id,
                body=dict(paper),
                refresh=True,
            )
            indexed += 1
        logger.info("Indexed %s HF paper documents", indexed)
        return indexed

    def index_chunks(self, chunks: Iterable[Mapping[str, object]]) -> int:
        indexed = 0
        for chunk in chunks:
            paper_id = str(chunk.get("paper_id", ""))
            snapshot_date = str(chunk.get("snapshot_date", ""))
            chunk_index = int(chunk.get("chunk_index", 0))
            document_id = f"{paper_id}:{snapshot_date}:{chunk_index}"
            self.client.index(
                index=self.settings.opensearch.chunk_index_name,
                id=document_id,
                body=dict(chunk),
                refresh=True,
            )
            indexed += 1
        logger.info("Indexed %s HF chunk documents", indexed)
        return indexed

    def _ensure_index(self, index_name: str, mapping: dict) -> None:
        if self.client.indices.exists(index=index_name):
            return
        self.client.indices.create(index=index_name, body=mapping)
