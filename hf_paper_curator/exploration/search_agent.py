"""
Intelligent Paper Search Agent for HuggingFace Papers Analyzer

Searches through historical papers (1-12 months) based on user queries
Uses LLM for deep relevance analysis and reasoning
Generates basic and detailed reports
"""

import logging
import time
import json
import re
import requests
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Tuple
from pathlib import Path

from config import Config
from scraper import HuggingFaceScraper
from analyzer import PaperAnalyzer
from database import PapersDatabase
from utils import Timer, save_json, get_date_string

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class MonthlyPapersScraper:
    """
    Scraper for getting all papers from monthly archives
    Uses daily scraping approach for complete coverage (200-300 papers/month)
    """
    
    def __init__(self, config: Config = Config):
        self.config = config
        self.scraper = HuggingFaceScraper(config)
        self.base_url = "https://huggingface.co"
        logger.info("📅 Monthly scraper initialized (using daily scraping for complete coverage)")
    
    def scrape_month(self, year: int, month: int) -> List[Dict]:
        """
        Scrape all papers for a month by fetching each day individually
        
        This gives COMPLETE coverage (all 200-300 papers per month) by scraping
        each daily papers page, which doesn't have pagination issues.
        
        Args:
            year: Year (e.g., 2026)
            month: Month (1-12)
        
        Returns:
            List of all papers for the month (deduplicated)
        """
        logger.info(f"📅 Scraping {year}-{month:02d} via daily papers...")
        
        # Calculate number of days in month
        if month == 12:
            next_month = datetime(year + 1, 1, 1)
        else:
            next_month = datetime(year, month + 1, 1)
        first_day = datetime(year, month, 1)
        num_days = (next_month - first_day).days
        
        all_papers = []
        seen_paper_ids = set()
        
        # Scrape each day
        for day in range(1, num_days + 1):
            date_str = f"{year}-{month:02d}-{day:02d}"
            logger.info(f"  📄 Scraping {date_str} (day {day}/{num_days})...")
            
            # Retry logic for rate limiting
            max_retries = 3
            retry_delay = 30
            
            for attempt in range(max_retries):
                try:
                    daily_papers = self.scraper.scrape_daily_papers(date_str)
                    
                    # Deduplicate (some papers might appear on multiple days)
                    new_papers = []
                    for paper in daily_papers:
                        paper_id = paper.get('id')
                        if paper_id and paper_id not in seen_paper_ids:
                            seen_paper_ids.add(paper_id)
                            new_papers.append(paper)
                    
                    logger.info(f"    ✓ Found {len(daily_papers)} papers ({len(new_papers)} new, {len(daily_papers) - len(new_papers)} duplicates)")
                    all_papers.extend(new_papers)
                    
                    # Success - break retry loop
                    break
                    
                except requests.exceptions.HTTPError as e:
                    if e.response.status_code == 429:
                        # Rate limit hit
                        if attempt < max_retries - 1:
                            wait_time = retry_delay * (2 ** attempt)  # Exponential backoff
                            logger.warning(f"    ⚠️  Rate limit hit (429). Waiting {wait_time}s before retry {attempt + 1}/{max_retries}...")
                            time.sleep(wait_time)
                        else:
                            logger.error(f"    ❌ Failed after {max_retries} retries: {e}")
                            continue
                    else:
                        logger.warning(f"    ⚠️  HTTP error scraping {date_str}: {e}")
                        break
                        
                except Exception as e:
                    logger.warning(f"    ⚠️  Error scraping {date_str}: {e}")
                    break
            
            # Rate limiting between days (be nice to HuggingFace)
            # Increased from 0.5s to 2s to avoid rate limits
            time.sleep(5)
        
        logger.info(f"✅ Total unique papers for {year}-{month:02d}: {len(all_papers)}")
        return all_papers
    
    def get_months_range(self, months_back: int) -> List[Tuple[int, int]]:
        """
        Get list of (year, month) tuples for the past N months
        
        Args:
            months_back: Number of months to go back (1-12)
        
        Returns:
            List of (year, month) tuples in reverse chronological order
        """
        current_date = datetime.now()
        months = []
        
        for i in range(months_back):
            date = current_date - timedelta(days=30 * i)
            months.append((date.year, date.month))
        
        # Remove duplicates and sort
        months = sorted(list(set(months)), reverse=True)
        
        return months
    
    def scrape_months(self, months_back: int) -> Dict[str, List[Dict]]:
        """
        Scrape papers for multiple months using daily scraping (complete coverage)
        
        Args:
            months_back: Number of months to scrape (1-12)
        
        Returns:
            Dictionary with month_key: papers
        """
        months = self.get_months_range(months_back)
        all_papers = {}
        
        logger.info(f"\n{'='*80}")
        logger.info(f"SCRAPING {len(months)} MONTHS OF PAPERS (via daily scraping)")
        logger.info(f"Complete coverage: 200-300 papers/month")
        logger.info(f"{'='*80}\n")
        
        for i, (year, month) in enumerate(months, 1):
            month_key = f"{year}-{month:02d}"
            logger.info(f"[{i}/{len(months)}] Scraping {month_key}...")
            
            papers = self.scrape_month(year, month)
            
            if papers:
                all_papers[month_key] = papers
            
            # Rate limiting between months (longer break to avoid rate limits)
            if i < len(months):
                logger.info(f"  ⏸️  Waiting 5 seconds before next month...")
                time.sleep(300)
        
        # Summary
        logger.info(f"\n{'='*80}")
        logger.info("SCRAPING SUMMARY")
        logger.info(f"{'='*80}")
        total_papers = sum(len(papers) for papers in all_papers.values())
        for month_key, papers in sorted(all_papers.items(), reverse=True):
            logger.info(f"  {month_key}: {len(papers)} papers")
        logger.info(f"  TOTAL: {total_papers} papers across {len(all_papers)} months")
        logger.info(f"{'='*80}\n")
        
        return all_papers


