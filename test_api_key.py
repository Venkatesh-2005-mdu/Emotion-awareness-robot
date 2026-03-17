#!/usr/bin/env python
"""Test OpenAI API key validity"""

import os
from dotenv import load_dotenv
from openai import OpenAI

# Load .env
load_dotenv('.env')
api_key = os.getenv('OPENAI_API_KEY')

print(f"API Key Status:")
print(f"  Loaded: {bool(api_key)}")
print(f"  Length: {len(api_key) if api_key else 0}")

if api_key:
    print(f"  Starts: {api_key[:20]}...")
    print(f"  Format: {'✓ Valid format' if api_key.startswith('sk-proj-') else '✗ Invalid format'}")
    
    # Try to initialize the client
    try:
        client = OpenAI(api_key=api_key)
        print(f"\nTesting OpenAI API connection...")
        
        # Simple test - list models
        models = client.models.list()
        print(f"✓ API Key is VALID - can list models")
        print(f"  Available models: {len(list(models))}")
        
    except Exception as e:
        print(f"✗ API Key is INVALID or has restricted permissions")
        print(f"  Error: {str(e)[:200]}")
else:
    print("✗ No API key found in .env")
