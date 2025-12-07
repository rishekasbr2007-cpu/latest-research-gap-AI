#!/usr/bin/env python3
"""Test the Flask API directly"""
import requests
import json

print("🔍 Testing Flask API...")

try:
    # Test the API
    response = requests.post(
        'http://localhost:5000/api/analyze',
        json={'query': 'machine learning'},
        timeout=30
    )
    
    print(f"✅ Status Code: {response.status_code}")
    
    try:
        data = response.json()
        print(f"✅ Response parsed successfully")
        print(f"✅ Success field: {data.get('success', 'Not found')}")
        
        if data.get('error'):
            print(f"❌ Error: {data['error']}")
        
        if data.get('analysis'):
            analysis = data['analysis']
            print(f"\n📊 ANALYSIS RESULTS:")
            print(f"Query: {analysis.get('query', 'N/A')}")
            print(f"Total papers analyzed: {analysis.get('total_papers_analyzed', 0)}")
            
            gaps = analysis.get('gaps_analysis', {}).get('gaps', [])
            print(f"\n🔍 RESEARCH GAPS ({len(gaps)}):")
            for i, gap in enumerate(gaps, 1):
                print(f"{i}. {gap}")
            
            # Check if gaps are specific or generic
            if gaps:
                print(f"\n🎯 GAP ANALYSIS:")
                first_gap = gaps[0].lower()
                
                generic_keywords = ['more research', 'limited studies', 'lack of', 'need for', 'insufficient']
                is_generic = any(keyword in first_gap for keyword in generic_keywords)
                
                if is_generic:
                    print("⚠️  WARNING: Gaps appear to be GENERIC")
                    print(f"   First gap contains generic language")
                else:
                    print("✅ GOOD: Gaps appear to be SPECIFIC")
                    print(f"   Example: {gaps[0][:100]}...")
            else:
                print("❌ No gaps found")
                
        else:
            print("❌ No analysis data in response")
            
    except json.JSONDecodeError as e:
        print(f"❌ Failed to parse JSON: {e}")
        print(f"Response text: {response.text[:500]}")
        
except requests.exceptions.RequestException as e:
    print(f"❌ Request failed: {e}")
except Exception as e:
    print(f"❌ Unexpected error: {e}")