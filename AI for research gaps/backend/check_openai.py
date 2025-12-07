#!/usr/bin/env python3
"""Check OpenAI account status"""
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv('OPENAI_API_KEY')
print(f"🔑 API Key: {api_key[:15]}...")

if not api_key:
    print("❌ No API key found in .env")
    exit(1)

client = OpenAI(api_key=api_key)

try:
    print("📊 Checking account details...")
    
    # Method 1: Try to list models (requires minimal credits)
    models = client.models.list()
    print(f"✅ Can access {len(models.data)} models")
    
    # Method 2: Check billing (if available)
    try:
        usage = client.usage.retrieve()
        print(f"✅ Billing API accessible")
    except:
        print("ℹ️  Billing API not accessible")
        
    print("\n🎉 Your OpenAI API key is VALID!")
    print("The error was likely temporary rate limiting.")
    
except Exception as e:
    print(f"\n❌ Error: {type(e).__name__}")
    print(f"Message: {e}")
    
    if "quota" in str(e).lower() or "insufficient_quota" in str(e).lower():
        print("\n💡 SOLUTION NEEDED:")
        print("1. Go to: https://platform.openai.com/account/billing")
        print("2. Add payment method")
        print("3. Set up billing (free trial may have ended)")
        print("4. Add credits to your account")