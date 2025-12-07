#!/usr/bin/env python3
"""Test OpenAI API directly"""
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv('OPENAI_API_KEY')
print(f"OpenAI Key: {api_key[:10]}...")

if not api_key:
    print("❌ No OpenAI API key found in .env")
    exit(1)

client = OpenAI(api_key=api_key)

try:
    print("🧪 Testing OpenAI API...")
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Say 'OpenAI is working!'"}
        ],
        max_tokens=20,
        timeout=10
    )
    
    print(f"✅ OpenAI response: {response.choices[0].message.content}")
    print("🎉 OpenAI API is working correctly!")
    
except Exception as e:
    print(f"❌ OpenAI error: {type(e).__name__}: {e}")