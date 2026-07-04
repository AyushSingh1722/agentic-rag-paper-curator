"""
Configuration file for HuggingFace Papers Analyzer
Updated with hybrid analyzer settings
"""

import os
from pathlib import Path
from typing import Dict
from dotenv import load_dotenv

# Load environment variables from custom path
ENV_PATH = os.path.join(os.path.expanduser("~"), "projects", ".env")

if os.path.exists(ENV_PATH):
    load_dotenv(ENV_PATH)
    print(f"✓ Loaded environment from: {ENV_PATH}")
else:
    load_dotenv()
    print("✓ Loaded environment from local .env file")


class Config:
    """Main configuration class for HuggingFace Papers Analyzer"""
    
    # ============================================================================
    # SCRAPING SETTINGS (Hybrid Scraper)
    # ============================================================================
    
    # Comment scraping mode
    SCRAPE_COMMENTS = False  # False = fast (~2s), True = detailed (~40-60s)
    SCRAPE_RATE_LIMIT = 1.0
    MAX_PAPERS = None  # None = all papers
    
    # Scraping configuration
    HUGGINGFACE_BASE_URL = "https://huggingface.co"
    DAILY_PAPERS_URL_TEMPLATE = "https://huggingface.co/papers/date/{date}"
    REQUEST_TIMEOUT = 30
    MAX_RETRIES = 3
    RETRY_DELAY = 2
    USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    
    # ============================================================================
    # ANALYSIS SETTINGS (NEW - Hybrid Approach)
    # ============================================================================
    
    # Analysis mode:
    # - "abstract": Fast, analyze abstracts only (~$1/month for 210 papers)
    # - "full_pdf": Slow, analyze full PDFs for all papers (~$21-63/month)
    # - "smart": Hybrid - full PDF only for high-value papers (~$5-10/month)
    ANALYSIS_MODE = "smart"  # Recommended: "smart"
    
    # Threshold for full PDF analysis in smart mode
    # Papers with upvotes >= this value get full PDF analysis
    FULL_PDF_THRESHOLD = 20
    
    # Maximum pages to extract from PDF (to avoid references section)
    MAX_PDF_PAGES = 10
    
    # Which analyses to run
    RUN_CLUSTERING = True
    RUN_LLM_ANALYSIS = True
    
    # Clustering settings
    NUM_CLUSTERS = 5
    CLUSTERING_METHOD = "llm"  # Options: "llm" (recommended), "kmeans" (legacy)
    CLUSTERING_MIN_SAMPLES = 3
    
    # ============================================================================
    # AZURE OPENAI SETTINGS
    # ============================================================================
    
    AZURE_OPENAI_CONFIG = {
        "endpoint": os.getenv("AZURE_OPENAI_ENDPOINT_SPARE", ""),
        "api_key": os.getenv("AZURE_OPENAI_API_KEY_SPARE", ""),
        "api_version": os.getenv("AZURE_OPENAI_API_VERSION", "2024-10-21"),
        "deployment_name": os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-4o"),
        "temperature": 0.7
    }
    
    # Individual attributes (backward compatibility)
    AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT_SPARE")
    AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY_SPARE")
    AZURE_OPENAI_API_VERSION = "2024-10-21"
    AZURE_OPENAI_DEPLOYMENT = "gpt-4o"
    
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
    
    # Model settings
    TEMPERATURE = 0.7
    MAX_TOKENS = 4000
    LLM_TIMEOUT = 120
    EMBEDDING_MODEL = "text-embedding-3-small"
    
    # ============================================================================
    # REPORT SETTINGS
    # ============================================================================
    
    GENERATE_EXECUTIVE_SUMMARY = True
    GENERATE_TOP_PAPERS = True
    GENERATE_CLUSTER_REPORT = True
    GENERATE_INSTITUTION_SPOTLIGHT = True
    GENERATE_TREND_ANALYSIS = True
    GENERATE_TECHNICAL_DEEP_DIVE = True
    
    TOP_N_PAPERS = 10
    TOP_N_INSTITUTIONS = 5
    REPORT_FORMATS = ["markdown", "json", "html"]
    
    # ============================================================================
    # FILE PATHS
    # ============================================================================
    
    BASE_DIR = Path(__file__).parent
    DATA_DIR = BASE_DIR / "data"
    OUTPUT_DIR = DATA_DIR / "outputs"
    
    INPUT_DIR = DATA_DIR / "input"
    ANALYZED_DIR = DATA_DIR / "analyzed"
    REPORTS_DIR = DATA_DIR / "reports"
    DB_DIR = DATA_DIR / "db"
    
    DB_PATH = DB_DIR / "papers.db"
    DATABASE_PATH = DB_PATH
    
    # ============================================================================
    # CACHING (NEW - Important for hybrid approach)
    # ============================================================================
    
    USE_CACHE = True  # Cache LLM responses to avoid re-processing
    CACHE_DIR = DATA_DIR / "cache"
    
    # ============================================================================
    # LOGGING
    # ============================================================================
    
    LOG_LEVEL = "INFO"
    LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    
    # ============================================================================
    # PERFORMANCE
    # ============================================================================
    
    BATCH_SIZE = 10
    
    # ============================================================================
    # FEATURE FLAGS
    # ============================================================================
    
    ENABLE_GITHUB_STATS = True
    ENABLE_EMBEDDINGS = True
    ENABLE_KEYWORD_EXTRACTION = True
    
    # ============================================================================
    # INSTITUTION LISTS
    # ============================================================================
    
    TOP_UNIVERSITIES = [
        "MIT", "Stanford", "Berkeley", "CMU", "Oxford", "Cambridge",
        "Harvard", "Princeton", "Yale", "Caltech", "ETH", "Toronto",
        "University of Washington", "University of California", "NYU",
        "Georgia Tech", "University of Michigan", "Cornell", "Columbia",
        "University of Hong Kong", "Tsinghua", "Peking University",
        "UC Berkeley", "The University of Sydney", "University of Sydney"
    ]
    
    TECH_COMPANIES = [
        "Google", "DeepMind", "Meta", "OpenAI", "Anthropic", "Microsoft",
        "Apple", "Amazon", "NVIDIA", "Tesla", "Huawei", "ByteDance",
        "Tencent", "Alibaba", "Baidu", "Samsung", "IBM", "Intel"
    ]
    
    RESEARCH_LABS = [
        "DeepMind", "OpenAI", "Anthropic", "Google Research", "Meta AI",
        "Microsoft Research", "IBM Research", "Allen Institute",
        "FAIR", "Google Brain", "AI2"
    ]
    
    # ============================================================================
    # CLASS METHODS
    # ============================================================================
    
    @classmethod
    def create_directories(cls):
        """Create necessary directories"""
        directories = [
            cls.DATA_DIR, cls.INPUT_DIR, cls.OUTPUT_DIR,
            cls.ANALYZED_DIR, cls.REPORTS_DIR, cls.DB_DIR,
            cls.CACHE_DIR, cls.CACHE_DIR / "pdfs", cls.CACHE_DIR / "analyses"
        ]
        for directory in directories:
            Path(directory).mkdir(parents=True, exist_ok=True)
    
    @classmethod
    def get_azure_config(cls) -> Dict[str, str]:
        """Get Azure OpenAI configuration"""
        return cls.AZURE_OPENAI_CONFIG.copy()
    
    @classmethod
    def verify_config(cls):
        """Verify configuration"""
        config = cls.get_azure_config()
        
        if not config["endpoint"] or not config["api_key"]:
            raise ValueError(
                "Missing Azure OpenAI credentials! "
                f"Please set them in: {ENV_PATH}"
            )
        
        print("✓ Azure OpenAI configuration verified")
        return True
    
    @classmethod
    def print_config_summary(cls):
        """Print configuration summary"""
        print("\n" + "="*80)
        print("CONFIGURATION SUMMARY")
        print("="*80)
        
        print(f"\nScraping:")
        print(f"  Mode: {'Detailed (with comments)' if cls.SCRAPE_COMMENTS else 'Fast (no comments)'}")
        print(f"  Max Papers: {cls.MAX_PAPERS or 'All'}")
        
        print(f"\nAnalysis Mode: {cls.ANALYSIS_MODE.upper()}")
        if cls.ANALYSIS_MODE == "smart":
            print(f"  Full PDF Threshold: {cls.FULL_PDF_THRESHOLD} upvotes")
            print(f"  Papers ≥{cls.FULL_PDF_THRESHOLD} upvotes → Full PDF analysis")
            print(f"  Papers <{cls.FULL_PDF_THRESHOLD} upvotes → Abstract only")
        elif cls.ANALYSIS_MODE == "full_pdf":
            print(f"  All papers → Full PDF analysis (expensive!)")
        else:
            print(f"  All papers → Abstract only (fast & cheap)")
        
        print(f"\nLLM Analysis: {'✅ Enabled' if cls.RUN_LLM_ANALYSIS else '❌ Disabled'}")
        print(f"Clustering: {'✅ Enabled' if cls.RUN_CLUSTERING else '❌ Disabled'} ({cls.NUM_CLUSTERS} clusters)")
        print(f"Caching: {'✅ Enabled' if cls.USE_CACHE else '❌ Disabled'}")
        
        print(f"\nExpected Performance:")
        if cls.ANALYSIS_MODE == "smart":
            print(f"  Cost: ~$5-10/month (210 papers)")
            print(f"  Time: ~30-40s for 7 papers")
        elif cls.ANALYSIS_MODE == "full_pdf":
            print(f"  Cost: ~$21-63/month (210 papers)")
            print(f"  Time: ~60-90s for 7 papers")
        else:
            print(f"  Cost: ~$1/month (210 papers)")
            print(f"  Time: ~24s for 7 papers")
        
        print("="*80 + "\n")


# Backward compatibility
SCRAPE_COMMENTS = Config.SCRAPE_COMMENTS
SCRAPE_RATE_LIMIT = Config.SCRAPE_RATE_LIMIT
MAX_PAPERS = Config.MAX_PAPERS
AZURE_OPENAI_ENDPOINT = Config.AZURE_OPENAI_ENDPOINT
AZURE_OPENAI_API_KEY = Config.AZURE_OPENAI_API_KEY
AZURE_OPENAI_API_VERSION = Config.AZURE_OPENAI_API_VERSION
AZURE_OPENAI_DEPLOYMENT = Config.AZURE_OPENAI_DEPLOYMENT
TEMPERATURE = Config.TEMPERATURE
MAX_TOKENS = Config.MAX_TOKENS
RUN_CLUSTERING = Config.RUN_CLUSTERING
RUN_LLM_ANALYSIS = Config.RUN_LLM_ANALYSIS
NUM_CLUSTERS = Config.NUM_CLUSTERS
CLUSTERING_METHOD = Config.CLUSTERING_METHOD

# Create directories on import
Config.create_directories()

if __name__ == "__main__":
    Config.print_config_summary()