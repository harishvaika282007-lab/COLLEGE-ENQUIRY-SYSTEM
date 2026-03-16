import requests
import json

base_url = 'http://localhost:5000/api'
test_queries = [
    'Tell me about CSE department placement packages',
    'What departments are available and which has best placements?',
    'How much is hostel accommodation for girls?',
    'Can I get a scholarship if I have good grades?',
    'What facilities are available in computer labs?',
    'How do I apply if I have a diploma background?',
    'Tell me about internship opportunities in top companies',
    'What is the NIRF ranking and accreditations?',
]

print('Testing Chatbot with Expanded Knowledge Base...\n')
print('='*70)

for i, query in enumerate(test_queries, 1):
    try:
        response = requests.post(f'{base_url}/advanced-chat', json={'message': query}, timeout=5)
        data = response.json()
        print(f'\nTest {i}: {query}')
        status = 'Success' if data.get('success') else 'Failed'
        print(f'Status: {status}')
        print(f'Confidence: {data.get("confidence", 0):.2f}%')
        print(f'Intent: {data.get("intent", "UNKNOWN")}')
        answer_preview = data.get("answer", "No answer")[:150]
        print(f'Answer Preview: {answer_preview}...')
    except Exception as e:
        print(f'Test {i}: ERROR - {str(e)[:50]}')

print('\n' + '='*70)
print('Testing Complete!')
