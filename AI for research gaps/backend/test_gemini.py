#!/usr/bin/env python3
"""Test Google Gemini API directly"""
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

api_key = os.getenv('GEMINI_API_KEY')
print(f"🔑 Gemini Key: {api_key[:15]}...")

if not api_key:
    print("❌ No Gemini API key found in .env")
    exit(1)

# Configure Gemini
genai.configure(api_key=api_key)

# Create model
model = genai.GenerativeModel('gemini-pro')

try:
    print("🧪 Testing Gemini API...")
    response = model.generate_content(
        "Say 'Gemini is working!'",
        generation_config={
            'temperature': 0.7,
            'max_output_tokens': 50,
        }
    )
    
    print(f"✅ Gemini response: {response.text}")
    print("🎉 Gemini API is working correctly!")
    
    # Test with a research prompt
    print("\n🧪 Testing research analysis prompt...")
    research_prompt = """Analyze this research data and identify gaps:
    Methods used: deep learning (25 papers), random forest (10 papers), svm (5 papers)
    Applications: healthcare (20), finance (15), education (5)
    Recent papers (2021+): 30 papers
    Identify 3 specific research gaps."""
    
    research_response = model.generate_content(
        research_prompt,
        generation_config={
            'temperature': 0.7,
            'max_output_tokens': 500,
        }
    )
    
    print(f"✅ Research analysis: {research_response.text[:200]}...")
    
except Exception as e:
    print(f"❌ Gemini error: {type(e).__name__}: {e}")