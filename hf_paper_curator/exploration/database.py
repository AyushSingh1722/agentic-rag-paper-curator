"""
Database module for storing and querying papers
Fixed: Proper cluster ID handling with composite primary key
"""
import sqlite3
import json
import logging
from typing import Dict, List, Optional
from datetime import datetime

from config import Config

logger = logging.getLogger(__name__)


class PapersDatabase:
    """SQLite database for storing papers and analysis"""
    
    def __init__(self, db_path: str = None):
        if db_path is None:
            db_path = Config.DB_PATH
        
        self.db_path = db_path
        self.conn = None
        self.init_database()
    
    def init_database(self):
        """Initialize database and create tables"""
        try:
            self.conn = sqlite3.connect(self.db_path)
            self.conn.row_factory = sqlite3.Row
            
            cursor = self.conn.cursor()
            
            # Papers table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS papers (
                    id TEXT PRIMARY KEY,
                    title TEXT,
                    abstract TEXT,
                    ai_summary TEXT,
                    authors TEXT,
                    institutions TEXT,
                    published_date TEXT,
                    submitted_by TEXT,
                    upvotes INTEGER DEFAULT 0,
                    github_url TEXT,
                    github_stars INTEGER DEFAULT 0,
                    arxiv_url TEXT,
                    pdf_url TEXT,
                    hf_url TEXT,
                    badges TEXT,
                    models_citing INTEGER DEFAULT 0,
                    datasets_citing INTEGER DEFAULT 0,
                    spaces_citing INTEGER DEFAULT 0,
                    collections TEXT,
                    comments TEXT,
                    scraped_date TEXT,
                    scraped_at TEXT,
                    analysis TEXT,
                    cluster_id INTEGER,
                    UNIQUE(id, scraped_date)
                )
            ''')
            
            # Clusters table - FIXED: Composite primary key (date, id)
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS clusters (
                    id INTEGER,
                    date TEXT,
                    cluster_name TEXT,
                    theme TEXT,
                    key_topics TEXT,
                    paper_count INTEGER,
                    paper_ids TEXT,
                    created_at TEXT,
                    PRIMARY KEY (date, id)
                )
            ''')
            
            # Daily insights table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS daily_insights (
                    date TEXT PRIMARY KEY,
                    total_papers INTEGER,
                    top_domains TEXT,
                    avg_innovation_score REAL,
                    papers_with_github INTEGER,
                    total_github_stars INTEGER,
                    total_upvotes INTEGER,
                    top_institutions TEXT,
                    insights_data TEXT,
                    created_at TEXT
                )
            ''')
            
            # Create indexes
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_papers_date ON papers(scraped_date)')
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_papers_upvotes ON papers(upvotes)')
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_clusters_date ON clusters(date)')
            
            self.conn.commit()
            logger.info(f"Database initialized at {self.db_path}")
            
        except sqlite3.Error as e:
            logger.error(f"Database initialization error: {str(e)}")
            raise
    
    def save_paper(self, paper: Dict, scraped_date: str = None):
        """Save a single paper to database"""
        if scraped_date is None:
            scraped_date = datetime.now().strftime("%Y-%m-%d")
        
        try:
            cursor = self.conn.cursor()
            
            # Prepare data
            data = {
                'id': paper.get('id'),
                'title': paper.get('title'),
                'abstract': paper.get('abstract'),
                'ai_summary': paper.get('ai_summary'),
                'authors': json.dumps(paper.get('authors', [])),
                'institutions': json.dumps(paper.get('institutions', [])),
                'published_date': paper.get('published_date'),
                'submitted_by': paper.get('submitted_by'),
                'upvotes': paper.get('upvotes', 0),
                'github_url': paper.get('github_url'),
                'github_stars': paper.get('github_stars', 0),
                'arxiv_url': paper.get('arxiv_url'),
                'pdf_url': paper.get('pdf_url'),
                'hf_url': paper.get('hf_url'),
                'badges': json.dumps(paper.get('badges', [])),
                'models_citing': paper.get('models_citing', 0),
                'datasets_citing': paper.get('datasets_citing', 0),
                'spaces_citing': paper.get('spaces_citing', 0),
                'collections': json.dumps(paper.get('collections', [])),
                'comments': json.dumps(paper.get('comments', [])),
                'scraped_date': scraped_date,
                'scraped_at': paper.get('scraped_at', datetime.now().isoformat()),
                'analysis': json.dumps(paper.get('analysis', {})),
                'cluster_id': paper.get('cluster_id')
            }
            
            # Insert or replace
            cursor.execute('''
                INSERT OR REPLACE INTO papers 
                (id, title, abstract, ai_summary, authors, institutions, published_date,
                 submitted_by, upvotes, github_url, github_stars, arxiv_url, pdf_url, hf_url,
                 badges, models_citing, datasets_citing, spaces_citing, collections, comments,
                 scraped_date, scraped_at, analysis, cluster_id)
                VALUES 
                (:id, :title, :abstract, :ai_summary, :authors, :institutions, :published_date,
                 :submitted_by, :upvotes, :github_url, :github_stars, :arxiv_url, :pdf_url, :hf_url,
                 :badges, :models_citing, :datasets_citing, :spaces_citing, :collections, :comments,
                 :scraped_date, :scraped_at, :analysis, :cluster_id)
            ''', data)
            
            self.conn.commit()
            
        except sqlite3.Error as e:
            logger.error(f"Error saving paper {paper.get('id')}: {str(e)}")
            raise
    
    def save_papers_batch(self, papers: List[Dict], scraped_date: str = None):
        """Save multiple papers in a batch"""
        for paper in papers:
            self.save_paper(paper, scraped_date)
        logger.info(f"Saved {len(papers)} papers to database")
    
    def save_clusters(self, clusters, date: str):
        """
        Save cluster information
        With composite primary key (date, id), same cluster IDs can exist for different dates
        """
        try:
            cursor = self.conn.cursor()
            
            # DELETE existing clusters for this date first
            cursor.execute('DELETE FROM clusters WHERE date = ?', (date,))
            logger.info(f"Deleted existing clusters for {date}")
            
            # Convert dict to list if needed
            if isinstance(clusters, dict):
                cluster_list = []
                for cluster_id, cluster_data in clusters.items():
                    cluster_dict = {'id': cluster_id}
                    cluster_dict.update(cluster_data)
                    cluster_list.append(cluster_dict)
            else:
                cluster_list = clusters
            
            # INSERT new clusters (id is now just an integer)
            for cluster in cluster_list:
                data = {
                    'id': cluster['id'],  # Just use the integer ID
                    'date': date,
                    'cluster_name': cluster.get('cluster_name', ''),
                    'theme': cluster.get('theme', ''),
                    'key_topics': json.dumps(cluster.get('key_topics', [])),
                    'paper_count': cluster.get('paper_count', 0),
                    'paper_ids': json.dumps(cluster.get('paper_ids', [])),
                    'created_at': datetime.now().isoformat()
                }
                
                cursor.execute('''
                    INSERT OR REPLACE INTO clusters 
                    (id, date, cluster_name, theme, key_topics, paper_count, paper_ids, created_at)
                    VALUES 
                    (:id, :date, :cluster_name, :theme, :key_topics, :paper_count, :paper_ids, :created_at)
                ''', data)
            
            self.conn.commit()
            logger.info(f"Saved {len(cluster_list)} clusters to database")
            
        except sqlite3.Error as e:
            logger.error(f"Error saving clusters: {str(e)}")
            raise
    
    def save_insights(self, insights: Dict, date: str):
        """Save daily insights"""
        try:
            cursor = self.conn.cursor()
            
            data = {
                'date': date,
                'total_papers': insights.get('total_papers', 0),
                'top_domains': json.dumps(insights.get('top_domains', [])),
                'avg_innovation_score': insights.get('avg_innovation_score', 0),
                'papers_with_github': insights.get('papers_with_github', 0),
                'total_github_stars': insights.get('total_github_stars', 0),
                'total_upvotes': insights.get('total_upvotes', 0),
                'top_institutions': json.dumps(insights.get('top_institutions', [])),
                'insights_data': json.dumps(insights),
                'created_at': datetime.now().isoformat()
            }
            
            cursor.execute('''
                INSERT OR REPLACE INTO daily_insights 
                (date, total_papers, top_domains, avg_innovation_score, papers_with_github,
                 total_github_stars, total_upvotes, top_institutions, insights_data, created_at)
                VALUES 
                (:date, :total_papers, :top_domains, :avg_innovation_score, :papers_with_github,
                 :total_github_stars, :total_upvotes, :top_institutions, :insights_data, :created_at)
            ''', data)
            
            self.conn.commit()
            logger.info(f"Saved insights for {date}")
            
        except sqlite3.Error as e:
            logger.error(f"Error saving insights: {str(e)}")
            raise
    
    def get_papers_by_date(self, date: str) -> List[Dict]:
        """Retrieve all papers for a specific date"""
        try:
            cursor = self.conn.cursor()
            cursor.execute('SELECT * FROM papers WHERE scraped_date = ?', (date,))
            rows = cursor.fetchall()
            
            papers = []
            for row in rows:
                paper = dict(row)
                # Parse JSON fields
                paper['authors'] = json.loads(paper['authors']) if paper['authors'] else []
                paper['institutions'] = json.loads(paper['institutions']) if paper['institutions'] else []
                paper['badges'] = json.loads(paper['badges']) if paper['badges'] else []
                paper['collections'] = json.loads(paper['collections']) if paper['collections'] else []
                paper['comments'] = json.loads(paper['comments']) if paper['comments'] else []
                paper['analysis'] = json.loads(paper['analysis']) if paper['analysis'] else {}
                papers.append(paper)
            
            logger.info(f"Retrieved {len(papers)} papers for {date}")
            return papers
            
        except sqlite3.Error as e:
            logger.error(f"Error retrieving papers for {date}: {str(e)}")
            return []
    
    def get_papers_date_range(self, start_date: str, end_date: str) -> List[Dict]:
        """Retrieve papers for a date range"""
        try:
            cursor = self.conn.cursor()
            cursor.execute('''
                SELECT * FROM papers 
                WHERE scraped_date BETWEEN ? AND ?
                ORDER BY scraped_date DESC, upvotes DESC
            ''', (start_date, end_date))
            
            rows = cursor.fetchall()
            
            papers = []
            for row in rows:
                paper = dict(row)
                # Parse JSON fields
                paper['authors'] = json.loads(paper['authors']) if paper['authors'] else []
                paper['institutions'] = json.loads(paper['institutions']) if paper['institutions'] else []
                paper['analysis'] = json.loads(paper['analysis']) if paper['analysis'] else {}
                papers.append(paper)
            
            logger.info(f"Retrieved {len(papers)} papers from {start_date} to {end_date}")
            return papers
            
        except sqlite3.Error as e:
            logger.error(f"Error retrieving papers for date range: {str(e)}")
            return []
    
    def get_top_papers(self, limit: int = 10, date: str = None) -> List[Dict]:
        """Get top papers by upvotes"""
        try:
            cursor = self.conn.cursor()
            
            if date:
                cursor.execute('''
                    SELECT * FROM papers 
                    WHERE scraped_date = ?
                    ORDER BY upvotes DESC
                    LIMIT ?
                ''', (date, limit))
            else:
                cursor.execute('''
                    SELECT * FROM papers 
                    ORDER BY upvotes DESC
                    LIMIT ?
                ''', (limit,))
            
            rows = cursor.fetchall()
            return [dict(row) for row in rows]
            
        except sqlite3.Error as e:
            logger.error(f"Error getting top papers: {str(e)}")
            return []
    
    def get_insights_by_date(self, date: str) -> Optional[Dict]:
        """Get insights for a specific date"""
        try:
            cursor = self.conn.cursor()
            cursor.execute('SELECT * FROM daily_insights WHERE date = ?', (date,))
            row = cursor.fetchone()
            
            if row:
                insights = dict(row)
                insights['top_domains'] = json.loads(insights['top_domains'])
                insights['top_institutions'] = json.loads(insights['top_institutions'])
                insights['insights_data'] = json.loads(insights['insights_data'])
                return insights
            
            return None
            
        except sqlite3.Error as e:
            logger.error(f"Error retrieving insights for {date}: {str(e)}")
            return None
    
    def close(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()
            logger.info("Database connection closed")


if __name__ == "__main__":
    # Test database
    db = PapersDatabase()
    
    # Test saving a paper
    test_paper = {
        'id': '2512.20557',
        'title': 'Test Paper',
        'abstract': 'This is a test',
        'upvotes': 10,
        'institutions': ['MIT']
    }
    
    db.save_paper(test_paper, '2025-12-25')
    
    # Test retrieving
    papers = db.get_papers_by_date('2025-12-25')
    print(f"Retrieved {len(papers)} papers")
    
    db.close()