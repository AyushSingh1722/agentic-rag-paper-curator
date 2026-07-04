"""
Enhanced LLM Analyzer with Hybrid Approach
- Smart PDF analysis (full PDF for top papers, abstract for others)
- Detailed research-grade analysis structure
- Enhanced clustering with LLM validation
- Caching support to avoid re-processing
"""
import logging
import time
import hashlib
import pickle
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import json
import re
import requests
from langchain_openai import AzureChatOpenAI
import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics.pairwise import cosine_similarity

from config import Config
from utils import clean_text, Timer

logger = logging.getLogger(__name__)

# Try to import PDF libraries
try:
    import fitz  # PyMuPDF
    PDF_SUPPORT = True
except ImportError:
    try:
        from pypdf import PdfReader
        PDF_SUPPORT = True
    except ImportError:
        PDF_SUPPORT = False
        logger.warning("No PDF library found. Install PyMuPDF (fitz) or pypdf for PDF support: pip install PyMuPDF")


class PDFParser:
    """Handle PDF downloading and text extraction"""
    
    def __init__(self, cache_dir: Path = None):
        self.cache_dir = cache_dir or Path("data/cache/pdfs")
        self.cache_dir.mkdir(parents=True, exist_ok=True)
    
    def download_pdf(self, arxiv_id: str) -> Optional[Path]:
        """Download PDF from arXiv"""
        try:
            url = f"https://arxiv.org/pdf/{arxiv_id}.pdf"
            cache_file = self.cache_dir / f"{arxiv_id}.pdf"
            
            # Check cache
            if cache_file.exists():
                logger.debug(f"Using cached PDF for {arxiv_id}")
                return cache_file
            
            # Download
            logger.info(f"Downloading PDF for {arxiv_id}")
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            
            # Save to cache
            with open(cache_file, 'wb') as f:
                f.write(response.content)
            
            return cache_file
            
        except Exception as e:
            logger.error(f"Failed to download PDF {arxiv_id}: {e}")
            return None
    
    def extract_text_from_pdf(self, pdf_path: Path, max_pages: int = 10) -> Optional[str]:
        """Extract text from PDF, stopping at references or max_pages"""
        if not PDF_SUPPORT:
            logger.error("PDF support not available")
            return None
        
        try:
            # Try PyMuPDF first (better quality)
            try:
                import fitz
                return self._extract_with_pymupdf(pdf_path, max_pages)
            except ImportError:
                # Fall back to pypdf
                from pypdf import PdfReader
                return self._extract_with_pypdf(pdf_path, max_pages)
                
        except Exception as e:
            logger.error(f"Failed to extract text from {pdf_path}: {e}")
            return None
    
    def _extract_with_pymupdf(self, pdf_path: Path, max_pages: int) -> str:
        """Extract text using PyMuPDF (fitz)"""
        import fitz
        doc = fitz.open(pdf_path)
        
        text_parts = []
        for page_num in range(min(len(doc), max_pages)):
            page = doc[page_num]
            text = page.get_text()
            
            # Check if we've hit the references section
            if self._is_references_section(text):
                logger.info(f"Stopped at references section on page {page_num + 1}")
                break
            
            text_parts.append(text)
        
        doc.close()
        return "\n\n".join(text_parts)
    
    def _extract_with_pypdf(self, pdf_path: Path, max_pages: int) -> str:
        """Extract text using pypdf"""
        from pypdf import PdfReader
        reader = PdfReader(pdf_path)
        
        text_parts = []
        for page_num in range(min(len(reader.pages), max_pages)):
            page = reader.pages[page_num]
            text = page.extract_text()
            
            # Check if we've hit the references section
            if self._is_references_section(text):
                logger.info(f"Stopped at references section on page {page_num + 1}")
                break
            
            text_parts.append(text)
        
        return "\n\n".join(text_parts)
    
    def _is_references_section(self, text: str) -> bool:
        """Check if text contains start of references section"""
        # Common reference section headers
        ref_headers = [
            r'\bReferences\b',
            r'\bBibliography\b',
            r'\bREFERENCES\b',
            r'\bBIBLIOGRAPHY\b'
        ]
        
        for pattern in ref_headers:
            if re.search(pattern, text[:500]):  # Check first 500 chars of page
                return True
        return False


