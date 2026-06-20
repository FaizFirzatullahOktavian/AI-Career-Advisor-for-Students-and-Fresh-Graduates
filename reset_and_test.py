#!/usr/bin/env python
"""
Script untuk reset database dan test chat functionality
"""

import os
import sys

print("=" * 60)
print("DATABASE RESET & CHAT TEST")
print("=" * 60)

# Reset database
print("\n[1/4] Removing old database...")
if os.path.exists("career_advisor.db"):
    os.remove("career_advisor.db")
    print("✓ Database removed")
else:
    print("✓ No old database found")

# Reset chat history
print("\n[2/4] Removing chat history...")
if os.path.exists("chat_history.json"):
    os.remove("chat_history.json")
    print("✓ Chat history cleared")
else:
    print("✓ No chat history found")

# Initialize new database
print("\n[3/4] Initializing new database...")
try:
    from app.database import init_db
    init_db()
    print("✓ Database initialized")
except Exception as e:
    print(f"✗ Error: {e}")
    sys.exit(1)

# Test chat function
print("\n[4/4] Testing chat function...")
try:
    from app.chatbot import chat_with_ai

    print("  Sending test message...")
    response = chat_with_ai("Halo, siapa nama kamu?")

    if response and not response.startswith("Maaf"):
        print(f"✓ Chat working! Response: {response[:100]}...")
    elif response.startswith("Maaf"):
        print(f"⚠️  Error response: {response}")
    else:
        print(f"✗ No response received")

except Exception as e:
    print(f"✗ Chat error: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
print("DONE! You can now run: python web.py")
print("=" * 60)
