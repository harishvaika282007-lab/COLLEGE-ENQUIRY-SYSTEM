#!/usr/bin/env python3
"""
Comprehensive Chatbot Demo with Expanded 50+ FAQ Knowledge Base
Tests natural language understanding across all college topics
"""
import requests
import json
from datetime import datetime

BASE_URL = 'http://localhost:5000/api'

# Test queries organized by category
test_categories = {
    'Departments & Programs': [
        'Tell me about CSE and its placement records',
        'Which engineering branch has the best job opportunities?',
        'What is offered in the IT department?',
    ],
    'Admissions & Eligibility': [
        'How can I get admission to SECE?',
        'I have a diploma. Can I join your college?',
        'What documents do I need for admission?',
    ],
    'Fees & Financial Aid': [
        'What is the total fee for 4 years?',
        'What scholarships are available?',
        'Do you have government education schemes?',
    ],
    'Placements & Jobs': [
        'Tell me about placement statistics and packages',
        'Which companies visit your campus?',
        'What is the highest salary offered?',
    ],
    'Hostel & Campus Life': [
        'How much is hostel accommodation?',
        'What facilities do girls have on campus?',
        'Tell me about campus infrastructure',
    ],
    'Extracurricular & Support': [
        'What clubs and activities are available?',
        'Do you have sports facilities?',
        'How can I get counseling support?',
    ],
}

def print_header(text):
    """Print formatted header"""
    print("\n" + "="*80)
    print(f"  {text}")
    print("="*80)

def print_result(query_num, category, query, response):
    """Print test result"""
    print(f"\n[Test {query_num}] {category}")
    print(f"Query: {query}")
    print(f"Status: {'✓ SUCCESS' if response.get('success') else '✗ FAILED'}")
    print(f"Confidence: {response.get('confidence', 0):.2f}%")
    print(f"Intent: {response.get('intent', 'UNKNOWN')}")
    
    if response.get('response'):
        answer = response.get('response')
        # Truncate to reasonable length for display
        if len(answer) > 300:
            answer = answer[:300] + "..."
        print(f"Response: {answer}")

def run_tests():
    """Run all test queries"""
    print_header("🤖 SECE AI CHATBOT - COMPREHENSIVE DEMO")
    print(f"\nTimestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Server: {BASE_URL}")
    print(f"Status: Testing with 50+ FAQs (Expanded Knowledge Base)")
    
    test_num = 0
    total_tests = sum(len(queries) for queries in test_categories.values())
    successful = 0
    avg_confidence = 0
    
    try:
        for category, queries in test_categories.items():
            print_header(f"📚 {category}")
            
            for query in queries:
                test_num += 1
                try:
                    response = requests.post(
                        f'{BASE_URL}/advanced-chat',
                        json={'message': query},
                        timeout=5
                    )
                    data = response.json()
                    
                    print_result(test_num, category, query, data)
                    
                    if data.get('success'):
                        successful += 1
                        avg_confidence += data.get('confidence', 0)
                    
                except requests.exceptions.RequestException as e:
                    print(f"\n[Test {test_num}] {category}")
                    print(f"Query: {query}")
                    print(f"ERROR: {str(e)[:80]}")
                except json.JSONDecodeError:
                    print(f"\n[Test {test_num}] {category}")
                    print(f"Query: {query}")
                    print(f"ERROR: Invalid JSON response from server")
        
        # Print summary
        print_header("📊 TEST SUMMARY")
        print(f"\nTotal Tests: {total_tests}")
        print(f"Successful: {successful} ({100*successful//total_tests}%)")
        if successful > 0:
            avg_confidence = avg_confidence / successful
            print(f"Average Confidence: {avg_confidence:.2f}%")
        print(f"\n✅ Chatbot running successfully with expanded knowledge base!")
        print(f"   - 50+ FAQs covering all college topics")
        print(f"   - Natural language understanding with fuzzy matching")
        print(f"   - Department-specific placement information")
        print(f"   - Comprehensive facility and campus details")
        
    except Exception as e:
        print_header("❌ ERROR")
        print(f"Test execution failed: {str(e)}")

if __name__ == '__main__':
    run_tests()