class AnalysisCache:
    """Cache for expensive LLM analyses"""
    
    def __init__(self, cache_dir: Path = None):
        self.cache_dir = cache_dir or Path("data/cache/analyses")
        self.cache_dir.mkdir(parents=True, exist_ok=True)
    
    def get_cache_key(self, paper_id: str, analysis_type: str) -> str:
        """Generate cache key"""
        return hashlib.md5(f"{paper_id}_{analysis_type}".encode()).hexdigest()
    
    def get(self, paper_id: str, analysis_type: str = "full") -> Optional[Dict]:
        """Retrieve cached analysis"""
        cache_key = self.get_cache_key(paper_id, analysis_type)
        cache_file = self.cache_dir / f"{cache_key}.pkl"
        
        if cache_file.exists():
            try:
                with open(cache_file, 'rb') as f:
                    return pickle.load(f)
            except Exception as e:
                logger.warning(f"Failed to load cache: {e}")
        
        return None
    
    def set(self, paper_id: str, analysis: Dict, analysis_type: str = "full"):
        """Cache analysis"""
        cache_key = self.get_cache_key(paper_id, analysis_type)
        cache_file = self.cache_dir / f"{cache_key}.pkl"
        
        try:
            with open(cache_file, 'wb') as f:
                pickle.dump(analysis, f)
        except Exception as e:
            logger.warning(f"Failed to save cache: {e}")


