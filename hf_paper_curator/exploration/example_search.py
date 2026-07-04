"""
Example usage of Paper Search Agent

This demonstrates different ways to use the search functionality
"""

from search_agent import PaperSearchAgent


def example_1_basic_search():
    """Example 1: Simple search with default settings"""
    print("\n" + "="*80)
    print("EXAMPLE 1: Basic Search")
    print("="*80 + "\n")
    
    agent = PaperSearchAgent()
    
    results = agent.search(
        query="video generation with diffusion models",
        months_back=3,  # Search last 3 months
        batch_size=3    # 3 papers per LLM batch
    )
    
    print(f"\n✅ Search complete!")
    print(f"Papers scanned: {results['total_papers_scanned']}")
    print(f"Relevant papers found: {results['relevant_papers_found']}")


def example_2_focused_search():
    """Example 2: Focused search with specific query"""
    print("\n" + "="*80)
    print("EXAMPLE 2: Focused Search")
    print("="*80 + "\n")
    
    agent = PaperSearchAgent()
    
    # More specific query for better results
    query = """
    Multimodal learning combining vision and language for embodied AI tasks,
    particularly focusing on robots understanding natural language instructions
    and performing manipulation tasks in 3D environments.
    """
    
    results = agent.search(
        query=query,
        months_back=6,  # Search last 6 months
        batch_size=4    # Slightly larger batches
    )
    
    if results['relevant_papers_found'] > 0:
        print(f"\n📊 Top relevant papers:")
        for i, paper in enumerate(results['relevant_papers'][:5], 1):
            score = paper['search_relevance']['relevance_score']
            title = paper['title']
            print(f"{i}. [{score}/10] {title}")


def example_3_programmatic_access():
    """Example 3: Accessing search results programmatically"""
    print("\n" + "="*80)
    print("EXAMPLE 3: Programmatic Access")
    print("="*80 + "\n")
    
    agent = PaperSearchAgent()
    
    results = agent.search(
        query="few-shot learning for medical image segmentation",
        months_back=1,
        batch_size=3,
        save_to_db=False  # Don't save to database
    )
    
    # Process results programmatically
    if results['relevant_papers_found'] > 0:
        print("\nAnalyzing results...")
        
        # Group by relevance
        high_relevance = []
        medium_relevance = []
        
        for paper in results['relevant_papers']:
            score = paper['search_relevance']['relevance_score']
            if score >= 9:
                high_relevance.append(paper)
            elif score >= 7:
                medium_relevance.append(paper)
        
        print(f"High relevance (9-10): {len(high_relevance)} papers")
        print(f"Medium relevance (7-8): {len(medium_relevance)} papers")
        
        # Extract institutions
        institutions = set()
        for paper in results['relevant_papers']:
            institutions.update(paper.get('institutions', []))
        
        print(f"\nInstitutions represented: {len(institutions)}")
        print(f"Top institutions: {list(institutions)[:5]}")
        
        # Count papers with GitHub
        with_github = sum(1 for p in results['relevant_papers'] if p.get('github_url'))
        print(f"\nPapers with code: {with_github}/{len(results['relevant_papers'])}")


def example_4_batch_queries():
    """Example 4: Running multiple searches"""
    print("\n" + "="*80)
    print("EXAMPLE 4: Batch Queries")
    print("="*80 + "\n")
    
    agent = PaperSearchAgent()
    
    queries = [
        "neural architecture search for efficient transformers",
        "self-supervised learning for video understanding",
        "graph neural networks for molecular property prediction"
    ]
    
    all_results = {}
    
    for query in queries:
        print(f"\nSearching: {query[:60]}...")
        results = agent.search(
            query=query,
            months_back=2,
            batch_size=3,
            save_to_db=True
        )
        
        all_results[query] = results
        print(f"Found {results['relevant_papers_found']} relevant papers")
    
    # Summary
    print("\n" + "="*80)
    print("BATCH SUMMARY")
    print("="*80)
    for query, results in all_results.items():
        print(f"\n{query[:60]}...")
        print(f"  Papers found: {results['relevant_papers_found']}")


def example_5_comprehensive_search():
    """Example 5: Comprehensive year-long search"""
    print("\n" + "="*80)
    print("EXAMPLE 5: Comprehensive Year-Long Search")
    print("="*80 + "\n")
    print("⚠️  This will take significant time and API calls!")
    print("⚠️  Estimated: 40-60 minutes, ~2400 papers to scan\n")
    
    proceed = input("Proceed? (y/n): ").strip().lower()
    if proceed != 'y':
        print("Skipped.")
        return
    
    agent = PaperSearchAgent()
    
    results = agent.search(
        query="Large language models for code generation and program synthesis",
        months_back=12,  # Full year
        batch_size=5     # Larger batches for efficiency
    )
    
    print(f"\n✅ Year-long search complete!")
    print(f"Total papers scanned: {results['total_papers_scanned']}")
    print(f"Relevant papers: {results['relevant_papers_found']}")
    
    if results['relevant_papers_found'] > 0:
        # Temporal analysis
        monthly_counts = {}
        for paper in results['relevant_papers']:
            month = paper.get('search_month', 'Unknown')
            monthly_counts[month] = monthly_counts.get(month, 0) + 1
        
        print("\n📊 Papers by month:")
        for month in sorted(monthly_counts.keys(), reverse=True):
            print(f"  {month}: {monthly_counts[month]} papers")


def main():
    """Run examples"""
    print("\n" + "="*80)
    print("🔍 PAPER SEARCH AGENT - USAGE EXAMPLES")
    print("="*80)
    
    print("\nAvailable examples:")
    print("1. Basic Search (3 months)")
    print("2. Focused Search (6 months, detailed query)")
    print("3. Programmatic Access (process results in code)")
    print("4. Batch Queries (multiple searches)")
    print("5. Comprehensive Search (12 months, intensive)")
    print("0. Exit")
    
    choice = input("\nSelect example (0-5): ").strip()
    
    if choice == '1':
        example_1_basic_search()
    elif choice == '2':
        example_2_focused_search()
    elif choice == '3':
        example_3_programmatic_access()
    elif choice == '4':
        example_4_batch_queries()
    elif choice == '5':
        example_5_comprehensive_search()
    elif choice == '0':
        print("Exiting.")
    else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()