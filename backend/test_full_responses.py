import requests
import json

base_url = 'http://localhost:5000/api'
test_queries = [
    'Tell me about CSE department placement packages',
    'How much is hostel accommodation for girls?',
    'Can I get a scholarship if I have good grades?',
    'What about internship opportunities?',
]

print('Testing Chatbot with Expanded Knowledge Base - FULL RESPONSES\n')
print('='*80)

for i, query in enumerate(test_queries, 1):
    try:
        response = requests.post(f'{base_url}/advanced-chat', json={'message': query}, timeout=5)
        data = response.json()
        print(f'\n--- TEST {i} ---')
        print(f'Query: {query}')
        print(f'Status: Success' if data.get('success') else 'Status: Failed')
        print(f'Confidence: {data.get("confidence", 0):.2f}%')
        print(f'Intent: {data.get("intent", "UNKNOWN")}')
        
        # Get the full answer
        if data.get('response'):
            answer = data.get('response')[:300]
            print(f'Answer:\n{answer}...\n')
        else:
            print(f'Full response object: {json.dumps(data, indent=2)}\n')
            
    except Exception as e:
        print(f'Test {i}: ERROR - {str(e)[:100]}\n')

print('='*80)
print('Testing Complete!')