class PaperAnalyzer:
    """Enhanced analyzer with hybrid approach"""
    
    def __init__(self, config: Config = Config):
        self.config = config
        
        # Initialize LLM
        azure_config = config.get_azure_config()
        self.llm = AzureChatOpenAI(
            temperature=azure_config.get("temperature", 0.7),
            azure_endpoint=azure_config["endpoint"],
            api_version=azure_config["api_version"],
            api_key=azure_config["api_key"],
            deployment_name=azure_config["deployment_name"],
            request_timeout=config.LLM_TIMEOUT,
            max_tokens=config.MAX_TOKENS
        )
        
        # Initialize PDF parser and cache
        self.pdf_parser = PDFParser() if PDF_SUPPORT else None
        self.cache = AnalysisCache()
        
        logger.info("LLM Analyzer initialized successfully")
        if not PDF_SUPPORT:
            logger.warning("PDF support disabled - install PyMuPDF for full PDF analysis")
    
    def should_analyze_full_pdf(self, paper: Dict) -> bool:
        """Determine if paper should get full PDF analysis"""
        # Get config setting
        mode = getattr(self.config, 'ANALYSIS_MODE', 'abstract')
        
        if mode == 'abstract':
            return False
        elif mode == 'full_pdf':
            return True
        elif mode == 'smart':
            # Smart mode: full PDF for high-upvote papers
            threshold = getattr(self.config, 'FULL_PDF_THRESHOLD', 20)
            upvotes = paper.get('upvotes', 0)
            return upvotes >= threshold
        
        return False
    
    def analyze_single_paper(self, paper: Dict) -> Dict:
        """
        Analyze a single paper with hybrid approach
        
        Args:
            paper: Paper dictionary with at least 'title' and 'abstract'
        
        Returns:
            Detailed analysis dictionary
        """
        paper_id = paper.get('id', '')
        title = paper.get('title', '')
        abstract = paper.get('abstract', '')
        
        if not title or not abstract:
            logger.warning(f"Missing title or abstract for paper {paper_id}")
            return {}
        
        # Determine analysis depth
        use_full_pdf = self.should_analyze_full_pdf(paper)
        analysis_type = "full_pdf" if use_full_pdf else "abstract"
        
        # Check cache
        if self.config.USE_CACHE:
            cached = self.cache.get(paper_id, analysis_type)
            if cached:
                logger.info(f"Using cached analysis for {paper_id} ({analysis_type})")
                return cached
        
        # Get paper content
        if use_full_pdf and self.pdf_parser:
            logger.info(f"Performing FULL PDF analysis for {paper_id} (upvotes: {paper.get('upvotes', 0)})")
            content = self._get_pdf_content(paper)
            if not content:
                logger.warning(f"Failed to get PDF, falling back to abstract for {paper_id}")
                content = abstract
                analysis_type = "abstract"
        else:
            logger.info(f"Performing ABSTRACT analysis for {paper_id}")
            content = abstract
        
        # Perform analysis
        analysis = self._analyze_with_detailed_schema(title, content, analysis_type)
        
        # Cache result
        if self.config.USE_CACHE and analysis:
            self.cache.set(paper_id, analysis, analysis_type)
        
        return analysis
    
    def _get_pdf_content(self, paper: Dict) -> Optional[str]:
        """Download and extract PDF content"""
        if not self.pdf_parser:
            return None
        
        arxiv_id = paper.get('arxiv_id') or paper.get('id')
        if not arxiv_id:
            return None
        
        # Download PDF
        pdf_path = self.pdf_parser.download_pdf(arxiv_id)
        if not pdf_path:
            return None
        
        # Extract text
        max_pages = getattr(self.config, 'MAX_PDF_PAGES', 10)
        text = self.pdf_parser.extract_text_from_pdf(pdf_path, max_pages)
        
        return text
    
    def _analyze_with_detailed_schema(self, title: str, content: str, 
                                     analysis_type: str = "abstract") -> Dict:
        """Analyze paper with detailed research-grade schema"""
        
        # Adjust prompt based on content type
        if analysis_type == "full_pdf":
            content_desc = "full paper content (up to 10 pages or before references)"
        else:
            content_desc = "abstract"
        
        prompt = f"""You are an Expert AI Research Scientist. Analyze this paper based on the {content_desc} provided.

**Paper Title:**
{title}

**Content:**
{content[:8000]}  

**Instructions:**
Provide a comprehensive analysis following this structure. Be SPECIFIC - mention exact metrics, datasets, baselines, and terminology. If information is not explicitly stated, write "Not mentioned" rather than guessing.

Return ONLY valid JSON with this exact structure:

{{
  "motivation": "Why is this work important? What problem does it address?",
  "problem_formulation": "What is the exact problem statement? What challenges are encountered?",
  "methodology": "How does the paper address the problem? Be specific about the approach.",
  "results": {{
    "key_findings": ["Finding 1", "Finding 2", "Finding 3"],
    "metrics": {{"accuracy": "95.2%", "F1": "0.89"}},  // Exact metrics mentioned
    "datasets": ["Dataset1", "Dataset2"],  // Exact dataset names
    "baselines": ["Model1", "Model2"]  // Models compared against
  }},
  "ablations": "What worked, what didn't, and why? Or 'Not mentioned' if no ablations.",
  "related_work": "How does this improve on previous work? Mention specific prior papers/methods.",
  "training_approach": "supervised/unsupervised/zero-shot/few-shot/self-supervised/etc.",
  "limitations": ["Limitation 1", "Limitation 2"],
  "future_work": ["Direction 1", "Direction 2"],
  "simple_explanation": "Explain the core idea in simple terms (2-3 sentences)",
  "example": "Provide a concrete example illustrating the concept (or 'Not applicable')",
  
  // Additional metadata
  "problem_domain": "Main field (e.g., Computer Vision, NLP, RL)",
  "sub_domain": "Specific area (e.g., Video Generation, QA, Robot Control)",
  "innovation_score": 7,  // 1-10, where 1=incremental, 10=breakthrough
  "technical_keywords": ["keyword1", "keyword2", "keyword3"]
}}

Remember: 
- Use exact quotes for metrics (e.g., "achieves 95.2% accuracy on ImageNet")
- List actual dataset names (e.g., "COCO", "ImageNet", "WikiText-103")
- Mention specific baseline models compared (e.g., "GPT-3", "BERT", "ResNet-50")
- If using full PDF, include details from methodology and experiments sections
- Mark uncertainty clearly ("appears to", "likely", "possibly")"""

        try:
            response = self.llm.invoke(prompt)
            response_text = response.content.strip()
            
            # Extract JSON from response
            response_text = re.sub(r'```json\s*|\s*```', '', response_text)
            
            # Parse JSON
            analysis = json.loads(response_text)
            
            # Add metadata
            analysis['analysis_type'] = analysis_type
            analysis['content_length'] = len(content)
            
            logger.info(f"Successfully analyzed paper ({analysis_type})")
            return analysis
            
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse LLM response as JSON: {str(e)}")
            logger.debug(f"Response was: {response_text[:500]}")
            return self._get_fallback_analysis(title, content)
        except Exception as e:
            logger.error(f"Error analyzing paper: {str(e)}")
            return self._get_fallback_analysis(title, content)
    
    def _get_fallback_analysis(self, title: str, content: str) -> Dict:
        """Provide basic fallback analysis if LLM fails"""
        return {
            "motivation": "Analysis failed - could not parse LLM response",
            "problem_formulation": "Not available",
            "methodology": "Not available",
            "results": {
                "key_findings": [],
                "metrics": {},
                "datasets": [],
                "baselines": []
            },
            "ablations": "Not available",
            "related_work": "Not available",
            "training_approach": "Not mentioned",
            "limitations": [],
            "future_work": [],
            "simple_explanation": f"Analysis of: {title}",
            "example": "Not available",
            "problem_domain": "Unknown",
            "sub_domain": "Unknown",
            "innovation_score": 5,
            "technical_keywords": [],
            "analysis_type": "failed"
        }
    
    def analyze_all_papers(self, papers: List[Dict]) -> List[Dict]:
        """
        Analyze all papers with hybrid approach
        
        Args:
            papers: List of paper dictionaries
        
        Returns:
            List of papers with analysis added
        """
        with Timer(f"Analyzing {len(papers)} papers"):
            full_pdf_count = 0
            abstract_count = 0
            
            for i, paper in enumerate(papers, 1):
                logger.info(f"Analyzing paper {i}/{len(papers)}: {paper.get('id')}")
                
                analysis = self.analyze_single_paper(paper)
                paper['analysis'] = analysis
                
                # Track analysis types
                if analysis.get('analysis_type') == 'full_pdf':
                    full_pdf_count += 1
                else:
                    abstract_count += 1
                
                # Rate limiting
                time.sleep(0.5)
            
            logger.info(f"Analysis complete: {full_pdf_count} full PDF, {abstract_count} abstract-only")
        
        return papers
    
    def generate_embeddings(self, texts: List[str]) -> np.ndarray:
        """Generate embeddings for clustering using TF-IDF"""
        from sklearn.feature_extraction.text import TfidfVectorizer
        
        vectorizer = TfidfVectorizer(
            max_features=200, 
            stop_words='english',
            ngram_range=(1, 2),  # Include bigrams
            min_df=1
        )
        embeddings = vectorizer.fit_transform(texts).toarray()
        
        return embeddings
    
    def cluster_papers(self, papers: List[Dict], method: str = "llm", 
                      n_clusters: int = 5) -> Tuple[List[Dict], Dict]:
        """
        Pure LLM-based clustering with semantic understanding
        
        Args:
            papers: List of analyzed papers
            method: Clustering method ("llm" recommended, "kmeans" legacy)
            n_clusters: Target number of clusters (LLM may adjust if natural groupings differ)
        
        Returns:
            Tuple of (papers with cluster_id added, clusters dict)
        """
        if len(papers) < 3:
            logger.warning("Too few papers to cluster")
            for paper in papers:
                paper['cluster_id'] = 0
            return papers, {0: {"id": 0, "cluster_name": "All Papers", "paper_count": len(papers)}}
        
        logger.info(f"Clustering {len(papers)} papers using {method}")
        
        if method == "llm":
            # Use pure LLM clustering (RECOMMENDED)
            return self._cluster_with_llm(papers, n_clusters)
        else:
            # Legacy K-means approach (fallback)
            return self._cluster_with_kmeans(papers, n_clusters)
    
    def _cluster_with_llm(self, papers: List[Dict], target_clusters: int = 5) -> Tuple[List[Dict], Dict]:
        """
        Pure LLM clustering based on semantic understanding
        
        Args:
            papers: List of analyzed papers
            target_clusters: Suggested number of clusters (LLM may adjust)
            
        Returns:
            Tuple of (papers with cluster_id, clusters dict)
        """
        logger.info(f"Using LLM to cluster {len(papers)} papers semantically")
        
        # Create condensed summaries for clustering prompt
        paper_summaries = []
        for i, paper in enumerate(papers):
            analysis = paper.get('analysis', {})
            
            summary = {
                'index': i,
                'id': paper.get('id', ''),
                'title': paper.get('title', ''),
                'problem': analysis.get('problem_formulation', ''),
                'domain': analysis.get('problem_domain', ''),
                'sub_domain': analysis.get('sub_domain', ''),
                'methodology': analysis.get('methodology', '')[:200],  # Limit length
                'keywords': analysis.get('technical_keywords', [])[:10]
            }
            paper_summaries.append(summary)
        
        # Build clustering prompt
        prompt = f"""You are an expert AI Research Scientist. Analyze these {len(papers)} papers and cluster them into meaningful groups based on their research themes, problems they address, and methodologies.

Papers to cluster:
{json.dumps(paper_summaries, indent=2)}

**Instructions:**
1. Group papers that address similar problems or use similar approaches
2. Aim for {target_clusters} clusters, but adjust if natural groupings suggest otherwise
3. Each cluster should represent a coherent research theme
4. Consider problem domain, methodology, and research goals

Return ONLY valid JSON in this format:
{{
  "clusters": [
    {{
      "id": 0,
      "cluster_name": "Short descriptive name (3-5 words)",
      "theme": "What unifies these papers (1-2 sentences)",
      "key_topics": ["topic1", "topic2", "topic3"],
      "paper_indices": [0, 3, 5]  // Indices of papers in this cluster
    }},
    {{
      "id": 1,
      "cluster_name": "Another Cluster",
      "theme": "Different theme",
      "key_topics": ["topic4", "topic5"],
      "paper_indices": [1, 2, 4, 6]
    }}
  ],
  "reasoning": "Brief explanation of clustering logic"
}}

Important:
- Each paper must appear in exactly one cluster
- Use paper indices (0 to {len(papers)-1}) from the list above
- Cluster by semantic similarity, not just keyword matching
"""
        
        try:
            # Single LLM call for clustering
            response = self.llm.invoke(prompt)
            response_text = response.content.strip()
            
            # Parse response
            response_text = re.sub(r'```json\s*|\s*```', '', response_text)
            result = json.loads(response_text)
            
            clusters_data = result.get('clusters', [])
            reasoning = result.get('reasoning', '')
            
            logger.info(f"LLM clustering reasoning: {reasoning}")
            
            # Assign cluster IDs to papers
            for paper in papers:
                paper['cluster_id'] = -1  # Default: unassigned
            
            clusters = {}
            for cluster in clusters_data:
                cluster_id = cluster['id']
                paper_indices = cluster['paper_indices']
                
                # Assign papers to this cluster
                for idx in paper_indices:
                    if 0 <= idx < len(papers):
                        papers[idx]['cluster_id'] = cluster_id
                
                # Build cluster info
                clusters[cluster_id] = {
                    'id': cluster_id,
                    'cluster_name': cluster['cluster_name'],
                    'theme': cluster['theme'],
                    'key_topics': cluster.get('key_topics', []),
                    'paper_count': len(paper_indices),
                    'paper_ids': [papers[idx].get('id') for idx in paper_indices if 0 <= idx < len(papers)]
                }
            
            # Handle any unassigned papers (edge case)
            unassigned = [p for p in papers if p['cluster_id'] == -1]
            if unassigned:
                logger.warning(f"{len(unassigned)} papers were not assigned to clusters")
                # Put them in the largest cluster
                if clusters:
                    largest_cluster_id = max(clusters.keys(), key=lambda k: clusters[k]['paper_count'])
                    for paper in unassigned:
                        paper['cluster_id'] = largest_cluster_id
                    clusters[largest_cluster_id]['paper_count'] += len(unassigned)
            
            logger.info(f"Created {len(clusters)} clusters via LLM")
            return papers, clusters
            
        except Exception as e:
            logger.error(f"LLM clustering failed: {e}")
            logger.info("Falling back to K-means clustering")
            return self._cluster_with_kmeans(papers, target_clusters)
    
    def _cluster_with_kmeans(self, papers: List[Dict], n_clusters: int) -> Tuple[List[Dict], Dict]:
        """
        Legacy K-means clustering (fallback)
        
        Args:
            papers: List of analyzed papers
            n_clusters: Number of clusters
            
        Returns:
            Tuple of (papers with cluster_id, clusters dict)
        """
        # Step 1: Create text representations
        texts = self._create_cluster_texts(papers)
        
        # Step 2: Generate embeddings
        embeddings = self.generate_embeddings(texts)
        
        # Step 3: K-means clustering
        actual_clusters = min(n_clusters, len(papers))
        clusterer = KMeans(n_clusters=actual_clusters, random_state=42)
        cluster_labels = clusterer.fit_predict(embeddings)
        
        # Step 4: Add cluster IDs to papers
        for paper, label in zip(papers, cluster_labels):
            paper['cluster_id'] = int(label)
        
        # Step 5: Generate cluster descriptions with LLM
        clusters = self._describe_clusters_with_llm(papers, cluster_labels)
        
        logger.info(f"Created {len(clusters)} clusters via K-means")
        return papers, clusters
    
        """Create rich text representations for clustering"""
        texts = []
        for paper in papers:
            parts = [
                paper.get('title', ''),
                paper.get('abstract', '')[:500],
            ]
            
            # Add analysis insights if available
            if 'analysis' in paper and paper['analysis']:
                analysis = paper['analysis']
                parts.extend([
                    analysis.get('problem_domain', ''),
                    analysis.get('sub_domain', ''),
                    analysis.get('methodology', '')[:200],
                    ' '.join(analysis.get('technical_keywords', []))
                ])
            
            texts.append(' '.join(parts))
        
        return texts
    
    def _describe_clusters_with_llm(self, papers: List[Dict], 
                                   cluster_labels: np.ndarray) -> Dict:
        """Generate rich cluster descriptions using LLM"""
        unique_labels = set(cluster_labels)
        clusters = {}
        
        for label in unique_labels:
            # Get papers in this cluster
            cluster_papers = [p for p, l in zip(papers, cluster_labels) if l == label]
            
            # Create cluster description
            cluster_desc = self._generate_cluster_description(cluster_papers, label)
            clusters[int(label)] = cluster_desc
            
            time.sleep(0.5)  # Rate limiting
        
        return clusters
    
    def _generate_cluster_description(self, cluster_papers: List[Dict], 
                                     label: int) -> Dict:
        """Generate description for a single cluster"""
        # Extract titles and key info
        titles = [p.get('title', '') for p in cluster_papers[:10]]
        
        # Collect themes from analyses
        themes = []
        methodologies = []
        for p in cluster_papers:
            if 'analysis' in p and p['analysis']:
                themes.append(p['analysis'].get('problem_domain', ''))
                themes.append(p['analysis'].get('sub_domain', ''))
                method = p['analysis'].get('methodology', '')
                if method and len(method) < 200:
                    methodologies.append(method)
        
        prompt = f"""Analyze this cluster of {len(cluster_papers)} research papers and provide a concise description.

Paper titles:
{chr(10).join(f"- {title}" for title in titles[:10])}

Common domains: {', '.join(set(t for t in themes if t))}

Sample methodologies:
{chr(10).join(f"- {m[:100]}..." for m in methodologies[:3])}

Provide a JSON response with:
{{
  "cluster_name": "Short descriptive name (3-5 words)",
  "theme": "Common theme/problem being addressed (1-2 sentences)",
  "key_topics": ["topic1", "topic2", "topic3"]  // 3-5 key topics
}}"""
        
        try:
            response = self.llm.invoke(prompt)
            response_text = response.content.strip()
            response_text = re.sub(r'```json\s*|\s*```', '', response_text)
            
            cluster_info = json.loads(response_text)
            cluster_info['id'] = int(label)
            cluster_info['paper_count'] = len(cluster_papers)
            cluster_info['paper_ids'] = [p.get('id') for p in cluster_papers]
            
            return cluster_info
            
        except Exception as e:
            logger.error(f"Error describing cluster {label}: {str(e)}")
            # Fallback
            return {
                'id': int(label),
                'cluster_name': f"Cluster {label}",
                'theme': "Theme unavailable",
                'key_topics': list(set(t for t in themes if t))[:5],
                'paper_count': len(cluster_papers),
                'paper_ids': [p.get('id') for p in cluster_papers]
            }