class RelevanceFilter:
    """
    LLM-powered deep relevance analysis
    Evaluates papers for relevance with detailed scientific reasoning
    """
    
    def __init__(self, config: Config = Config):
        self.config = config
        
        # Initialize LLM
        from langchain_openai import AzureChatOpenAI
        azure_config = config.get_azure_config()
        self.llm = AzureChatOpenAI(
            temperature=0.3,  # Lower temperature for more focused analysis
            azure_endpoint=azure_config["endpoint"],
            api_version=azure_config["api_version"],
            api_key=azure_config["api_key"],
            deployment_name=azure_config["deployment_name"],
            request_timeout=config.LLM_TIMEOUT,
            max_tokens=8000
        )
    
    def filter_papers_batch(self, papers: List[Dict], query: str, 
                          batch_size: int = 3) -> List[Dict]:
        """
        Filter papers using LLM in small batches for quality
        
        Args:
            papers: List of paper dictionaries
            query: User's search query
            batch_size: Papers per batch (3-5 recommended)
        
        Returns:
            List of papers with relevance scores and reasoning
        """
        total_batches = (len(papers) - 1) // batch_size + 1
        logger.info(f"\n{'='*80}")
        logger.info(f"LLM FILTERING: {len(papers)} papers in {total_batches} batches")
        logger.info(f"{'='*80}\n")
        
        relevant_papers = []
        
        # Process in batches
        for i in range(0, len(papers), batch_size):
            batch = papers[i:i + batch_size]
            batch_num = i // batch_size + 1
            
            logger.info(f"[Batch {batch_num}/{total_batches}] Evaluating {len(batch)} papers...")
            
            batch_results = self._evaluate_batch(batch, query)
            
            # Add relevant papers (score >= 7)
            relevant_count = 0
            for paper, result in zip(batch, batch_results):
                score = result.get('relevance_score', 0)
                if score >= 7:
                    paper['search_relevance'] = result
                    relevant_papers.append(paper)
                    relevant_count += 1
            
            if relevant_count > 0:
                logger.info(f"  ✅ Found {relevant_count} relevant papers in this batch")
            else:
                logger.info(f"  ❌ No relevant papers in this batch")
            
            # Rate limiting
            time.sleep(1)
        
        logger.info(f"\n{'='*80}")
        logger.info(f"FILTERING COMPLETE: {len(relevant_papers)}/{len(papers)} papers are relevant (≥7 score)")
        logger.info(f"{'='*80}\n")
        
        return relevant_papers
    
    def _evaluate_batch(self, batch: List[Dict], query: str) -> List[Dict]:
        """
        Evaluate a batch of papers for relevance
        
        Args:
            batch: List of papers (3-5 papers)
            query: User's search query
        
        Returns:
            List of evaluation results
        """
        # Prepare batch data
        papers_text = []
        for idx, paper in enumerate(batch, 1):
            papers_text.append(f"""
Paper {idx}:
ID: {paper.get('id', 'N/A')}
Title: {paper.get('title', 'N/A')}
Abstract: {paper.get('abstract', 'N/A')[:1500]}
Authors: {', '.join(paper.get('authors', [])[:5])}
""")
        
        prompt = f"""You are an expert AI research scientist conducting a thorough literature review.

**User's Research Query:**
{query}

**Your Task:**
Analyze each paper below and determine its relevance to the user's research query. Think deeply about:

1. **Direct Relevance**: Does the paper directly address the query topic?
2. **Methodological Value**: Can techniques/methods from this paper be adapted?
3. **Conceptual Insights**: Does it provide ideas, frameworks, or perspectives that could inspire new approaches?
4. **Indirect Connections**: Are there subtle connections that could be valuable?
5. **Learning Potential**: Could studying this paper enhance understanding of the query domain?

Be thorough and thoughtful - consider both explicit and implicit connections. Even if a paper is from a different domain, it might offer valuable methodological insights or transferable ideas.

**Papers to Evaluate:**
{''.join(papers_text)}

**Instructions:**
For each paper, provide:
1. Relevance score (0-10) where:
   - 0-3: Not relevant
   - 4-6: Somewhat relevant, minor connections
   - 7-8: Relevant, useful insights or methods
   - 9-10: Highly relevant, directly addresses query or offers critical insights

2. Detailed reasoning explaining WHY the paper is or isn't relevant. Include:
   - What aspects make it relevant/irrelevant
   - Specific connections to the query
   - How it could be useful (methods, ideas, insights)
   - What the researcher could learn from it

Return ONLY valid JSON in this format:
{{
  "evaluations": [
    {{
      "paper_number": 1,
      "relevance_score": 8,
      "reasoning": "Detailed explanation of relevance...",
      "key_connections": ["Connection 1", "Connection 2"],
      "potential_value": "What the researcher can gain from this paper"
    }},
    {{
      "paper_number": 2,
      "relevance_score": 5,
      "reasoning": "...",
      "key_connections": ["..."],
      "potential_value": "..."
    }}
  ]
}}"""

        try:
            response = self.llm.invoke(prompt)
            response_text = response.content.strip()
            
            # Extract JSON
            response_text = re.sub(r'```json\s*|\s*```', '', response_text)
            result = json.loads(response_text)
            
            evaluations = result.get('evaluations', [])
            
            # Ensure we have results for all papers
            if len(evaluations) != len(batch):
                logger.warning(f"Expected {len(batch)} evaluations, got {len(evaluations)}")
            
            return evaluations
            
        except Exception as e:
            logger.error(f"Error evaluating batch: {e}")
            # Return default (not relevant) for all papers in batch
            return [
                {
                    'paper_number': i+1,
                    'relevance_score': 0,
                    'reasoning': 'Evaluation failed',
                    'key_connections': [],
                    'potential_value': 'N/A'
                }
                for i in range(len(batch))
            ]


