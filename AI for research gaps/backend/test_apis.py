#!/usr/bin/env python3
"""
Test script to verify API keys and data fetching
"""
import os
import sys
from dotenv import load_dotenv

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_api_keys():
    """Test if API keys are loaded correctly"""
    print("🔍 Testing API Key Configuration...")
    
    # Load environment variables
    load_dotenv()
    
    # Import here to avoid circular imports
    from config import Config
    
    # Create config instance
    config = Config()
    
    # Print API key status
    print("\n📋 API Key Status:")
    print(f"   OpenAI API Key: {'✅ SET' if config.OPENAI_API_KEY else '❌ MISSING'}")
    if config.OPENAI_API_KEY:
        print(f"   OpenAI Key (first 10 chars): {config.OPENAI_API_KEY[:10]}...")
    
    print(f"   Springer API Key: {'✅ SET' if config.SPRINGER_API_KEY else '❌ MISSING'}")
    if config.SPRINGER_API_KEY:
        print(f"   Springer Key (first 10 chars): {config.SPRINGER_API_KEY[:10]}...")
    
    print(f"   Semantic Scholar API Key: {'✅ SET' if config.SEMANTIC_SCHOLAR_API_KEY else '⚠️  OPTIONAL (can work without)'}")
    
    return config  # Return the config instance, not just boolean

def test_data_fetching(config):
    """Test fetching data from APIs"""
    print("\n🔍 Testing Data Fetching...")
    
    from research_analyzer import ResearchAnalyzer
    analyzer = ResearchAnalyzer()
    test_query = "machine learning"
    
    print(f"\n📚 Searching for: '{test_query}'")
    
    # Test Springer - use config instance, not Config class
    if config.SPRINGER_API_KEY:
        print("\n1. Testing Springer API...")
        try:
            springer_papers = analyzer.search_springer(test_query, 3)
            print(f"   Found {len(springer_papers)} papers")
            if springer_papers:
                for i, paper in enumerate(springer_papers[:2], 1):
                    print(f"   Paper {i}: {paper.get('title', 'No title')}")
                    print(f"   Source: {paper.get('source', 'Unknown')}")
                    authors = paper.get('authors', [])
                    if authors:
                        print(f"   Authors: {', '.join(authors)[:50]}...")
        except Exception as e:
            print(f"   ❌ Error with Springer API: {e}")
    
    # Test Semantic Scholar
    print("\n2. Testing Semantic Scholar API...")
    try:
        ss_papers = analyzer.search_semantic_scholar(test_query, 3)
        print(f"   Found {len(ss_papers)} papers")
        if ss_papers:
            for i, paper in enumerate(ss_papers[:2], 1):
                print(f"   Paper {i}: {paper.get('title', 'No title')}")
                print(f"   Source: {paper.get('source', 'Unknown')}")
                authors = paper.get('authors', [])
                if authors:
                    print(f"   Authors: {', '.join(authors)[:50]}...")
    except Exception as e:
        print(f"   ❌ Error with Semantic Scholar API: {e}")
    
    # Test arXiv
    print("\n3. Testing arXiv API...")
    try:
        arxiv_papers = analyzer.search_arxiv_simple(test_query, 3)
        print(f"   Found {len(arxiv_papers)} papers")
        if arxiv_papers:
            for i, paper in enumerate(arxiv_papers[:2], 1):
                print(f"   Paper {i}: {paper.get('title', 'No title')}")
                print(f"   Source: {paper.get('source', 'Unknown')}")
                authors = paper.get('authors', [])
                if authors:
                    print(f"   Authors: {', '.join(authors)[:50]}...")
    except Exception as e:
        print(f"   ❌ Error with arXiv API: {e}")
    
    # Test comprehensive analysis
    print("\n4. Testing Comprehensive Analysis...")
    try:
        analysis = analyzer.generate_comprehensive_analysis(test_query)
        print(f"   Total papers analyzed: {analysis.get('total_papers_analyzed', 0)}")
        print(f"   Sample papers: {len(analysis.get('sample_papers', []))}")
        
        # Show sources
        sources = set(p.get('source', 'Unknown') for p in analysis.get('sample_papers', []))
        print(f"   Data sources: {', '.join(sources)}")
        
        return analysis
    except Exception as e:
        print(f"   ❌ Error with comprehensive analysis: {e}")
        # Return empty analysis structure
        return {
            'total_papers_analyzed': 0,
            'sample_papers': [],
            'research_gaps': [],
            'future_directions': []
        }

if __name__ == "__main__":
    print("=" * 60)
    print("API TEST SCRIPT")
    print("=" * 60)
    
    # Test API keys
    config = test_api_keys()
    
    # Check if at least one key is configured
    has_keys = config.OPENAI_API_KEY or config.SPRINGER_API_KEY
    
    if has_keys:
        print("\n✅ At least one API key is configured. Proceeding with data fetching test...")
        analysis = test_data_fetching(config)
        
        print("\n" + "=" * 60)
        print("TEST RESULTS SUMMARY")
        print("=" * 60)
        print(f"✅ API Keys: {'Configured' if has_keys else 'Missing'}")
        print(f"✅ Papers Found: {analysis.get('total_papers_analyzed', 0)}")
        
        sample_papers = analysis.get('sample_papers', [])
        if sample_papers:
            sources = set(p.get('source', 'Unknown') for p in sample_papers)
            print(f"✅ Data Sources: {len(sources)}")
        else:
            print(f"✅ Data Sources: 0")
        
        if analysis.get('total_papers_analyzed', 0) > 0:
            print("\n🎉 SUCCESS: Your API keys are working and fetching data!")
            print("\nTo see the data in your app:")
            print("1. Start your Flask app: python app.py")
            print("2. Go to: http://localhost:5000")
            print("3. Type a research query (e.g., 'machine learning')")
            print("4. Check if papers show with real author names and sources")
        else:
            print("\n⚠️  WARNING: No papers found. Check your API keys and internet connection.")
            print("\nTroubleshooting:")
            print("1. Make sure your .env file has correct API keys")
            print("2. Check internet connection")
            print("3. Verify API keys are valid and have sufficient credits")
    else:
        print("\n❌ No API keys configured!")
        print("\nPlease add API keys to your .env file:")
        print("1. Get OpenAI API key: https://platform.openai.com/api-keys")
        print("2. Get Springer API key: https://dev.springernature.com/")
        print("3. Create a .env file in the same directory as config.py with:")
        print("   OPENAI_API_KEY=your_key_here")
        print("   SPRINGER_API_KEY=your_key_here")
        print("   SEMANTIC_SCHOLAR_API_KEY=your_key_here (optional)")