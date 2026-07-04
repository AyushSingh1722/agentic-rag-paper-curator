"""
Utility functions for HuggingFace Papers Analyzer
"""
import json
import re
import time
import logging
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional
from functools import wraps

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def clean_text(text: str) -> str:
    """Clean text by removing extra whitespace and newlines"""
    if not text:
        return ""
    # Replace newlines with spaces
    text = text.replace('\n', ' ')
    # Remove any resulting multiple spaces
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def extract_arxiv_id(url_or_id: str) -> Optional[str]:
    """Extract arXiv ID from URL or return as-is if already an ID"""
    if not url_or_id:
        return None
    
    # Check if it's already an arXiv ID (format: YYMM.NNNNN)
    arxiv_id_pattern = r'\d{4}\.\d{4,5}'
    match = re.search(arxiv_id_pattern, url_or_id)
    if match:
        return match.group(0)
    
    return None


def parse_github_url(url: str) -> Optional[Dict[str, str]]:
    """Parse GitHub URL to extract owner and repo"""
    if not url:
        return None
    
    pattern = r'github\.com/([^/]+)/([^/]+)'
    match = re.search(pattern, url)
    
    if match:
        return {
            'owner': match.group(1),
            'repo': match.group(2).replace('.git', '')
        }
    
    return None


def retry_on_failure(max_retries: int = 3, delay: int = 2):
    """Decorator for retrying functions on failure"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_retries - 1:
                        logger.error(f"Failed after {max_retries} attempts: {str(e)}")
                        raise
                    logger.warning(f"Attempt {attempt + 1} failed: {str(e)}. Retrying in {delay}s...")
                    time.sleep(delay)
            return None
        return wrapper
    return decorator


def save_json(data: Any, filepath: str, indent: int = 2):
    """Save data to JSON file"""
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=indent, ensure_ascii=False)
        logger.info(f"Saved JSON to {filepath}")
        return True
    except Exception as e:
        logger.error(f"Error saving JSON to {filepath}: {str(e)}")
        return False


def load_json(filepath: str) -> Optional[Any]:
    """Load data from JSON file"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        logger.info(f"Loaded JSON from {filepath}")
        return data
    except FileNotFoundError:
        logger.warning(f"File not found: {filepath}")
        return None
    except Exception as e:
        logger.error(f"Error loading JSON from {filepath}: {str(e)}")
        return None


def get_date_string(date: Optional[datetime] = None, format: str = "%Y-%m-%d") -> str:
    """Get formatted date string"""
    if date is None:
        date = datetime.now()
    return date.strftime(format)


def get_date_range(days_back: int = 7) -> List[str]:
    """Get list of dates for the past N days"""
    dates = []
    for i in range(days_back):
        date = datetime.now() - timedelta(days=i)
        dates.append(get_date_string(date))
    return dates


def extract_numbers_from_text(text: str) -> Optional[int]:
    """Extract first number from text"""
    if not text:
        return None
    
    match = re.search(r'\d+', text)
    if match:
        return int(match.group(0))
    
    return None


def categorize_institution(institution: str, config) -> str:
    """Categorize institution as university, company, or research lab"""
    institution_lower = institution.lower()
    
    # Check research labs first (they might contain company names)
    for lab in config.RESEARCH_LABS:
        if lab.lower() in institution_lower:
            return "research_lab"
    
    # Check companies
    for company in config.TECH_COMPANIES:
        if company.lower() in institution_lower:
            return "company"
    
    # Check universities
    for university in config.TOP_UNIVERSITIES:
        if university.lower() in institution_lower:
            return "university"
    
    # Default: check for common university keywords
    university_keywords = ["university", "institute", "college", "school"]
    for keyword in university_keywords:
        if keyword in institution_lower:
            return "university"
    
    return "other"


def format_large_number(num: int) -> str:
    """Format large numbers (e.g., 1234 -> 1.2K)"""
    if num < 1000:
        return str(num)
    elif num < 1000000:
        return f"{num/1000:.1f}K"
    else:
        return f"{num/1000000:.1f}M"


def truncate_text(text: str, max_length: int = 200, suffix: str = "...") -> str:
    """Truncate text to max length"""
    if len(text) <= max_length:
        return text
    return text[:max_length - len(suffix)] + suffix


def extract_keywords_simple(text: str, top_n: int = 10) -> List[str]:
    """Simple keyword extraction using word frequency"""
    # Remove common words
    stop_words = {
        'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
        'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were', 'be',
        'been', 'being', 'have', 'has', 'had', 'do', 'does', 'did', 'will',
        'would', 'should', 'could', 'may', 'might', 'can', 'this', 'that',
        'these', 'those', 'we', 'our', 'use', 'using', 'used'
    }
    
    # Tokenize and clean
    words = re.findall(r'\b[a-z]{3,}\b', text.lower())
    words = [w for w in words if w not in stop_words]
    
    # Count frequency
    word_freq = {}
    for word in words:
        word_freq[word] = word_freq.get(word, 0) + 1
    
    # Sort by frequency and return top N
    sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
    return [word for word, freq in sorted_words[:top_n]]


def merge_dicts(*dicts: Dict) -> Dict:
    """Merge multiple dictionaries"""
    result = {}
    for d in dicts:
        if d:
            result.update(d)
    return result


class Timer:
    """Context manager for timing code execution"""
    def __init__(self, name: str = "Operation"):
        self.name = name
        self.start_time = None
    
    def __enter__(self):
        self.start_time = time.time()
        logger.info(f"Starting: {self.name}")
        return self
    
    def __exit__(self, *args):
        elapsed = time.time() - self.start_time
        logger.info(f"Completed: {self.name} in {elapsed:.2f}s")


def validate_paper_data(paper: Dict) -> bool:
    """Validate that paper data has required fields"""
    required_fields = ['id', 'title', 'abstract']
    return all(field in paper and paper[field] for field in required_fields)


def sanitize_filename(filename: str) -> str:
    """Sanitize filename by removing invalid characters"""
    # Remove invalid characters
    filename = re.sub(r'[<>:"/\\|?*]', '', filename)
    # Replace spaces with underscores
    filename = filename.replace(' ', '_')
    # Limit length
    if len(filename) > 200:
        filename = filename[:200]
    return filename