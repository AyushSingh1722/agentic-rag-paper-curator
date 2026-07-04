import json
import logging
import re
import time
from datetime import datetime, timezone
from html import unescape
from pathlib import Path
from typing import Optional

import requests

from ...config import Settings
from ...schemas.papers import HFComment, HFDailyPaper, HFPaperRecord, HFPaperSnapshot

logger = logging.getLogger(__name__)

DAILY_PAPERS_PATTERN = r'data-target="DailyPapers"\s+data-props="({.+?})(?:">|"[\s>])'
PAPER_CONTENT_PATTERN = r'data-target="PaperContent"\s+data-props="({.+?})"'


class HuggingFaceDailyScraper:
    """HF daily papers scraper adapted into the separate production package."""

    def __init__(self, settings: Settings, session: Optional[requests.Session] = None):
        self.settings = settings
        self.session = session or requests.Session()
        self.session.headers.update({"User-Agent": settings.source.user_agent})

    def scrape_daily_papers(self, date_str: Optional[str] = None, max_papers: Optional[int] = None) -> list[HFDailyPaper]:
        target_date = date_str or datetime.now(timezone.utc).strftime("%Y-%m-%d")
        url = self._build_daily_url(target_date)
        response = self._get(url)
        self._persist_raw_response(response.text, f"daily_{target_date}.html")

        papers = self._extract_daily_papers_from_html(response.text, snapshot_date=target_date)
        if max_papers is not None:
            papers = papers[:max_papers]

        if self.settings.source.scrape_comments:
            self._enrich_with_comments(papers)

        return papers

    def scrape_paper(self, paper_id: str, snapshot_date: Optional[str] = None) -> Optional[HFDailyPaper]:
        snapshot_date = snapshot_date or datetime.now(timezone.utc).strftime("%Y-%m-%d")
        url = f"{self.settings.source.base_url}/papers/{paper_id}"
        response = self._get(url)
        self._persist_raw_response(response.text, f"paper_{paper_id}.html")

        payload = self._extract_json_payload(response.text, PAPER_CONTENT_PATTERN, "PaperContent")
        if payload is None:
            return None

        paper_data = payload.get("paper", {})
        comments_data = payload.get("comments", [])
        return self._normalize_paper_content(
            paper_data=paper_data,
            comments_data=comments_data,
            paper_url=url,
            snapshot_date=snapshot_date,
        )

    def _build_daily_url(self, date_str: str) -> str:
        path = self.settings.source.daily_papers_path_template.format(date=date_str)
        return f"{self.settings.source.base_url}{path}"

    def _get(self, url: str) -> requests.Response:
        last_error: Optional[Exception] = None
        for attempt in range(1, self.settings.source.max_retries + 1):
            try:
                response = self.session.get(url, timeout=self.settings.source.request_timeout_seconds)
                response.raise_for_status()
                return response
            except requests.RequestException as exc:
                last_error = exc
                if attempt == self.settings.source.max_retries:
                    break
                delay = self.settings.source.retry_delay_seconds * attempt
                logger.warning("HF request failed for %s on attempt %s/%s: %s", url, attempt, self.settings.source.max_retries, exc)
                time.sleep(delay)

        assert last_error is not None
        raise last_error

    def _extract_daily_papers_from_html(self, html: str, snapshot_date: str) -> list[HFDailyPaper]:
        payload = self._extract_json_payload(html, DAILY_PAPERS_PATTERN, "DailyPapers")
        if payload is None:
            return []

        daily_papers = payload.get("dailyPapers", [])
        normalized: list[HFDailyPaper] = []
        for index, item in enumerate(daily_papers, start=1):
            normalized.append(self._normalize_daily_paper(item=item, daily_rank=index, snapshot_date=snapshot_date))
        return normalized

    def _extract_json_payload(self, html: str, pattern: str, label: str) -> Optional[dict]:
        match = re.search(pattern, html, re.DOTALL)
        if not match:
            logger.error("Could not find %s payload in HF HTML", label)
            return None

        try:
            return json.loads(unescape(match.group(1)))
        except json.JSONDecodeError as exc:
            logger.error("Failed to decode %s payload: %s", label, exc)
            return None

    def _normalize_daily_paper(self, item: dict, daily_rank: int, snapshot_date: str) -> HFDailyPaper:
        paper_data = item.get("paper", {})
        paper_id = paper_data.get("id", "")
        organization = paper_data.get("organization", {}) or {}
        badges = self._badges_for_rank(daily_rank)
        raw_metadata = {
            "submitter": item.get("submittedBy", {}),
            "organization": organization,
            "num_comments": item.get("numComments", 0),
        }

        paper = HFPaperRecord(
            paper_id=paper_id,
            arxiv_id=paper_id,
            title=paper_data.get("title", ""),
            abstract=paper_data.get("summary", ""),
            summary=paper_data.get("summary", ""),
            authors=[author.get("name", "") for author in paper_data.get("authors", []) if author.get("name")],
            institutions=[organization.get("fullname", "")] if organization.get("fullname") else [],
            primary_institution=organization.get("fullname", ""),
            organization_short=organization.get("name", ""),
            published_at=paper_data.get("publishedAt", ""),
            submitted_at=paper_data.get("submittedOnDailyAt", ""),
            arxiv_url=f"https://arxiv.org/abs/{paper_id}" if paper_id else "",
            pdf_url=f"https://arxiv.org/pdf/{paper_id}.pdf" if paper_id else "",
            hf_url=f"{self.settings.source.base_url}/papers/{paper_id}" if paper_id else "",
            github_url=paper_data.get("githubRepo", ""),
            project_url=paper_data.get("projectPage", ""),
            thumbnail_url=item.get("thumbnail", ""),
            media_urls=paper_data.get("mediaUrls", []),
            raw_metadata=raw_metadata,
        )

        snapshot = HFPaperSnapshot(
            paper_id=paper_id,
            snapshot_date=snapshot_date,
            scraped_at=datetime.now(timezone.utc),
            daily_rank=daily_rank,
            upvotes=paper_data.get("upvotes", 0),
            github_stars=paper_data.get("githubStars", 0),
            num_comments=item.get("numComments", 0),
            is_author_participating=item.get("isAuthorParticipating", False),
            submitted_by=item.get("submittedBy", {}).get("name", ""),
            badges=badges,
            ai_summary=paper_data.get("ai_summary", ""),
            ai_keywords=paper_data.get("ai_keywords", []),
            models_citing=0,
            datasets_citing=0,
            spaces_citing=0,
            collections=[],
        )

        return HFDailyPaper(paper=paper, snapshot=snapshot, comments=[])

    def _normalize_paper_content(
        self,
        paper_data: dict,
        comments_data: list[dict],
        paper_url: str,
        snapshot_date: str,
    ) -> Optional[HFDailyPaper]:
        paper_id = paper_data.get("id", "")
        if not paper_id:
            logger.error("Paper content payload missing paper id")
            return None

        organization = paper_data.get("organization", {}) or {}
        comments = [self._normalize_comment(comment) for comment in comments_data]

        paper = HFPaperRecord(
            paper_id=paper_id,
            arxiv_id=paper_id,
            title=paper_data.get("title", ""),
            abstract=paper_data.get("summary", ""),
            summary=paper_data.get("summary", ""),
            authors=[author.get("name", "") for author in paper_data.get("authors", []) if author.get("name")],
            institutions=[organization.get("fullname", "")] if organization.get("fullname") else [],
            primary_institution=organization.get("fullname", ""),
            organization_short=organization.get("name", ""),
            published_at=paper_data.get("publishedAt", ""),
            submitted_at=paper_data.get("submittedOnDailyAt", ""),
            arxiv_url=f"https://arxiv.org/abs/{paper_id}",
            pdf_url=f"https://arxiv.org/pdf/{paper_id}.pdf",
            hf_url=paper_url,
            github_url=paper_data.get("githubRepo", ""),
            project_url=paper_data.get("projectPage", ""),
            thumbnail_url="",
            media_urls=paper_data.get("mediaUrls", []),
            raw_metadata={"organization": organization},
        )

        snapshot = HFPaperSnapshot(
            paper_id=paper_id,
            snapshot_date=snapshot_date,
            scraped_at=datetime.now(timezone.utc),
            daily_rank=paper_data.get("dailyPaperRank", 0),
            upvotes=paper_data.get("upvotes", 0),
            github_stars=paper_data.get("githubStars", 0),
            num_comments=len(comments),
            is_author_participating=False,
            submitted_by="",
            badges=[],
            ai_summary=paper_data.get("ai_summary", ""),
            ai_keywords=paper_data.get("ai_keywords", []),
            models_citing=0,
            datasets_citing=0,
            spaces_citing=0,
            collections=[],
        )

        return HFDailyPaper(paper=paper, snapshot=snapshot, comments=comments)

    def _normalize_comment(self, comment_data: dict) -> HFComment:
        author = comment_data.get("author", {}) or {}
        comment_body = comment_data.get("data", {}) or {}
        latest = comment_body.get("latest", {}) or {}
        return HFComment(
            id=comment_data.get("id", ""),
            author=author.get("fullname", ""),
            author_username=author.get("user", ""),
            created_at=comment_data.get("createdAt", ""),
            text=latest.get("raw", ""),
            edited=comment_body.get("edited", False),
        )

    def _enrich_with_comments(self, papers: list[HFDailyPaper]) -> None:
        for index, paper in enumerate(papers):
            detailed = self.scrape_paper(paper.paper_id, snapshot_date=paper.snapshot.snapshot_date)
            if detailed is not None:
                paper.comments = detailed.comments
            if index < len(papers) - 1:
                time.sleep(self.settings.source.rate_limit_delay_seconds)

    def _persist_raw_response(self, html: str, filename: str) -> None:
        if not self.settings.source.persist_raw_responses:
            return

        raw_dir = Path(self.settings.paths.raw_dir)
        raw_dir.mkdir(parents=True, exist_ok=True)
        target = raw_dir / filename
        target.write_text(html, encoding="utf-8")

    @staticmethod
    def _badges_for_rank(rank: int) -> list[str]:
        if rank == 1:
            return ["#1 Paper of the day"]
        if rank == 2:
            return ["#2 Paper of the day"]
        if rank == 3:
            return ["#3 Paper of the day"]
        return []
