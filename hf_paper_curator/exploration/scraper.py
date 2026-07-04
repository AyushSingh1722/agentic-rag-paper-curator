"""
Optimized Hybrid HuggingFace Paper Scraper
- Fast: Scrapes main listing page (1 request for all papers)
- Optional: Scrapes individual pages for comments
- Reliable: JSON extraction instead of HTML parsing
- Compatible with Config class
"""

import requests
from bs4 import BeautifulSoup
import time
import logging
import json
import re
from html import unescape
from typing import List, Dict, Optional
from datetime import datetime

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class HuggingFaceScraper:
    """Scrapes papers from HuggingFace daily papers page"""
    
    def __init__(self, config=None):
        """
        Initialize scraper
        
        Args:
            config: Config class or object with SCRAPE_COMMENTS and SCRAPE_RATE_LIMIT attributes
        """
        # Handle both Config class and individual parameters
        if config is not None:
            self.scrape_comments = getattr(config, 'SCRAPE_COMMENTS', False)
            self.rate_limit = getattr(config, 'SCRAPE_RATE_LIMIT', 1.0)
        else:
            self.scrape_comments = False
            self.rate_limit = 1.0
        
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        self.base_url = "https://huggingface.co"
    
    def scrape_all_papers(self, date_string: Optional[str] = None, max_papers: Optional[int] = None) -> List[Dict]:
        """
        Scrape all papers for a given date (compatible with main.py interface)
        
        Args:
            date_string: Date in YYYY-MM-DD format (e.g., "2025-12-26")
            max_papers: Maximum number of papers to return
        
        Returns:
            List of paper dictionaries
        """
        papers = self.scrape_daily_papers(date_string)
        
        if max_papers and len(papers) > max_papers:
            papers = papers[:max_papers]
            logger.info(f"Limited to {max_papers} papers")
        
        return papers
    
    def scrape_daily_papers(self, date_string: Optional[str] = None) -> List[Dict]:
        """
        Scrape all papers for a given date
        
        Args:
            date_string: Date in YYYY-MM-DD format (e.g., "2025-12-26")
                        If None, scrapes latest daily papers
        
        Returns:
            List of paper dictionaries
        """
        if date_string:
            url = f"{self.base_url}/papers/date/{date_string}"
        else:
            url = f"{self.base_url}/papers"
        
        logger.info(f"Scraping papers from: {url}")
        
        try:
            # STEP 1: Get all papers from main listing page (FAST)
            papers = self._scrape_listing_page(url)
            logger.info(f"Found {len(papers)} papers from listing page")
            
            # STEP 2: Optionally get comments from individual pages
            if self.scrape_comments and papers:
                logger.info("Comment scraping enabled - fetching individual pages...")
                self._enrich_with_comments(papers)
            
            return papers
            
        except Exception as e:
            logger.error(f"Error scraping papers: {e}")
            return []
    
    def _scrape_listing_page(self, url: str) -> List[Dict]:
        """
        Scrape main listing page to get all papers at once
        
        Returns:
            List of paper dictionaries with all core data
        """
        try:
            response = requests.get(url, headers=self.headers, timeout=30)
            response.raise_for_status()
            
            # Extract JSON data from the page
            papers = self._extract_papers_from_html(response.text)
            
            if not papers:
                logger.warning("No papers found in listing page")
                return []
            
            return papers
            
        except Exception as e:
            logger.error(f"Error scraping listing page: {e}")
            return []
    
    def _extract_papers_from_html(self, html: str) -> List[Dict]:
        """
        Extract paper data from embedded JSON in HTML
        
        Args:
            html: Raw HTML content
            
        Returns:
            List of paper dictionaries
        """
        try:
            # Find the DailyPapers component data
            pattern = r'data-target="DailyPapers"\s+data-props="({.+?})(?:">|"[\s>])'
            match = re.search(pattern, html, re.DOTALL)
            
            if not match:
                logger.error("Could not find DailyPapers data in HTML")
                return []
            
            # Unescape HTML entities and parse JSON
            json_str = unescape(match.group(1))
            data = json.loads(json_str)
            
            daily_papers = data.get('dailyPapers', [])
            
            papers = []
            for idx, item in enumerate(daily_papers):
                paper_data = item.get('paper', {})
                
                # Extract paper information (compatible with database schema)
                paper = {
                    # Core fields
                    'id': paper_data.get('id', ''),
                    'title': paper_data.get('title', ''),
                    'abstract': paper_data.get('summary', ''),  # Map 'summary' to 'abstract' for DB
                    'summary': paper_data.get('summary', ''),   # Keep both for compatibility
                    
                    # Metadata
                    'upvotes': paper_data.get('upvotes', 0),
                    'daily_rank': idx + 1,
                    'published_date': paper_data.get('publishedAt', ''),
                    'published_at': paper_data.get('publishedAt', ''),
                    'submitted_at': paper_data.get('submittedOnDailyAt', ''),
                    'scraped_at': datetime.now().isoformat(),
                    
                    # Authors & Institutions
                    'authors': [a.get('name', '') for a in paper_data.get('authors', [])],
                    'institutions': [paper_data.get('organization', {}).get('fullname', '')],
                    'organization': paper_data.get('organization', {}).get('fullname', ''),
                    'organization_short': paper_data.get('organization', {}).get('name', ''),
                    
                    # URLs
                    'arxiv_id': paper_data.get('id', ''),
                    'arxiv_url': f"https://arxiv.org/abs/{paper_data.get('id', '')}",
                    'pdf_url': f"https://arxiv.org/pdf/{paper_data.get('id', '')}.pdf",
                    'hf_url': f"{self.base_url}/papers/{paper_data.get('id', '')}",
                    'huggingface_url': f"{self.base_url}/papers/{paper_data.get('id', '')}",
                    'github_url': paper_data.get('githubRepo', ''),
                    'project_url': paper_data.get('projectPage', ''),
                    
                    # Additional metadata
                    'github_stars': paper_data.get('githubStars', 0),
                    'thumbnail_url': item.get('thumbnail', ''),
                    'media_urls': paper_data.get('mediaUrls', []),
                    
                    # Comments
                    'num_comments': item.get('numComments', 0),
                    'is_author_participating': item.get('isAuthorParticipating', False),
                    'comments': [],  # Will be populated if SCRAPE_COMMENTS=True
                    
                    # Submitter
                    'submitted_by': item.get('submittedBy', {}).get('name', ''),
                    
                    # AI fields
                    'ai_summary': paper_data.get('ai_summary', ''),
                    'ai_keywords': paper_data.get('ai_keywords', []),
                    
                    # Badges
                    'badges': [],
                    
                    # Citation counts (for compatibility)
                    'models_citing': 0,
                    'datasets_citing': 0,
                    'spaces_citing': 0,
                    'collections': [],
                }
                
                # Add badges
                if idx == 0:
                    paper['badges'].append("#1 Paper of the day")
                elif idx == 1:
                    paper['badges'].append("#2 Paper of the day")
                elif idx == 2:
                    paper['badges'].append("#3 Paper of the day")
                
                papers.append(paper)
            
            return papers
            
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse JSON: {e}")
            return []
        except Exception as e:
            logger.error(f"Error extracting papers: {e}")
            return []
    
    def _enrich_with_comments(self, papers: List[Dict]) -> None:
        """
        Fetch full comment text from individual paper pages
        
        Args:
            papers: List of paper dictionaries to enrich (modified in-place)
        """
        for i, paper in enumerate(papers):
            try:
                logger.info(f"Fetching comments for paper {i+1}/{len(papers)}: {paper['id']}")
                
                # Scrape individual paper page
                comments = self._scrape_paper_comments(paper['id'])
                paper['comments'] = comments
                
                # Rate limiting
                if i < len(papers) - 1:
                    time.sleep(self.rate_limit)
                    
            except Exception as e:
                logger.error(f"Error fetching comments for {paper['id']}: {e}")
                paper['comments'] = []
    
    def _scrape_paper_comments(self, paper_id: str) -> List[Dict]:
        """
        Scrape comments from individual paper page
        
        Args:
            paper_id: Paper ID (e.g., "2512.21218")
            
        Returns:
            List of comment dictionaries
        """
        try:
            url = f"{self.base_url}/papers/{paper_id}"
            response = requests.get(url, headers=self.headers, timeout=30)
            response.raise_for_status()
            
            # Extract comments from PaperContent data-props
            pattern = r'data-target="PaperContent"\s+data-props="({.+?})"'
            match = re.search(pattern, response.text, re.DOTALL)
            
            if not match:
                return []
            
            json_str = unescape(match.group(1))
            data = json.loads(json_str)
            
            comments_data = data.get('comments', [])
            
            comments = []
            for comment_data in comments_data:
                comment = {
                    'id': comment_data.get('id', ''),
                    'author': comment_data.get('author', {}).get('fullname', ''),
                    'author_username': comment_data.get('author', {}).get('user', ''),
                    'created_at': comment_data.get('createdAt', ''),
                    'text': comment_data.get('data', {}).get('latest', {}).get('raw', ''),
                    'edited': comment_data.get('data', {}).get('edited', False),
                }
                comments.append(comment)
            
            return comments
            
        except Exception as e:
            logger.error(f"Error scraping comments for {paper_id}: {e}")
            return []
    
    def scrape_paper(self, paper_id: str) -> Optional[Dict]:
        """
        Scrape a single paper by ID
        
        Args:
            paper_id: Paper ID (e.g., "2512.21218")
            
        Returns:
            Paper dictionary or None if failed
        """
        try:
            url = f"{self.base_url}/papers/{paper_id}"
            logger.info(f"Scraping paper: {paper_id}")
            
            response = requests.get(url, headers=self.headers, timeout=30)
            response.raise_for_status()
            
            # Extract from PaperContent JSON
            pattern = r'data-target="PaperContent"\s+data-props="({.+?})"'
            match = re.search(pattern, response.text, re.DOTALL)
            
            if not match:
                logger.error(f"Could not find paper data for {paper_id}")
                return None
            
            json_str = unescape(match.group(1))
            data = json.loads(json_str)
            
            paper_data = data.get('paper', {})
            
            # Build paper dict
            paper = {
                'id': paper_data.get('id', ''),
                'title': paper_data.get('title', ''),
                'abstract': paper_data.get('summary', ''),
                'summary': paper_data.get('summary', ''),
                'upvotes': paper_data.get('upvotes', 0),
                'authors': [a.get('name', '') for a in paper_data.get('authors', [])],
                'institutions': [paper_data.get('organization', {}).get('fullname', '')],
                'organization': paper_data.get('organization', {}).get('fullname', ''),
                'arxiv_url': f"https://arxiv.org/abs/{paper_id}",
                'hf_url': url,
                'github_url': paper_data.get('githubRepo', ''),
                'project_url': paper_data.get('projectPage', ''),
                'daily_rank': paper_data.get('dailyPaperRank', 0),
            }
            
            # Add comments if enabled
            if self.scrape_comments:
                comments_data = data.get('comments', [])
                paper['comments'] = [
                    {
                        'author': c.get('author', {}).get('fullname', ''),
                        'text': c.get('data', {}).get('latest', {}).get('raw', ''),
                        'created_at': c.get('createdAt', ''),
                    }
                    for c in comments_data
                ]
            
            logger.info(f"Successfully scraped paper: {paper_id}")
            return paper
            
        except Exception as e:
            logger.error(f"Error scraping paper {paper_id}: {e}")
            return None


def main():
    """Test the scraper"""
    # Test with comments disabled (FAST)
    print("\n" + "="*80)
    print("TEST 1: Fast scraping (no comments)")
    print("="*80)
    
    scraper = HuggingFaceScraper()
    start = time.time()
    papers = scraper.scrape_daily_papers("2025-12-26")
    elapsed = time.time() - start
    
    print(f"\n✅ Scraped {len(papers)} papers in {elapsed:.2f} seconds")
    
    if papers:
        print(f"\n📄 First paper:")
        p = papers[0]
        print(f"  Title: {p['title']}")
        print(f"  Upvotes: {p['upvotes']}")
        print(f"  Authors: {', '.join(p['authors'][:3])}")
        print(f"  Organization: {p['organization']}")
        print(f"  Abstract: {p['abstract'][:200]}...")
        print(f"  Comments: {p['num_comments']} (count only)")


if __name__ == "__main__":
    main()