class SearchReportGenerator:
    """Generate search result reports (basic and detailed)"""
    
    def __init__(self, config: Config = Config):
        self.config = config
        self.analyzer = PaperAnalyzer(config)
    
    def generate_basic_report(self, relevant_papers: List[Dict], 
                            query: str, months_searched: int,
                            search_date: str, relevance_category: str = "all") -> Tuple[str, Dict]:
        """
        Generate basic search results report
        
        Args:
            relevant_papers: Papers to include
            query: Search query
            months_searched: Number of months searched
            search_date: Date of search
            relevance_category: "high", "medium", or "all"
        
        Returns:
            Tuple of (markdown_report, json_data)
        """
        # Sort by relevance score
        sorted_papers = sorted(
            relevant_papers, 
            key=lambda x: x.get('search_relevance', {}).get('relevance_score', 0),
            reverse=True
        )
        
        # Generate markdown
        md = self._generate_basic_markdown(
            sorted_papers, query, months_searched, search_date, relevance_category
        )
        
        # Generate JSON
        json_data = self._generate_basic_json(
            sorted_papers, query, months_searched, search_date, relevance_category
        )
        
        return md, json_data
    
    def _generate_basic_markdown(self, papers: List[Dict], query: str, 
                                months: int, date: str, relevance_category: str = "all") -> str:
        """Generate basic markdown report"""
        # Determine title based on category
        if relevance_category == "high":
            category_label = "High Relevance (9-10)"
            category_emoji = "⭐"
            category_desc = "These papers directly address your query and are highly relevant."
        elif relevance_category == "medium":
            category_label = "Medium Relevance (7-8)"
            category_emoji = "ℹ️"
            category_desc = "These papers have indirect connections or peripheral relevance to your query."
        else:
            category_label = "All Relevant Papers"
            category_emoji = "🔍"
            category_desc = "Papers with relevance scores ≥7."
        
        md = f"# {category_emoji} Paper Search Results - {category_label}\n\n"
        md += f"**Search Query:** {query}\n\n"
        md += f"**Search Date:** {date}\n\n"
        md += f"**Months Searched:** {months} months back\n\n"
        md += f"**Papers in this report:** {len(papers)}\n\n"
        md += f"*{category_desc}*\n\n"
        md += "---\n\n"
        
        # Papers list
        for i, paper in enumerate(papers, 1):
            relevance = paper.get('search_relevance', {})
            score = relevance.get('relevance_score', 0)
            
            md += f"## Paper {i}: {paper.get('title', 'Untitled')}\n\n"
            md += f"**Relevance Score:** {score}/10\n\n"
            
            # Basic info
            paper_id = paper.get('id', '')
            md += f"**Paper ID:** {paper_id}\n\n"
            
            authors = paper.get('authors', [])
            if authors:
                md += f"**Authors:** {', '.join(authors[:5])}"
                if len(authors) > 5:
                    md += f" (and {len(authors)-5} more)"
                md += "\n\n"
            
            institutions = paper.get('institutions', [])
            if institutions:
                md += f"**Institutions:** {', '.join(institutions)}\n\n"
            
            # Links
            hf_url = paper.get('hf_url', f"https://huggingface.co/papers/{paper_id}")
            md += f"**Links:**\n"
            md += f"- [HuggingFace]({hf_url})\n"
            if paper.get('arxiv_url'):
                md += f"- [arXiv]({paper.get('arxiv_url')})\n"
            if paper.get('github_url'):
                md += f"- [GitHub]({paper.get('github_url')}) (⭐ {paper.get('github_stars', 0)} stars)\n"
            md += "\n"
            
            # Abstract
            abstract = paper.get('abstract', '')
            if abstract:
                md += f"**Abstract:**\n\n{abstract}\n\n"
            
            # Relevance reasoning
            md += f"### 🎯 Relevance Analysis\n\n"
            md += f"**Reasoning:**\n\n{relevance.get('reasoning', 'N/A')}\n\n"
            
            connections = relevance.get('key_connections', [])
            if connections:
                md += f"**Key Connections to Your Query:**\n"
                for conn in connections:
                    md += f"- {conn}\n"
                md += "\n"
            
            value = relevance.get('potential_value', '')
            if value:
                md += f"**Potential Value:**\n\n{value}\n\n"
            
            md += "---\n\n"
        
        return md
    
    def _generate_basic_json(self, papers: List[Dict], query: str,
                           months: int, date: str, relevance_category: str = "all") -> Dict:
        """Generate basic JSON report"""
        json_data = {
            "search_metadata": {
                "query": query,
                "search_date": date,
                "months_searched": months,
                "relevance_category": relevance_category,
                "total_papers": len(papers)
            },
            "papers": []
        }
        
        for paper in papers:
            paper_data = {
                "id": paper.get('id', ''),
                "title": paper.get('title', ''),
                "abstract": paper.get('abstract', ''),
                "authors": paper.get('authors', []),
                "institutions": paper.get('institutions', []),
                "upvotes": paper.get('upvotes', 0),
                "published_date": paper.get('published_date', ''),
                "urls": {
                    "huggingface": paper.get('hf_url', ''),
                    "arxiv": paper.get('arxiv_url', ''),
                    "github": paper.get('github_url', ''),
                    "pdf": paper.get('pdf_url', '')
                },
                "github_stars": paper.get('github_stars', 0),
                "search_relevance": paper.get('search_relevance', {})
            }
            json_data["papers"].append(paper_data)
        
        return json_data
    
    def generate_detailed_report(self, relevant_papers: List[Dict], 
                               query: str, months_searched: int,
                               search_date: str, relevance_category: str = "all") -> str:
        """
        Generate detailed analysis report with full LLM analysis
        
        Args:
            relevant_papers: Papers that passed relevance filter
            query: Search query
            months_searched: Number of months searched
            search_date: Date of search
            relevance_category: "high", "medium", or "all"
        
        Returns:
            Detailed markdown report
        """
        logger.info(f"Generating detailed analysis for {len(relevant_papers)} papers")
        
        # Analyze all relevant papers
        analyzed_papers = []
        for i, paper in enumerate(relevant_papers, 1):
            logger.info(f"Analyzing paper {i}/{len(relevant_papers)}: {paper.get('id')}")
            
            # Check if already analyzed
            if 'analysis' not in paper or not paper['analysis']:
                analysis = self.analyzer.analyze_single_paper(paper)
                paper['analysis'] = analysis
            
            analyzed_papers.append(paper)
            time.sleep(0.5)
        
        # Generate detailed markdown
        md = self._generate_detailed_markdown(
            analyzed_papers, query, months_searched, search_date, relevance_category
        )
        
        return md
    
    def _generate_detailed_markdown(self, papers: List[Dict], query: str,
                                  months: int, date: str, relevance_category: str = "all") -> str:
        """Generate detailed markdown with full analysis"""
        # Sort by relevance
        sorted_papers = sorted(
            papers,
            key=lambda x: x.get('search_relevance', {}).get('relevance_score', 0),
            reverse=True
        )
        
        # Determine title based on category
        if relevance_category == "high":
            category_label = "High Relevance (9-10)"
            category_emoji = "⭐"
        elif relevance_category == "medium":
            category_label = "Medium Relevance (7-8)"
            category_emoji = "ℹ️"
        else:
            category_label = "All Papers"
            category_emoji = "🔬"
        
        md = f"# {category_emoji} Detailed Paper Analysis - {category_label}\n\n"
        md += f"**Search Query:** {query}\n\n"
        md += f"**Search Date:** {date}\n\n"
        md += f"**Months Searched:** {months} months back\n\n"
        md += f"**Papers Analyzed:** {len(papers)}\n\n"
        md += "---\n\n"
        
        for i, paper in enumerate(sorted_papers, 1):
            md += self._format_detailed_paper(paper, i, query)
            md += "\n\n" + "="*80 + "\n\n"
        
        return md
    
    def _format_detailed_paper(self, paper: Dict, index: int, query: str) -> str:
        """Format single paper with full analysis"""
        md = f"## Paper {index}: {paper.get('title', 'Untitled')}\n\n"
        
        # Relevance score
        relevance = paper.get('search_relevance', {})
        score = relevance.get('relevance_score', 0)
        md += f"### ⭐ Relevance Score: {score}/10\n\n"
        
        # Basic info
        paper_id = paper.get('id', '')
        md += f"**Paper ID:** {paper_id}\n"
        md += f"**Upvotes:** {paper.get('upvotes', 0)}\n\n"
        
        authors = paper.get('authors', [])
        if authors:
            md += f"**Authors:** {', '.join(authors[:5])}"
            if len(authors) > 5:
                md += f" (and {len(authors)-5} more)"
            md += "\n\n"
        
        institutions = paper.get('institutions', [])
        if institutions:
            md += f"**Institutions:** {', '.join(institutions)}\n\n"
        
        # Links
        hf_url = paper.get('hf_url', f"https://huggingface.co/papers/{paper_id}")
        md += f"**Links:** [HuggingFace]({hf_url})"
        if paper.get('arxiv_url'):
            md += f" | [arXiv]({paper.get('arxiv_url')})"
        if paper.get('github_url'):
            md += f" | [GitHub]({paper.get('github_url')})"
        md += "\n\n"
        
        # Relevance analysis
        md += f"### 🎯 Why This Paper is Relevant to Your Query\n\n"
        md += f"**Reasoning:**\n{relevance.get('reasoning', 'N/A')}\n\n"
        
        connections = relevance.get('key_connections', [])
        if connections:
            md += f"**Key Connections:**\n"
            for conn in connections:
                md += f"- {conn}\n"
            md += "\n"
        
        value = relevance.get('potential_value', '')
        if value:
            md += f"**Potential Value:** {value}\n\n"
        
        # Full analysis
        analysis = paper.get('analysis', {})
        if analysis and isinstance(analysis, dict):
            # Simple explanation
            simple = analysis.get('simple_explanation', '')
            if simple and simple != 'Not available':
                md += f"### 💡 Simple Explanation\n\n{simple}\n\n"
            
            # Motivation
            motivation = analysis.get('motivation', '')
            if motivation and motivation != 'Not available':
                md += f"### 🎯 Motivation\n\n{motivation}\n\n"
            
            # Problem formulation
            problem = analysis.get('problem_formulation', '')
            if problem and problem != 'Not available':
                md += f"### ❓ Problem Formulation\n\n{problem}\n\n"
            
            # Methodology
            methodology = analysis.get('methodology', '')
            if methodology and methodology != 'Not available':
                md += f"### 🔧 Methodology\n\n{methodology}\n\n"
            
            # Results
            results = analysis.get('results', {})
            if results and isinstance(results, dict):
                md += f"### 📈 Results\n\n"
                
                findings = results.get('key_findings', [])
                if findings and isinstance(findings, list):
                    md += "**Key Findings:**\n"
                    for finding in findings:
                        if finding:
                            md += f"- {finding}\n"
                    md += "\n"
                
                metrics = results.get('metrics', {})
                if metrics and isinstance(metrics, dict):
                    md += "**Metrics:**\n\n"
                    md += "| Metric | Value |\n|--------|-------|\n"
                    for metric, value in metrics.items():
                        md += f"| {metric} | {value} |\n"
                    md += "\n"
                
                datasets = results.get('datasets', [])
                if datasets and isinstance(datasets, list):
                    md += f"**Datasets:** {', '.join(datasets)}\n\n"
            
            # Limitations
            limitations = analysis.get('limitations', [])
            if limitations and isinstance(limitations, list):
                md += f"### ⚠️ Limitations\n\n"
                for lim in limitations:
                    if lim:
                        md += f"- {lim}\n"
                md += "\n"
            
            # Future work
            future = analysis.get('future_work', [])
            if future and isinstance(future, list):
                md += f"### 🔮 Future Directions\n\n"
                for f in future:
                    if f:
                        md += f"- {f}\n"
                md += "\n"
        
        return md


