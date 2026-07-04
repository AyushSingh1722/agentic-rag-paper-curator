"""
Main Orchestrator for HuggingFace Papers Analyzer

This is the central controller that coordinates all agents:
1. Scraper Agent
2. Analyzer Agent  
3. Clustering Agent
4. Report Generator Agent
5. Database Agent
"""
import argparse
import logging
from datetime import datetime, timedelta
from typing import List, Optional
import sys

from config import Config
from scraper import HuggingFaceScraper
from analyzer import PaperAnalyzer, InsightExtractor
from report_generator import ReportGenerator
from database import PapersDatabase
from utils import save_json, load_json, Timer, get_date_string

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('hf_papers_analyzer.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


class HFPapersOrchestrator:
    """Main orchestrator for the entire pipeline"""
    
    def __init__(self, config: Config = Config):
        self.config = config
        
        # Initialize all agents
        logger.info("Initializing HuggingFace Papers Analyzer...")
        
        self.scraper = HuggingFaceScraper(config)
        self.analyzer = PaperAnalyzer(config)
        self.insight_extractor = InsightExtractor(config)
        self.report_generator = ReportGenerator(config)
        self.database = PapersDatabase()
        
        logger.info("All agents initialized successfully!")
    
    def run_daily_analysis(self, date: str = None, max_papers: int = None, 
                          skip_scraping: bool = False, skip_analysis: bool = False):
        """
        Run complete analysis for a single day
        
        Args:
            date: Date string (YYYY-MM-DD), defaults to today
            max_papers: Limit number of papers (for testing)
            skip_scraping: Skip scraping and load from JSON (for testing)
            skip_analysis: Skip LLM analysis (for testing)
        """
        if date is None:
            date = get_date_string()
        
        logger.info(f"{'='*80}")
        logger.info(f"Starting Daily Analysis for {date}")
        logger.info(f"{'='*80}")
        
        # Step 1: Scrape papers
        if skip_scraping:
            logger.info("Skipping scraping, loading from file...")
            papers = load_json(f"{self.config.INPUT_DIR}/daily_papers_{date.replace('-', '')}.json")
            if not papers:
                logger.error("No data found to load. Set skip_scraping=False")
                return
        else:
            with Timer("Scraping papers"):
                papers = self.scraper.scrape_all_papers(date, max_papers)
            
            # Save raw scraped data
            save_json(papers, f"{self.config.INPUT_DIR}/daily_papers_{date.replace('-', '')}.json")
            logger.info(f"Scraped {len(papers)} papers")
        
        if not papers:
            logger.warning("No papers found for this date")
            return
        
        # Step 2: Analyze papers with LLM
        if skip_analysis:
            logger.info("Skipping LLM analysis...")
        else:
            with Timer("Analyzing papers with LLM"):
                papers = self.analyzer.analyze_all_papers(papers)
            
            # Save analyzed data
            save_json(papers, f"{self.config.ANALYZED_DIR}/analyzed_papers_{date.replace('-', '')}.json")
        
        # Step 3: Cluster papers
        with Timer("Clustering papers"):
            papers, clusters = self.analyzer.cluster_papers(
                papers, 
                method=self.config.CLUSTERING_METHOD,
                n_clusters=self.config.NUM_CLUSTERS
            )
        
        # Save clustered data
        save_json({
            'papers': papers,
            'clusters': clusters
        }, f"{self.config.ANALYZED_DIR}/clustered_papers_{date.replace('-', '')}.json")
        
        logger.info(f"Created {len(clusters)} clusters")
        
        # Step 4: Extract insights
        with Timer("Extracting insights"):
            insights = self.insight_extractor.generate_insights(papers, clusters)
        
        save_json(insights, f"{self.config.ANALYZED_DIR}/insights_{date.replace('-', '')}.json")
        
        # Step 5: Generate reports
        with Timer("Generating reports"):
            reports = self.report_generator.generate_all_reports(papers, clusters, insights, date)
            self.report_generator.save_reports(reports, date)
        
        logger.info(f"Generated {len(reports)} reports")
        
        # Step 6: Save to database
        with Timer("Saving to database"):
            self.database.save_papers_batch(papers, date)
            self.database.save_clusters(clusters, date)
            self.database.save_insights(insights, date)
        
        # Print summary
        logger.info(f"\n{'='*80}")
        logger.info("DAILY ANALYSIS COMPLETE")
        logger.info(f"{'='*80}")
        logger.info(f"Date: {date}")
        logger.info(f"Papers analyzed: {len(papers)}")
        logger.info(f"Clusters created: {len(clusters)}")
        logger.info(f"Reports generated: {len(reports)}")
        logger.info(f"Top upvoted paper: {max(papers, key=lambda x: x.get('upvotes', 0)).get('title', 'N/A')}")
        logger.info(f"\nReports saved to: {self.config.REPORTS_DIR}")
        logger.info(f"Data saved to database: {self.config.DB_PATH}")
        logger.info(f"{'='*80}\n")
    
    def run_weekly_analysis(self, end_date: str = None, days: int = 7):
        """
        Run analysis for a week of papers
        
        Args:
            end_date: End date (YYYY-MM-DD), defaults to today
            days: Number of days to analyze
        """
        if end_date is None:
            end_date = get_date_string()
        
        logger.info(f"{'='*80}")
        logger.info(f"Starting Weekly Analysis (Last {days} days ending {end_date})")
        logger.info(f"{'='*80}")
        
        # Calculate date range
        end = datetime.strptime(end_date, "%Y-%m-%d")
        start = end - timedelta(days=days-1)
        start_date = start.strftime("%Y-%m-%d")
        
        # Retrieve papers from database
        papers = self.database.get_papers_date_range(start_date, end_date)
        
        if not papers:
            logger.warning("No papers found in database for this date range")
            logger.info("Tip: Run daily analysis first to populate the database")
            return
        
        logger.info(f"Loaded {len(papers)} papers from {start_date} to {end_date}")
        
        # Re-cluster all papers
        with Timer("Clustering weekly papers"):
            papers, clusters = self.analyzer.cluster_papers(
                papers,
                method=self.config.CLUSTERING_METHOD,
                n_clusters=min(10, len(papers) // 3)  # More clusters for more papers
            )
        
        # Generate insights
        insights = self.insight_extractor.generate_insights(papers, clusters)
        
        # Generate weekly reports
        week_label = f"{start_date}_to_{end_date}"
        
        with Timer("Generating weekly reports"):
            # Generate all report types
            reports = self.report_generator.generate_all_reports(
                papers, clusters, insights, week_label
            )
            
            # Add weekly-specific insights
            weekly_report = self._generate_weekly_trends_report(papers, start_date, end_date)
            reports['weekly_trends'] = weekly_report
            
            self.report_generator.save_reports(reports, week_label)
        
        logger.info(f"\nWeekly analysis complete!")
        logger.info(f"Papers analyzed: {len(papers)}")
        logger.info(f"Reports saved to: {self.config.REPORTS_DIR}")
    
    def run_monthly_analysis(self, end_date: str = None):
        """Run analysis for a month of papers"""
        return self.run_weekly_analysis(end_date, days=30)
    
    def _generate_weekly_trends_report(self, papers: List, start_date: str, end_date: str) -> str:
        """Generate weekly trends report showing changes over time"""
        md = f"# 📈 Weekly Trends Report\n\n"
        md += f"**Period:** {start_date} to {end_date}\n\n"
        md += f"**Total Papers:** {len(papers)}\n\n"
        md += "---\n\n"
        
        # Daily breakdown
        md += "## 📊 Daily Breakdown\n\n"
        
        daily_counts = {}
        for paper in papers:
            date = paper.get('scraped_date', 'Unknown')
            daily_counts[date] = daily_counts.get(date, 0) + 1
        
        for date in sorted(daily_counts.keys()):
            md += f"- **{date}**: {daily_counts[date]} papers\n"
        
        md += "\n"
        
        # Trending topics
        md += "## 🔥 Trending Topics\n\n"
        
        domains = {}
        for paper in papers:
            if 'analysis' in paper and paper['analysis']:
                domain = paper['analysis'].get('problem_domain', 'Unknown')
                domains[domain] = domains.get(domain, 0) + 1
        
        sorted_domains = sorted(domains.items(), key=lambda x: x[1], reverse=True)
        for domain, count in sorted_domains[:10]:
            md += f"- **{domain}**: {count} papers\n"
        
        md += "\n"
        
        # Most upvoted papers
        md += "## ⭐ Most Popular Papers of the Week\n\n"
        
        sorted_papers = sorted(papers, key=lambda x: x.get('upvotes', 0), reverse=True)
        for i, paper in enumerate(sorted_papers[:10], 1):
            md += f"{i}. [{paper.get('title', 'Untitled')}]({paper.get('hf_url', '')}) "
            md += f"({paper.get('upvotes', 0)} upvotes)\n"
        
        md += "\n"
        
        return md
    
    def close(self):
        """Cleanup resources"""
        if self.database:
            self.database.close()
        logger.info("Orchestrator shutdown complete")


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="HuggingFace Papers Analyzer - Automated paper analysis and reporting"
    )
    
    parser.add_argument(
        '--mode',
        choices=['daily', 'weekly', 'monthly'],
        default='daily',
        help='Analysis mode: daily, weekly, or monthly'
    )
    
    parser.add_argument(
        '--date',
        type=str,
        default=None,
        help='Date for analysis (YYYY-MM-DD). Defaults to today'
    )
    
    parser.add_argument(
        '--max-papers',
        type=int,
        default=None,
        help='Maximum number of papers to process (for testing)'
    )
    
    parser.add_argument(
        '--skip-scraping',
        action='store_true',
        help='Skip scraping and load from saved JSON'
    )
    
    parser.add_argument(
        '--skip-analysis',
        action='store_true',
        help='Skip LLM analysis (faster for testing)'
    )
    
    parser.add_argument(
        '--days',
        type=int,
        default=7,
        help='Number of days for weekly/monthly analysis'
    )
    
    args = parser.parse_args()
    
    # Create orchestrator
    orchestrator = HFPapersOrchestrator()
    
    try:
        if args.mode == 'daily':
            orchestrator.run_daily_analysis(
                date=args.date,
                max_papers=args.max_papers,
                skip_scraping=args.skip_scraping,
                skip_analysis=args.skip_analysis
            )
        
        elif args.mode == 'weekly':
            orchestrator.run_weekly_analysis(
                end_date=args.date,
                days=args.days
            )
        
        elif args.mode == 'monthly':
            orchestrator.run_monthly_analysis(end_date=args.date)
        
    except KeyboardInterrupt:
        logger.info("\nAnalysis interrupted by user")
    except Exception as e:
        logger.error(f"Error during analysis: {str(e)}", exc_info=True)
    finally:
        orchestrator.close()


if __name__ == "__main__":
    main()