class InsightExtractor:
    """Extract high-level insights from analyzed papers"""
    
    def __init__(self, config: Config = Config):
        self.config = config
    
    def generate_insights(self, papers: List[Dict], clusters: Dict) -> Dict:
        """Generate comprehensive insights from analyzed papers"""
        insights = {}
        
        # Analysis type distribution
        analysis_types = {}
        for paper in papers:
            if 'analysis' in paper and paper['analysis']:
                atype = paper['analysis'].get('analysis_type', 'unknown')
                analysis_types[atype] = analysis_types.get(atype, 0) + 1
        
        insights['analysis_types'] = analysis_types
        
        # Domain distribution
        domains = {}
        for paper in papers:
            if 'analysis' in paper and paper['analysis']:
                domain = paper['analysis'].get('problem_domain', 'Unknown')
                domains[domain] = domains.get(domain, 0) + 1
        
        insights['top_domains'] = sorted(domains.items(), key=lambda x: x[1], reverse=True)[:5]
        
        # Training approaches
        training_approaches = {}
        for paper in papers:
            if 'analysis' in paper and paper['analysis']:
                approach = paper['analysis'].get('training_approach', 'Not mentioned')
                training_approaches[approach] = training_approaches.get(approach, 0) + 1
        
        insights['training_approaches'] = sorted(
            training_approaches.items(), 
            key=lambda x: x[1], 
            reverse=True
        )
        
        # Innovation distribution
        innovation_scores = []
        for paper in papers:
            if 'analysis' in paper and paper['analysis']:
                score = paper['analysis'].get('innovation_score')
                if score:
                    innovation_scores.append(score)
        
        if innovation_scores:
            insights['avg_innovation_score'] = np.mean(innovation_scores)
            insights['highly_innovative'] = len([s for s in innovation_scores if s >= 7])
        
        # Dataset usage
        all_datasets = []
        for paper in papers:
            if 'analysis' in paper and paper['analysis']:
                results = paper['analysis'].get('results', {})
                datasets = results.get('datasets', [])
                all_datasets.extend(datasets)
        
        dataset_counts = {}
        for ds in all_datasets:
            dataset_counts[ds] = dataset_counts.get(ds, 0) + 1
        
        insights['popular_datasets'] = sorted(
            dataset_counts.items(),
            key=lambda x: x[1],
            reverse=True
        )[:10]
        
        # GitHub statistics
        papers_with_github = [p for p in papers if p.get('github_url')]
        insights['papers_with_github'] = len(papers_with_github)
        insights['github_percentage'] = len(papers_with_github) / len(papers) * 100 if papers else 0
        
        total_stars = sum(p.get('github_stars', 0) for p in papers)
        insights['total_github_stars'] = total_stars
        insights['avg_github_stars'] = total_stars / len(papers_with_github) if papers_with_github else 0
        
        # Upvotes
        total_upvotes = sum(p.get('upvotes', 0) for p in papers)
        insights['total_upvotes'] = total_upvotes
        insights['avg_upvotes'] = total_upvotes / len(papers) if papers else 0
        insights['total_papers'] = len(papers)
        
        # Institution statistics
        institutions = {}
        for paper in papers:
            for inst in paper.get('institutions', []):
                if inst:  # Skip empty strings
                    institutions[inst] = institutions.get(inst, 0) + 1
        
        insights['top_institutions'] = sorted(
            institutions.items(),
            key=lambda x: x[1],
            reverse=True
        )[:10]
        
        # Cluster information
        insights['cluster_count'] = len(clusters)
        if clusters:
            largest = max(clusters.values(), key=lambda x: x.get('paper_count', 0))
            insights['largest_cluster'] = largest
        
        return insights


if __name__ == "__main__":
    # Test analyzer
    print("Testing Enhanced Analyzer...")
    
    analyzer = PaperAnalyzer()
    
    test_paper = {
        'id': '2512.21218',
        'title': 'Latent Implicit Visual Reasoning',
        'abstract': 'While Large Multimodal Models (LMMs) have made significant progress...',
        'upvotes': 51
    }
    
    analysis = analyzer.analyze_single_paper(test_paper)
    print("\nAnalysis:", json.dumps(analysis, indent=2))