"""
Enhanced Report Generator for HuggingFace Papers Analysis

Generates multiple types of reports including detailed analysis reports:
1. Top Papers by Popularity
2. GitHub Activity Report
3. Thematic Clusters Report
4. Institution Spotlight
5. Executive Summary
6. Full Analysis Report
7. Detailed Paper Analysis (NEW)
8. Clustered Analysis Report (NEW)
"""
import logging
from typing import Dict, List, Optional
from datetime import datetime
import json

from config import Config
from utils import clean_text, format_large_number, truncate_text, categorize_institution

logger = logging.getLogger(__name__)


class ReportGenerator:
    """Generate various reports from analyzed papers"""
    
    def __init__(self, config: Config = Config):
        self.config = config
    
    def generate_all_reports(self, papers: List[Dict], clusters, 
                           insights: Dict, date: str = None) -> Dict[str, str]:
        """
        Generate all report types
        
        Returns:
            Dictionary with report_type: report_content
        """
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")
        
        reports = {}
        
        logger.info("Generating all reports...")
        
        reports['top_papers'] = self.generate_top_papers_report(papers, date)
        reports['github_activity'] = self.generate_github_report(papers, date)
        reports['clusters'] = self.generate_clusters_report(papers, clusters, date)
        reports['institutions'] = self.generate_institutions_report(papers, insights, date)
        reports['executive_summary'] = self.generate_executive_summary(papers, insights, date)
        reports['full_analysis'] = self.generate_full_report(papers, clusters, insights, date)
        
        # NEW: Detailed analysis reports
        reports['detailed_analysis'] = self.generate_detailed_analysis_report(papers, date)
        reports['clustered_analysis'] = self.generate_clustered_analysis_report(papers, clusters, date)
        
        logger.info(f"Generated {len(reports)} reports")
        return reports
    
    def _safe_parse_dict(self, value, field_name="field"):
        """Safely parse a value that might be a dict, JSON string, or None"""
        if value is None:
            return {}
        if isinstance(value, dict):
            return value
        if isinstance(value, str):
            try:
                return json.loads(value)
            except (json.JSONDecodeError, ValueError):
                logger.warning(f"Failed to parse {field_name} as JSON: {value[:100]}")
                return {}
        return {}
    
    def _safe_parse_list(self, value, field_name="field"):
        """Safely parse a value that might be a list, JSON string, or None"""
        if value is None:
            return []
        if isinstance(value, list):
            return value
        if isinstance(value, str):
            try:
                return json.loads(value)
            except (json.JSONDecodeError, ValueError):
                logger.warning(f"Failed to parse {field_name} as JSON: {value[:100]}")
                return []
        return []
    
    def generate_detailed_analysis_report(self, papers: List[Dict], date: str) -> str:
        """
        Generate comprehensive detailed analysis for all papers
        Shows full methodology, results, metrics, datasets, ablations, limitations, etc.
        """
        md = f"# 🔬 Detailed Paper Analysis - {date}\n\n"
        md += f"*Comprehensive analysis of {len(papers)} papers with full methodology, results, and insights*\n\n"
        md += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        md += "---\n\n"
        
        # Sort by upvotes
        sorted_papers = sorted(papers, key=lambda x: x.get('upvotes', 0), reverse=True)
        
        for i, paper in enumerate(sorted_papers, 1):
            md += self._format_detailed_paper(paper, i)
            md += "\n\n" + "="*80 + "\n\n"
        
        return md
    
    def _format_detailed_paper(self, paper: Dict, index: int) -> str:
        """Format a single paper with all detailed analysis"""
        md = f"## Paper {index}: {paper.get('title', 'Untitled')}\n\n"
        
        # Basic info
        paper_id = paper.get('id', '')
        upvotes = paper.get('upvotes', 0)
        hf_url = paper.get('hf_url', f"https://huggingface.co/papers/{paper_id}")
        
        md += "### 📊 Basic Information\n\n"
        md += f"- **Paper ID:** {paper_id}\n"
        md += f"- **Upvotes:** {upvotes}\n"
        
        # Authors
        authors = self._safe_parse_list(paper.get('authors', []), 'authors')
        if authors:
            md += f"- **Authors:** {', '.join(authors[:5])}"
            if len(authors) > 5:
                md += f" (and {len(authors)-5} more)"
            md += "\n"
        
        # Institutions
        institutions = self._safe_parse_list(paper.get('institutions', []), 'institutions')
        if institutions:
            md += f"- **Institutions:** {', '.join(institutions)}\n"
        
        # Links
        md += f"- **HuggingFace:** [{paper_id}]({hf_url})\n"
        if paper.get('arxiv_url'):
            md += f"- **arXiv:** {paper.get('arxiv_url')}\n"
        if paper.get('github_url'):
            stars = paper.get('github_stars', 0)
            md += f"- **GitHub:** {paper.get('github_url')} (⭐ {format_large_number(stars)} stars)\n"
        
        md += "\n"
        
        # Get analysis
        analysis = self._safe_parse_dict(paper.get('analysis', {}), 'analysis')
        if not analysis:
            md += "*No detailed analysis available for this paper.*\n"
            return md
        
        analysis_type = analysis.get('analysis_type', 'unknown')
        md += f"**Analysis Type:** {analysis_type.upper()}\n\n"
        
        # Abstract
        abstract = paper.get('abstract', '')
        if abstract:
            md += "### 📄 Abstract\n\n"
            md += f"{abstract}\n\n"
        
        # Simple explanation
        simple_exp = analysis.get('simple_explanation', '')
        if simple_exp and simple_exp != 'Not available':
            md += "### 💡 Simple Explanation\n\n"
            md += f"{simple_exp}\n\n"
        
        # Example
        example = analysis.get('example', '')
        if example and example not in ['Not available', 'Not applicable']:
            md += "### 📚 Example\n\n"
            md += f"{example}\n\n"
        
        # Motivation
        motivation = analysis.get('motivation', '')
        if motivation and motivation != 'Not available':
            md += "### 🎯 Motivation\n\n"
            md += f"{motivation}\n\n"
        
        # Problem Formulation
        problem = analysis.get('problem_formulation', '')
        if problem and problem != 'Not available':
            md += "### ❓ Problem Formulation\n\n"
            md += f"{problem}\n\n"
        
        # Methodology
        methodology = analysis.get('methodology', '')
        if methodology and methodology != 'Not available':
            md += "### 🔧 Methodology\n\n"
            md += f"{methodology}\n\n"
        
        # Training Approach
        training = analysis.get('training_approach', '')
        if training and training not in ['Not mentioned', 'Not available']:
            md += "### 🎓 Training Approach\n\n"
            md += f"**Type:** {training}\n\n"
        
        # Results
        results = self._safe_parse_dict(analysis.get('results', {}), 'results')
        if results:
            md += "### 📈 Results\n\n"
            
            # Key Findings
            findings = self._safe_parse_list(results.get('key_findings', []), 'key_findings')
            if findings:
                md += "**Key Findings:**\n"
                for finding in findings:
                    if finding:
                        md += f"- {finding}\n"
                md += "\n"
            
            # Metrics - FIX: Handle both dict and string
            metrics = self._safe_parse_dict(results.get('metrics', {}), 'metrics')
            if metrics:
                md += "**Performance Metrics:**\n\n"
                md += "| Metric | Value |\n"
                md += "|--------|-------|\n"
                for metric, value in metrics.items():
                    md += f"| {metric} | {value} |\n"
                md += "\n"
            
            # Datasets
            datasets = self._safe_parse_list(results.get('datasets', []), 'datasets')
            if datasets:
                md += "**Datasets Used:**\n"
                for dataset in datasets:
                    if dataset:  # Skip empty strings
                        md += f"- {dataset}\n"
                md += "\n"
            
            # Baselines
            baselines = self._safe_parse_list(results.get('baselines', []), 'baselines')
            if baselines:
                md += "**Baseline Models:**\n"
                for baseline in baselines:
                    if baseline:
                        md += f"- {baseline}\n"
                md += "\n"
        
        # Ablations
        ablations = analysis.get('ablations', '')
        if ablations and ablations not in ['Not mentioned', 'Not available']:
            md += "### 🔬 Ablation Studies\n\n"
            md += f"{ablations}\n\n"
        
        # Related Work
        related = analysis.get('related_work', '')
        if related and related != 'Not available':
            md += "### 📚 Related Work\n\n"
            md += f"{related}\n\n"
        
        # Limitations
        limitations = self._safe_parse_list(analysis.get('limitations', []), 'limitations')
        if limitations:
            md += "### ⚠️ Limitations\n\n"
            for limitation in limitations:
                if limitation:
                    md += f"- {limitation}\n"
            md += "\n"
        
        # Future Work
        future = self._safe_parse_list(analysis.get('future_work', []), 'future_work')
        if future:
            md += "### 🔮 Future Directions\n\n"
            for direction in future:
                if direction:
                    md += f"- {direction}\n"
            md += "\n"
        
        # Technical Keywords
        keywords = self._safe_parse_list(analysis.get('technical_keywords', []), 'technical_keywords')
        if keywords:
            md += "### 🏷️ Technical Keywords\n\n"
            md += f"{', '.join(keywords)}\n\n"
        
        # Domain Information
        domain = analysis.get('problem_domain', '')
        subdomain = analysis.get('sub_domain', '')
        if domain or subdomain:
            md += "### 📂 Research Domain\n\n"
            if domain:
                md += f"- **Primary Domain:** {domain}\n"
            if subdomain:
                md += f"- **Sub-Domain:** {subdomain}\n"
            md += "\n"
        
        # Innovation Score
        innovation = analysis.get('innovation_score', 0)
        if innovation:
            md += "### ⭐ Innovation Assessment\n\n"
            md += f"**Score:** {innovation}/10\n\n"
            
            # Innovation interpretation
            if innovation >= 8:
                interpretation = "🚀 Highly innovative - Breakthrough contribution"
            elif innovation >= 6:
                interpretation = "💡 Innovative - Significant advancement"
            elif innovation >= 4:
                interpretation = "📊 Moderate - Solid incremental work"
            else:
                interpretation = "📝 Incremental - Minor improvements"
            
            md += f"*{interpretation}*\n\n"
        
        return md
    
    def generate_clustered_analysis_report(self, papers: List[Dict], clusters, date: str) -> str:
        """
        Generate detailed analysis organized by research clusters
        Shows papers grouped by theme with full analysis
        """
        md = f"# 🎯 Clustered Research Analysis - {date}\n\n"
        md += f"*Papers organized by research theme with detailed insights*\n\n"
        md += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        
        # Convert clusters to list if dict
        cluster_list = list(clusters.values()) if isinstance(clusters, dict) else clusters
        
        md += f"**Total Clusters:** {len(cluster_list)}\n"
        md += f"**Total Papers:** {len(papers)}\n\n"
        md += "---\n\n"
        
        # Sort clusters by paper count
        sorted_clusters = sorted(cluster_list, key=lambda x: x.get('paper_count', 0), reverse=True)
        
        for cluster_idx, cluster in enumerate(sorted_clusters, 1):
            md += self._format_cluster_section(cluster, papers, cluster_idx)
            md += "\n\n" + "="*80 + "\n\n"
        
        return md
    
    def _format_cluster_section(self, cluster: Dict, papers: List[Dict], index: int) -> str:
        """Format a cluster section with all papers"""
        md = f"# Cluster {index}: {cluster.get('cluster_name', 'Unnamed Cluster')}\n\n"
        
        # Cluster overview
        md += "## 📊 Cluster Overview\n\n"
        md += f"**Papers in cluster:** {cluster.get('paper_count', 0)}\n\n"
        
        theme = cluster.get('theme', '')
        if theme:
            md += f"**Research Theme:**\n{theme}\n\n"
        
        topics = self._safe_parse_list(cluster.get('key_topics', []), 'key_topics')
        if topics:
            md += f"**Key Topics:** {', '.join(topics)}\n\n"
        
        md += "---\n\n"
        
        # Get papers in this cluster
        paper_ids = self._safe_parse_list(cluster.get('paper_ids', []), 'paper_ids')
        cluster_papers = [p for p in papers if p.get('id') in paper_ids]
        
        # Sort by upvotes
        cluster_papers = sorted(cluster_papers, key=lambda x: x.get('upvotes', 0), reverse=True)
        
        md += f"## 📄 Papers in This Cluster ({len(cluster_papers)})\n\n"
        
        for paper_idx, paper in enumerate(cluster_papers, 1):
            md += f"### {index}.{paper_idx} {paper.get('title', 'Untitled')}\n\n"
            
            # Compact info
            upvotes = paper.get('upvotes', 0)
            md += f"**Upvotes:** {upvotes} | "
            
            if paper.get('github_url'):
                stars = paper.get('github_stars', 0)
                md += f"**GitHub:** ⭐ {format_large_number(stars)} | "
            
            institutions = self._safe_parse_list(paper.get('institutions', []), 'institutions')
            if institutions:
                md += f"**Institutions:** {', '.join(institutions[:2])}"
            
            md += "\n\n"
            
            # Analysis summary
            analysis = self._safe_parse_dict(paper.get('analysis', {}), 'analysis')
            if analysis:
                # Simple explanation
                simple = analysis.get('simple_explanation', '')
                if simple and simple != 'Not available':
                    md += f"**💡 Summary:** {simple}\n\n"
                
                # Key results
                results = self._safe_parse_dict(analysis.get('results', {}), 'results')
                findings = self._safe_parse_list(results.get('key_findings', []), 'key_findings')
                if findings:
                    md += "**Key Findings:**\n"
                    for finding in findings[:3]:  # Top 3
                        if finding:
                            md += f"- {finding}\n"
                    md += "\n"
                
                # Methodology (brief)
                methodology = analysis.get('methodology', '')
                if methodology and methodology != 'Not available':
                    method_brief = methodology[:300] + "..." if len(methodology) > 300 else methodology
                    md += f"**Methodology:** {method_brief}\n\n"
                
                # Metrics
                metrics = self._safe_parse_dict(results.get('metrics', {}), 'metrics')
                if metrics:
                    md += "**Performance:**\n"
                    for metric, value in list(metrics.items())[:3]:  # Top 3 metrics
                        md += f"- {metric}: {value}\n"
                    md += "\n"
                
                # Datasets
                datasets = self._safe_parse_list(results.get('datasets', []), 'datasets')
                if datasets:
                    md += f"**Datasets:** {', '.join(datasets[:5])}\n\n"
            
            # Links
            paper_id = paper.get('id', '')
            hf_url = paper.get('hf_url', f"https://huggingface.co/papers/{paper_id}")
            md += f"**Links:** [HuggingFace]({hf_url})"
            
            if paper.get('arxiv_url'):
                md += f" | [arXiv]({paper.get('arxiv_url')})"
            if paper.get('github_url'):
                md += f" | [GitHub]({paper.get('github_url')})"
            
            md += "\n\n"
            md += "---\n\n"
        
        return md
    
    def generate_top_papers_report(self, papers: List[Dict], date: str) -> str:
        """Generate report of top papers by upvotes"""
        sorted_papers = sorted(papers, key=lambda x: x.get('upvotes', 0), reverse=True)
        
        md = f"# 🏆 Top Papers by Popularity - {date}\n\n"
        md += f"Total papers analyzed: **{len(papers)}**\n\n"
        md += "---\n\n"
        
        for i, paper in enumerate(sorted_papers[:20], 1):
            title = paper.get('title', 'Untitled')
            paper_id = paper.get('id', '')
            upvotes = paper.get('upvotes', 0)
            github_stars = paper.get('github_stars', 0)
            github_url = paper.get('github_url', '')
            hf_url = paper.get('hf_url', f"https://huggingface.co/papers/{paper_id}")
            
            md += f"## {i}. {title}\n\n"
            md += f"**📊 Stats:** {upvotes} upvotes"
            
            if github_url:
                md += f" | ⭐ {format_large_number(github_stars)} stars"
            
            md += "\n\n"
            
            institutions = self._safe_parse_list(paper.get('institutions', []), 'institutions')
            if institutions:
                md += f"**🏛️ Institutions:** {', '.join(institutions)}\n\n"
            
            md += f"**🔗 Links:** [HuggingFace]({hf_url})"
            if github_url:
                md += f" | [GitHub]({github_url})"
            if paper.get('arxiv_url'):
                md += f" | [arXiv]({paper.get('arxiv_url')})"
            md += "\n\n"
            
            summary = paper.get('ai_summary') or paper.get('abstract', '')
            if summary:
                md += f"**📝 Summary:** {truncate_text(summary, 300)}\n\n"
            
            analysis = self._safe_parse_dict(paper.get('analysis', {}), 'analysis')
            if analysis:
                simple_exp = analysis.get('simple_explanation', '')
                if simple_exp and simple_exp != 'Not available':
                    md += f"**💡 Key Insight:** {simple_exp}\n\n"
            
            md += "---\n\n"
        
        return md
    
    def generate_github_report(self, papers: List[Dict], date: str) -> str:
        """Generate GitHub activity report"""
        github_papers = [p for p in papers if p.get('github_url')]
        sorted_by_stars = sorted(github_papers, key=lambda x: x.get('github_stars', 0), reverse=True)
        
        md = f"# 💻 GitHub Activity Report - {date}\n\n"
        md += f"Papers with GitHub repos: **{len(github_papers)}/{len(papers)}** "
        md += f"({len(github_papers)/len(papers)*100:.1f}%)\n\n"
        
        total_stars = sum(p.get('github_stars', 0) for p in github_papers)
        md += f"Total stars: **{format_large_number(total_stars)}**\n\n"
        md += "---\n\n"
        
        if not github_papers:
            md += "*No papers with GitHub repositories found.*\n"
            return md
        
        md += "## 🌟 Most Starred Repositories\n\n"
        
        for i, paper in enumerate(sorted_by_stars[:15], 1):
            title = paper.get('title', 'Untitled')
            stars = paper.get('github_stars', 0)
            github_url = paper.get('github_url', '')
            upvotes = paper.get('upvotes', 0)
            
            md += f"### {i}. {title}\n\n"
            md += f"**⭐ Stars:** {format_large_number(stars)} | **📊 Upvotes:** {upvotes}\n\n"
            md += f"**Repository:** {github_url}\n\n"
            
            analysis = self._safe_parse_dict(paper.get('analysis', {}), 'analysis')
            if analysis:
                domain = analysis.get('problem_domain', '')
                methodology = analysis.get('methodology', '')
                if domain:
                    md += f"**Domain:** {domain}\n\n"
                if methodology:
                    md += f"**Approach:** {truncate_text(methodology, 150)}\n\n"
            
            md += "---\n\n"
        
        md += "## 📈 Statistics\n\n"
        md += f"- Average stars per repo: **{total_stars/len(github_papers):.1f}**\n"
        md += f"- Repos with 10+ stars: **{len([p for p in github_papers if p.get('github_stars', 0) >= 10])}**\n"
        md += f"- Repos with 50+ stars: **{len([p for p in github_papers if p.get('github_stars', 0) >= 50])}**\n\n"
        
        return md
    
    def generate_clusters_report(self, papers: List[Dict], clusters, date: str) -> str:
        """Generate thematic clusters report"""
        md = f"# 🎯 Research Themes & Clusters - {date}\n\n"
        
        cluster_list = list(clusters.values()) if isinstance(clusters, dict) else clusters
        
        md += f"Total papers: **{len(papers)}** organized into **{len(cluster_list)}** thematic clusters\n\n"
        md += "---\n\n"
        
        sorted_clusters = sorted(cluster_list, key=lambda x: x.get('paper_count', 0), reverse=True)
        
        for i, cluster in enumerate(sorted_clusters, 1):
            cluster_name = cluster.get('cluster_name', f'Cluster {i}')
            theme = cluster.get('theme', 'No description')
            paper_count = cluster.get('paper_count', 0)
            key_topics = self._safe_parse_list(cluster.get('key_topics', []), 'key_topics')
            paper_ids = self._safe_parse_list(cluster.get('paper_ids', []), 'paper_ids')
            
            md += f"## {i}. {cluster_name}\n\n"
            md += f"**📊 Papers:** {paper_count}\n\n"
            md += f"**📝 Theme:** {theme}\n\n"
            
            if key_topics:
                md += f"**🏷️ Key Topics:** {', '.join(key_topics)}\n\n"
            
            md += "**Papers in this cluster:**\n\n"
            
            cluster_papers = [p for p in papers if p.get('id') in paper_ids]
            cluster_papers = sorted(cluster_papers, key=lambda x: x.get('upvotes', 0), reverse=True)
            
            for j, paper in enumerate(cluster_papers[:10], 1):
                title = paper.get('title', 'Untitled')
                upvotes = paper.get('upvotes', 0)
                hf_url = paper.get('hf_url', '')
                
                md += f"{j}. [{title}]({hf_url}) ({upvotes} upvotes)\n"
            
            if len(cluster_papers) > 10:
                md += f"\n*...and {len(cluster_papers) - 10} more papers*\n"
            
            md += "\n---\n\n"
        
        return md
    
    def generate_institutions_report(self, papers: List[Dict], insights: Dict, date: str) -> str:
        """Generate institution spotlight report"""
        md = f"# 🏛️ Institution Spotlight - {date}\n\n"
        
        top_institutions = insights.get('top_institutions', [])
        
        if not top_institutions:
            md += "*No institution data available.*\n"
            return md
        
        md += f"Papers analyzed from **{len(top_institutions)}** different institutions\n\n"
        md += "---\n\n"
        
        categories = {
            'university': [],
            'company': [],
            'research_lab': [],
            'other': []
        }
        
        for inst, count in top_institutions:
            category = categorize_institution(inst, self.config)
            categories[category].append((inst, count))
        
        if categories['university']:
            md += "## 🎓 Top Universities\n\n"
            for inst, count in categories['university'][:10]:
                papers_from_inst = [p for p in papers if inst in self._safe_parse_list(p.get('institutions', []), 'institutions')]
                avg_upvotes = sum(p.get('upvotes', 0) for p in papers_from_inst) / len(papers_from_inst) if papers_from_inst else 0
                
                md += f"### {inst}\n\n"
                md += f"- Papers: **{count}**\n"
                md += f"- Average upvotes: **{avg_upvotes:.1f}**\n"
                
                if papers_from_inst:
                    top_paper = max(papers_from_inst, key=lambda x: x.get('upvotes', 0))
                    md += f"- Top paper: [{top_paper.get('title', '')}]({top_paper.get('hf_url', '')})\n\n"
        
        if categories['company']:
            md += "## 🏢 Top Companies\n\n"
            for inst, count in categories['company'][:10]:
                papers_from_inst = [p for p in papers if inst in self._safe_parse_list(p.get('institutions', []), 'institutions')]
                avg_upvotes = sum(p.get('upvotes', 0) for p in papers_from_inst) / len(papers_from_inst) if papers_from_inst else 0
                
                md += f"### {inst}\n\n"
                md += f"- Papers: **{count}**\n"
                md += f"- Average upvotes: **{avg_upvotes:.1f}**\n"
                
                if papers_from_inst:
                    top_paper = max(papers_from_inst, key=lambda x: x.get('upvotes', 0))
                    md += f"- Top paper: [{top_paper.get('title', '')}]({top_paper.get('hf_url', '')})\n\n"
        
        return md
    
    def generate_executive_summary(self, papers: List[Dict], insights: Dict, date: str) -> str:
        """Generate executive summary"""
        md = f"# 📋 Executive Summary - {date}\n\n"
        
        md += "## 📊 Overview\n\n"
        md += f"- **Total Papers:** {len(papers)}\n"
        md += f"- **Papers with Code:** {insights.get('papers_with_github', 0)} ({insights.get('github_percentage', 0):.1f}%)\n"
        md += f"- **Total GitHub Stars:** {format_large_number(insights.get('total_github_stars', 0))}\n"
        md += f"- **Total Upvotes:** {insights.get('total_upvotes', 0)}\n"
        md += f"- **Research Clusters:** {insights.get('cluster_count', 0)}\n\n"
        
        md += "## 🎯 Top Research Domains\n\n"
        top_domains = insights.get('top_domains', [])
        for domain, count in top_domains[:5]:
            percentage = count / len(papers) * 100 if papers else 0
            md += f"- **{domain}**: {count} papers ({percentage:.1f}%)\n"
        md += "\n"
        
        md += "## ⭐ Top 5 Must-Read Papers\n\n"
        sorted_papers = sorted(papers, key=lambda x: x.get('upvotes', 0), reverse=True)
        
        for i, paper in enumerate(sorted_papers[:5], 1):
            title = paper.get('title', 'Untitled')
            upvotes = paper.get('upvotes', 0)
            hf_url = paper.get('hf_url', '')
            
            md += f"{i}. [{title}]({hf_url}) - {upvotes} upvotes\n"
            
            analysis = self._safe_parse_dict(paper.get('analysis', {}), 'analysis')
            if analysis:
                simple_exp = analysis.get('simple_explanation', '')
                if simple_exp and simple_exp != 'Not available':
                    md += f"   > {simple_exp}\n"
            md += "\n"
        
        md += "## 📈 Key Trends\n\n"
        
        if 'avg_innovation_score' in insights:
            md += f"- Average innovation score: **{insights['avg_innovation_score']:.1f}/10**\n"
            md += f"- Highly innovative papers (7+): **{insights.get('highly_innovative', 0)}**\n"
        
        largest_cluster = insights.get('largest_cluster')
        if largest_cluster:
            md += f"- Largest research theme: **{largest_cluster.get('cluster_name', '')}** ({largest_cluster.get('paper_count', 0)} papers)\n"
        
        md += "\n"
        
        md += "## 🏛️ Most Active Institutions\n\n"
        top_insts = insights.get('top_institutions', [])
        for inst, count in top_insts[:5]:
            md += f"- {inst}: {count} papers\n"
        md += "\n"
        
        return md
    
    def generate_full_report(self, papers: List[Dict], clusters, insights: Dict, date: str) -> str:
        """Generate comprehensive full analysis report"""
        md = f"# 📊 Complete Analysis Report - {date}\n\n"
        md += f"*Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*\n\n"
        md += "---\n\n"
        
        md += self.generate_executive_summary(papers, insights, date)
        md += "\n---\n\n"
        
        md += self.generate_top_papers_report(papers, date)
        md += "\n---\n\n"
        
        md += self.generate_clusters_report(papers, clusters, date)
        md += "\n---\n\n"
        
        md += self.generate_github_report(papers, date)
        md += "\n---\n\n"
        
        md += self.generate_institutions_report(papers, insights, date)
        
        return md
    
    def save_reports(self, reports: Dict[str, str], date: str, output_dir: str = None):
        """Save all reports to files"""
        if output_dir is None:
            output_dir = self.config.REPORTS_DIR
        
        for report_type, content in reports.items():
            filename = f"{report_type}_{date}.md"
            filepath = f"{output_dir}/{filename}"
            
            try:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                logger.info(f"Saved report: {filepath}")
            except Exception as e:
                logger.error(f"Error saving report {filepath}: {str(e)}")