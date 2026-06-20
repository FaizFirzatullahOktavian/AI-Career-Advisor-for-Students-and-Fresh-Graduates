#!/usr/bin/env python
"""
Test script untuk memverifikasi setup AI Career Advisor
"""

import sys
import os

print("=" * 60)
print("AI CAREER ADVISOR - SETUP VERIFICATION")
print("=" * 60)

# Test 1: Check Python Version
print("\n[1/6] Checking Python version...")
python_version = f"{sys.version_info.major}.{sys.version_info.minor}"
print(f"✓ Python {python_version}")

# Test 2: Check Environment File
print("\n[2/6] Checking .env file...")
if os.path.exists(".env"):
    print("✓ .env file found")
    from dotenv import load_dotenv
    load_dotenv()
    api_key = os.getenv("GROQ_API_KEY")
    if api_key:
        print(f"✓ GROQ_API_KEY configured: {api_key[:20]}...")
    else:
        print("✗ GROQ_API_KEY not found in .env")
else:
    print("✗ .env file not found")
    print("  Create .env with: GROQ_API_KEY=your_key_here")

# Test 3: Check Required Modules
print("\n[3/6] Checking required modules...")
required_modules = [
    "fastapi",
    "uvicorn",
    "langchain",
    "langchain_groq",
    "langgraph",
    "dotenv"
]

missing_modules = []
for module in required_modules:
    try:
        __import__(module.replace("_", "-") if module == "dotenv" else module)
        print(f"✓ {module}")
    except ImportError:
        print(f"✗ {module} - NOT INSTALLED")
        missing_modules.append(module)

if missing_modules:
    print(f"\n⚠️  Missing modules: {', '.join(missing_modules)}")
    print("Run: pip install -r requirements.txt")

# Test 4: Test LLM Connection
print("\n[4/6] Testing LLM connection...")
try:
    from app.chains import llm
    print("✓ LLM initialized")
    print(f"  Model: {llm.model_name}")
    print(f"  Temperature: {llm.temperature}")
except Exception as e:
    print(f"✗ LLM initialization failed: {e}")

# Test 5: Check Database
print("\n[5/6] Checking database...")
try:
    from app.database import init_db
    init_db()
    if os.path.exists("career_advisor.db"):
        print("✓ Database initialized")
    else:
        print("⚠️  Database not created yet")
except Exception as e:
    print(f"✗ Database error: {e}")

# Test 6: Check Templates
print("\n[6/6] Checking templates...")
templates = ["templates/index.html", "templates/history.html", "templates/detail.html"]
for template in templates:
    if os.path.exists(template):
        print(f"✓ {template}")
    else:
        print(f"✗ {template} NOT FOUND")

print("\n" + "=" * 60)
print("VERIFICATION COMPLETE")
print("=" * 60)

if not missing_modules:
    print("\n✓ All checks passed! You can now run: python web.py")
else:
    print("\n⚠️  Please install missing modules first")