class PaperSearchAgent:
    """
    Main search agent orchestrator
    Coordinates scraping, filtering, analysis, and reporting
    """
    
    def __init__(self, config: Config = Config):
        self.config = config
        self.monthly_scraper = MonthlyPapersScraper(config)
        self.relevance_filter = RelevanceFilter(config)
        self.report_generator = SearchReportGenerator(config)
        self.database = PapersDatabase()
        
        # Create search results directory
        self.search_dir = config.DATA_DIR / "search_results"
        self.search_dir.mkdir(parents=True, exist_ok=True)
    
    def search(self, query: str, months_back: int = 3, 
               batch_size: int = 3, save_to_db: bool = True,
               analyze_medium: bool = False) -> Dict:
        """
        Main search method - uses daily scraping for complete coverage
        
        Args:
            query: User's research query
            months_back: Number of months to search (1-12)
            batch_size: Papers per LLM batch (3-5 recommended)
            save_to_db: Whether to save results to database
            analyze_medium: Whether to generate detailed analysis for medium relevance papers
        
        Returns:
            Dictionary with search results and file paths
        """
        search_date = get_date_string()
        logger.info(f"\n{'='*80}")
        logger.info(f"STARTING PAPER SEARCH")
        logger.info(f"{'='*80}")
        logger.info(f"Query: {query}")
        logger.info(f"Searching: {months_back} months back")
        logger.info(f"Batch size: {batch_size}")
        logger.info(f"Analyze medium relevance: {analyze_medium}")
        logger.info(f"{'='*80}\n")
        
        # Step 1: Scrape papers from monthly archives (via daily scraping)
        with Timer("Scraping monthly papers"):
            monthly_papers = self.monthly_scraper.scrape_months(months_back)
        
        # Flatten papers
        all_papers = []
        for month_key, papers in monthly_papers.items():
            for paper in papers:
                paper['search_month'] = month_key
            all_papers.extend(papers)
        
        logger.info(f"Total papers scraped: {len(all_papers)}")
        
        if not all_papers:
            logger.warning("No papers found!")
            return {"error": "No papers found"}
        
        # Step 2: Filter with LLM
        with Timer("Filtering papers with LLM"):
            relevant_papers = self.relevance_filter.filter_papers_batch(
                all_papers, query, batch_size
            )
        
        logger.info(f"Relevant papers found: {len(relevant_papers)}")
        
        if not relevant_papers:
            logger.info("No relevant papers found for your query")
            return {
                "query": query,
                "months_searched": months_back,
                "total_papers_scanned": len(all_papers),
                "relevant_papers_found": 0
            }
        
        # Step 3: Split by relevance level
        high_relevance = [
            p for p in relevant_papers 
            if p.get('search_relevance', {}).get('relevance_score', 0) >= 9
        ]
        medium_relevance = [
            p for p in relevant_papers 
            if 7 <= p.get('search_relevance', {}).get('relevance_score', 0) < 9
        ]
        
        # Mark category in papers
        for paper in high_relevance:
            paper['relevance_category'] = 'high'
        for paper in medium_relevance:
            paper['relevance_category'] = 'medium'
        
        logger.info(f"High relevance (9-10): {len(high_relevance)} papers")
        logger.info(f"Medium relevance (7-8): {len(medium_relevance)} papers")
        
        # Step 4: Generate reports
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        query_slug = re.sub(r'[^\w\s-]', '', query).strip().replace(' ', '_')[:50]
        
        reports = {}
        
        # HIGH RELEVANCE REPORTS
        if high_relevance:
            logger.info("\nGenerating HIGH RELEVANCE reports...")
            
            with Timer("Generating high relevance basic report"):
                high_basic_md, high_basic_json = self.report_generator.generate_basic_report(
                    high_relevance, query, months_back, search_date, "high"
                )
            
            with Timer("Generating high relevance detailed report"):
                high_detailed_md = self.report_generator.generate_detailed_report(
                    high_relevance, query, months_back, search_date, "high"
                )
            
            # Save high relevance files
            high_basic_md_file = self.search_dir / f"search_high_relevance_basic_{query_slug}_{timestamp}.md"
            high_basic_json_file = self.search_dir / f"search_high_relevance_basic_{query_slug}_{timestamp}.json"
            high_detailed_md_file = self.search_dir / f"search_high_relevance_detailed_{query_slug}_{timestamp}.md"
            
            with open(high_basic_md_file, 'w', encoding='utf-8') as f:
                f.write(high_basic_md)
            save_json(high_basic_json, str(high_basic_json_file))
            with open(high_detailed_md_file, 'w', encoding='utf-8') as f:
                f.write(high_detailed_md)
            
            reports['high_relevance'] = {
                "basic_md": str(high_basic_md_file),
                "basic_json": str(high_basic_json_file),
                "detailed_md": str(high_detailed_md_file)
            }
        
        # MEDIUM RELEVANCE REPORTS
        if medium_relevance:
            logger.info("\nGenerating MEDIUM RELEVANCE reports...")
            
            with Timer("Generating medium relevance basic report"):
                medium_basic_md, medium_basic_json = self.report_generator.generate_basic_report(
                    medium_relevance, query, months_back, search_date, "medium"
                )
            
            # Save medium relevance files
            medium_basic_md_file = self.search_dir / f"search_medium_relevance_basic_{query_slug}_{timestamp}.md"
            medium_basic_json_file = self.search_dir / f"search_medium_relevance_basic_{query_slug}_{timestamp}.json"
            
            with open(medium_basic_md_file, 'w', encoding='utf-8') as f:
                f.write(medium_basic_md)
            save_json(medium_basic_json, str(medium_basic_json_file))
            
            reports['medium_relevance'] = {
                "basic_md": str(medium_basic_md_file),
                "basic_json": str(medium_basic_json_file)
            }
            
            # Optional: Detailed analysis for medium relevance
            if analyze_medium:
                logger.info("Analyzing medium relevance papers (--analyze-medium flag enabled)...")
                
                with Timer("Generating medium relevance detailed report"):
                    medium_detailed_md = self.report_generator.generate_detailed_report(
                        medium_relevance, query, months_back, search_date, "medium"
                    )
                
                medium_detailed_md_file = self.search_dir / f"search_medium_relevance_detailed_{query_slug}_{timestamp}.md"
                with open(medium_detailed_md_file, 'w', encoding='utf-8') as f:
                    f.write(medium_detailed_md)
                
                reports['medium_relevance']['detailed_md'] = str(medium_detailed_md_file)
        
        # SUMMARY REPORT
        with Timer("Generating search summary"):
            summary_md = self._generate_summary_report(
                query, search_date, months_back, len(all_papers),
                high_relevance, medium_relevance, reports, analyze_medium
            )
        
        summary_file = self.search_dir / f"search_summary_{query_slug}_{timestamp}.md"
        with open(summary_file, 'w', encoding='utf-8') as f:
            f.write(summary_md)
        
        reports['summary'] = str(summary_file)
        
        # Print results
        logger.info(f"\n{'='*80}")
        logger.info("SEARCH COMPLETE")
        logger.info(f"{'='*80}")
        logger.info(f"Papers scanned: {len(all_papers)}")
        
        # Show monthly breakdown
        if monthly_papers:
            logger.info(f"\nMonthly breakdown:")
            for month_key in sorted(monthly_papers.keys(), reverse=True):
                count = len(monthly_papers[month_key])
                logger.info(f"  {month_key}: {count} papers")
        
        logger.info(f"\nRelevant papers found: {len(relevant_papers)}")
        logger.info(f"  ├── High relevance (9-10): {len(high_relevance)} papers")
        logger.info(f"  └── Medium relevance (7-8): {len(medium_relevance)} papers")
        logger.info(f"\nReports saved:")
        logger.info(f"  📄 Summary: {summary_file}")
        if high_relevance:
            logger.info(f"\n  High Relevance ({len(high_relevance)} papers):")
            logger.info(f"    - Basic (MD):  {reports['high_relevance']['basic_md']}")
            logger.info(f"    - Basic (JSON): {reports['high_relevance']['basic_json']}")
            logger.info(f"    - Detailed (MD): {reports['high_relevance']['detailed_md']}")
        if medium_relevance:
            logger.info(f"\n  Medium Relevance ({len(medium_relevance)} papers):")
            logger.info(f"    - Basic (MD):  {reports['medium_relevance']['basic_md']}")
            logger.info(f"    - Basic (JSON): {reports['medium_relevance']['basic_json']}")
            if analyze_medium:
                logger.info(f"    - Detailed (MD): {reports['medium_relevance']['detailed_md']}")
        logger.info(f"{'='*80}\n")
        
        # Save to database
        if save_to_db:
            self._save_search_to_database(
                query, high_relevance + medium_relevance, months_back, search_date
            )
        
        return {
            "query": query,
            "search_date": search_date,
            "months_searched": months_back,
            "total_papers_scanned": len(all_papers),
            "relevant_papers_found": len(relevant_papers),
            "high_relevance_count": len(high_relevance),
            "medium_relevance_count": len(medium_relevance),
            "reports": reports,
            "high_relevance_papers": high_relevance,
            "medium_relevance_papers": medium_relevance
        }
    
    def _generate_summary_report(self, query: str, search_date: str, 
                               months_back: int, total_scanned: int,
                               high_relevance: List[Dict], medium_relevance: List[Dict],
                               reports: Dict, analyze_medium: bool) -> str:
        """Generate summary report with overview of results"""
        md = f"# 🔍 Search Summary\n\n"
        md += f"**Query:** {query}\n\n"
        md += f"**Search Date:** {search_date}\n\n"
        md += f"**Time Range:** {months_back} months back\n\n"
        md += "---\n\n"
        
        md += "## 📊 Results Overview\n\n"
        md += f"- **Total Papers Scanned:** {total_scanned}\n"
        md += f"- **Relevant Papers Found:** {len(high_relevance) + len(medium_relevance)}\n\n"
        
        md += "### Relevance Breakdown\n\n"
        md += f"**High Relevance (9-10):** {len(high_relevance)} papers ⭐\n"
        md += f"- These papers directly address your query\n"
        md += f"- Full detailed analysis provided\n"
        md += f"- **Recommendation:** Start here!\n\n"
        
        md += f"**Medium Relevance (7-8):** {len(medium_relevance)} papers ℹ️\n"
        md += f"- These papers have indirect connections or peripheral relevance\n"
        if analyze_medium:
            md += f"- Full detailed analysis provided (--analyze-medium flag enabled)\n\n"
        else:
            md += f"- Basic information only (use --analyze-medium flag for detailed analysis)\n\n"
        
        md += "---\n\n"
        
        # Top papers preview
        if high_relevance:
            md += "## ⭐ Top High Relevance Papers (Preview)\n\n"
            sorted_high = sorted(
                high_relevance, 
                key=lambda x: x.get('search_relevance', {}).get('relevance_score', 0),
                reverse=True
            )
            
            for i, paper in enumerate(sorted_high[:5], 1):
                score = paper['search_relevance']['relevance_score']
                title = paper.get('title', 'Untitled')
                md += f"{i}. **[{score}/10]** {title}\n"
            
            if len(high_relevance) > 5:
                md += f"\n*...and {len(high_relevance)-5} more high relevance papers*\n"
            md += "\n"
        
        md += "---\n\n"
        
        # Reports generated
        md += "## 📄 Reports Generated\n\n"
        
        if high_relevance:
            md += "### High Relevance Papers\n"
            md += f"- 📋 [Basic Report (Markdown)]({Path(reports['high_relevance']['basic_md']).name})\n"
            md += f"- 💾 [Basic Report (JSON)]({Path(reports['high_relevance']['basic_json']).name})\n"
            md += f"- 🔬 [Detailed Analysis]({Path(reports['high_relevance']['detailed_md']).name}) ⭐\n\n"
        
        if medium_relevance:
            md += "### Medium Relevance Papers\n"
            md += f"- 📋 [Basic Report (Markdown)]({Path(reports['medium_relevance']['basic_md']).name})\n"
            md += f"- 💾 [Basic Report (JSON)]({Path(reports['medium_relevance']['basic_json']).name})\n"
            if analyze_medium:
                md += f"- 🔬 [Detailed Analysis]({Path(reports['medium_relevance']['detailed_md']).name})\n"
            md += "\n"
        
        md += "---\n\n"
        
        # Quick stats
        if high_relevance or medium_relevance:
            all_papers = high_relevance + medium_relevance
            
            md += "## 📈 Quick Statistics\n\n"
            
            # Papers with GitHub
            with_github = sum(1 for p in all_papers if p.get('github_url'))
            md += f"- **Papers with Code:** {with_github}/{len(all_papers)} "
            md += f"({with_github/len(all_papers)*100:.1f}%)\n"
            
            # Institutions
            institutions = set()
            for paper in all_papers:
                institutions.update(paper.get('institutions', []))
            md += f"- **Institutions Represented:** {len(institutions)}\n"
            
            # Monthly distribution
            monthly_counts = {}
            for paper in all_papers:
                month = paper.get('search_month', 'Unknown')
                monthly_counts[month] = monthly_counts.get(month, 0) + 1
            
            if len(monthly_counts) > 1:
                md += f"\n**Papers by Month:**\n"
                for month in sorted(monthly_counts.keys(), reverse=True):
                    md += f"- {month}: {monthly_counts[month]} papers\n"
            
            md += "\n"
        
        md += "---\n\n"
        
        # Recommendations
        md += "## 💡 Recommended Reading Order\n\n"
        md += "1. **Start with High Relevance papers** - These directly address your query\n"
        md += "2. **Review the detailed analysis** to understand methodology and results\n"
        md += "3. **Check Medium Relevance papers** if you need broader context\n"
        md += "4. **Look for GitHub repos** to see implementations\n\n"
        
        # Time/cost savings
        if medium_relevance and not analyze_medium:
            md += "## ⚡ Efficiency Note\n\n"
            md += f"By analyzing only high relevance papers in detail, you saved:\n"
            md += f"- **Time:** ~{len(medium_relevance) * 2} minutes\n"
            md += f"- **Cost:** ~${len(medium_relevance) * 0.20:.2f}\n"
            md += f"\nTo analyze medium relevance papers, run with `--analyze-medium` flag.\n\n"
        
        md += "---\n\n"
        md += f"*Search completed on {search_date}*\n"
        
        return md
    
    def _save_search_to_database(self, query: str, papers: List[Dict],
                                months: int, search_date: str):
        """Save search results to database"""
        try:
            # Save search query
            cursor = self.database.conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS search_queries (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    query TEXT,
                    search_date TEXT,
                    months_searched INTEGER,
                    papers_found INTEGER,
                    created_at TEXT
                )
            ''')
            
            cursor.execute('''
                INSERT INTO search_queries (query, search_date, months_searched, papers_found, created_at)
                VALUES (?, ?, ?, ?, ?)
            ''', (query, search_date, months, len(papers), datetime.now().isoformat()))
            
            search_id = cursor.lastrowid
            
            # Save search results
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS search_results (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    search_id INTEGER,
                    paper_id TEXT,
                    relevance_score INTEGER,
                    relevance_category TEXT,
                    reasoning TEXT,
                    key_connections TEXT,
                    potential_value TEXT,
                    FOREIGN KEY (search_id) REFERENCES search_queries(id)
                )
            ''')
            
            for paper in papers:
                relevance = paper.get('search_relevance', {})
                category = paper.get('relevance_category', 'unknown')
                cursor.execute('''
                    INSERT INTO search_results 
                    (search_id, paper_id, relevance_score, relevance_category, reasoning, key_connections, potential_value)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                ''', (
                    search_id,
                    paper.get('id', ''),
                    relevance.get('relevance_score', 0),
                    category,
                    relevance.get('reasoning', ''),
                    json.dumps(relevance.get('key_connections', [])),
                    relevance.get('potential_value', '')
                ))
            
            self.database.conn.commit()
            logger.info(f"Search results saved to database (search_id: {search_id})")
            
        except Exception as e:
            logger.error(f"Error saving to database: {e}")


