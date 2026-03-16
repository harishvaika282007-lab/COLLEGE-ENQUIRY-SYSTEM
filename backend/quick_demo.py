#!/usr/bin/env python3
"""Quick demo of chatbot with expanded 50+ FAQ knowledge base"""
import requests
import json

BASE_URL = 'http://localhost:5000/api'

queries = [
    'Tell me about CSE department and placements',
    'How do I get admission?',
    'What is the total fee for 4 years?',
    'Tell me about hostel facilities',
    'Which companies hire from your college?',
]

print("\n" + "="*70)
print("SECE AI CHATBOT - LIVE DEMONSTRATION")
print("="*70)
print("\nChatbot Status: ONLINE")
print("Knowledge Base: 50+ FAQs covering all college topics")
print("NLP Engine: Fuzzy matching + Synonym recognition + Intent detection\n")

for i, query in enumerate(queries, 1):
    try:
        print(f"\n--- Query {i} ---")
        print(f"You: {query}")
        
        response = requests.post(
            f'{BASE_URL}/advanced-chat',
            json={'message': query},
            timeout=5
        )
        data = response.json()
        
        if data.get('success'):
            answer = data.get('response', 'No response')[:250]
            print(f"\nBot: {answer}...")
            print(f"[Confidence: {data.get('confidence', 0):.1f}% | Intent: {data.get('intent', 'N/A')}]")
        else:
            print(f"Bot: Unable to answer (confidence too low)")
            
    except Exception as e:
        print(f"Error: {str(e)[:80]}")

print("\n" + "="*70)
print("Chatbot Demo Complete!")
print("="*70 + "\n")
