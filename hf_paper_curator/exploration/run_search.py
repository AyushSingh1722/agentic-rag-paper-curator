"""
Simple CLI runner for Paper Search Agent

Usage:
    python run_search.py

or with arguments:
    python run_search.py --query "video generation with diffusion" --months 3 --batch-size 4
"""

import argparse
from search_agent import PaperSearchAgent, interactive_search


def main():
    parser = argparse.ArgumentParser(
        description="Search HuggingFace papers by research query",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  Interactive mode (recommended for first use):
    python run_search.py

  Direct search:
    python run_search.py --query "video generation with diffusion models" --months 3
    
  Search with custom batch size:
    python run_search.py --query "reinforcement learning robotics" --months 6 --batch-size 5
        """
    )
    
    parser.add_argument(
        '--query', '-q',
        type=str,
        help='Your research query (what papers to search for)'
    )
    
    parser.add_argument(
        '--months', '-m',
        type=int,
        default=3,
        choices=range(1, 13),
        metavar='1-12',
        help='Number of months to search back (default: 3)'
    )
    
    parser.add_argument(
        '--batch-size', '-b',
        type=int,
        default=3,
        choices=range(1, 11),
        metavar='1-10',
        help='Papers per LLM batch for quality (3-5 recommended, default: 3)'
    )
    
    parser.add_argument(
        '--no-db',
        action='store_true',
        help='Do not save results to database'
    )
    
    parser.add_argument(
        '--analyze-medium',
        action='store_true',
        help='Generate detailed analysis for medium relevance papers (7-8) in addition to high relevance (9-10)'
    )
    
    args = parser.parse_args()
    
    # If no query provided, run interactive mode
    if not args.query:
        interactive_search()
        return
    
    # Run direct search
    print("\n" + "="*80)
    print("🔍 HUGGINGFACE PAPERS SEARCH AGENT")
    print("="*80 + "\n")
    
    agent = PaperSearchAgent()
    results = agent.search(
        query=args.query,
        months_back=args.months,
        batch_size=args.batch_size,
        save_to_db=not args.no_db,
        analyze_medium=args.analyze_medium
    )
    
    if 'error' in results:
        print(f"\n❌ Error: {results['error']}")
        return
    
    print("\n✅ Search complete!")
    print(f"\nResults:")
    print(f"  Papers scanned: {results['total_papers_scanned']}")
    print(f"  Relevant papers found: {results['relevant_papers_found']}")
    print(f"    ├── High relevance (9-10): {results['high_relevance_count']} papers")
    print(f"    └── Medium relevance (7-8): {results['medium_relevance_count']} papers")
    
    if results['relevant_papers_found'] > 0:
        print(f"\n📄 Reports saved:")
        print(f"  Summary: {results['reports']['summary']}")
        
        if results['high_relevance_count'] > 0:
            print(f"\n  High Relevance ({results['high_relevance_count']} papers):")
            for report_type, path in results['reports']['high_relevance'].items():
                print(f"    {report_type}: {path}")
        
        if results['medium_relevance_count'] > 0:
            print(f"\n  Medium Relevance ({results['medium_relevance_count']} papers):")
            for report_type, path in results['reports']['medium_relevance'].items():
                print(f"    {report_type}: {path}")


if __name__ == "__main__":
    main()