def interactive_search():
    """Interactive CLI for paper search"""
    print("\n" + "="*80)
    print("🔍 HUGGINGFACE PAPERS SEARCH AGENT")
    print("="*80 + "\n")
    
    # Get query
    print("Enter your research query (what papers are you looking for?):")
    query = input("> ").strip()
    
    if not query:
        print("❌ Query cannot be empty!")
        return
    
    # Get time range
    print("\nHow many months back should I search? (1-12)")
    print("  1 = Last month")
    print("  3 = Last 3 months (recommended)")
    print("  6 = Last 6 months")
    print("  12 = Last year")
    
    try:
        months_back = int(input("> ").strip())
        if months_back < 1 or months_back > 12:
            print("❌ Please enter a number between 1 and 12")
            return
    except ValueError:
        print("❌ Please enter a valid number")
        return
    
    # Get batch size
    print("\nBatch size for LLM filtering (3-5 recommended, default: 3):")
    batch_input = input("> ").strip()
    batch_size = int(batch_input) if batch_input else 3
    
    # Get analyze_medium option
    print("\nAnalyze medium relevance papers (7-8) in detail? (y/n, default: n)")
    print("  y = Full detailed analysis for ALL papers (slower, more expensive)")
    print("  n = Detailed analysis only for high relevance (9-10) papers (faster, recommended)")
    analyze_medium_input = input("> ").strip().lower()
    analyze_medium = analyze_medium_input == 'y'
    
    # Confirm
    print(f"\n{'='*80}")
    print("SEARCH CONFIGURATION")
    print(f"{'='*80}")
    print(f"Query: {query}")
    print(f"Time range: {months_back} months back (~{months_back * 250} papers to scan)")
    print(f"Batch size: {batch_size}")
    print(f"Analyze medium relevance: {'Yes' if analyze_medium else 'No (only high relevance)'}")
    print(f"Scraping: Daily method (complete coverage)")
    print(f"{'='*80}\n")
    
    proceed = input("Proceed with search? (y/n): ").strip().lower()
    if proceed != 'y':
        print("Search cancelled.")
        return
    
    # Run search
    agent = PaperSearchAgent()
    results = agent.search(query, months_back, batch_size, 
                          analyze_medium=analyze_medium)
    
    print("\n✅ Search complete! Check the search_results directory for reports.")


if __name__ == "__main__":
    # Run interactive search
    interactive_search()