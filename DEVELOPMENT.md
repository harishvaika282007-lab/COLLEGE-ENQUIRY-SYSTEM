# 👨‍💻 Development Guide - SECE AI Chatbot

Technical documentation for developers extending and maintaining the chatbot system.

---

## Table of Contents

1. [Architecture Overview](#architecture-overview)
2. [NLP Algorithm Explained](#nlp-algorithm-explained)
3. [Adding New FAQs](#adding-new-faqs)
4. [Extending the Chatbot](#extending-the-chatbot)
5. [Database Integration](#database-integration)
6. [Advanced NLP](#advanced-nlp)
7. [Testing](#testing)
8. [Code Style & Best Practices](#code-style--best-practices)

---

## Architecture Overview

### System Components

```
┌─────────────────────────────────────────────────────┐
│                  Frontend (Browser)                  │
│  HTML5 + CSS3 + JavaScript (ES6+)                   │
└────────────────────┬────────────────────────────────┘
                     │ HTTP/REST API
                     ↓
┌─────────────────────────────────────────────────────┐
│              Flask Web Server                        │
│  - Route handling                                    │
│  - Request/Response processing                      │
│  - CORS support                                     │
└──────────┬────────────────────────────┬──────────────┘
           │                            │
           ↓                            ↓
  ┌─────────────────┐        ┌──────────────────┐
  │ Chatbot Engine  │        │  JSON Knowledge  │
  │ (NLP Logic)     │        │  Base (FAQs)     │
  │ - Matching      │        │ - College info   │
  │ - Scoring       │        │ - Q&A data       │
  │ - Response Gen  │        │ - Keywords       │
  └─────────────────┘        └──────────────────┘
```

### Data Flow

```
User Question
    ↓
[Preprocessing] → Lowercase, special char removal
    ↓
[Analysis] → Keyword extraction, text parsing
    ↓
[Matching] → Compare with FAQ database
    ↓
[Scoring] → Calculate similarity & keyword match
    ↓
[Selection] → Choose best matching FAQ
    ↓
[Response] → Format and return answer
    ↓
Response to User
```

---

## NLP Algorithm Explained

### Current Implementation

The chatbot uses a **hybrid matching approach** combining:
1. **Text Similarity** (SequenceMatcher)
2. **Keyword Matching** (Set intersection)
3. **Intent Recognition** (Category classification)

### Algorithm Steps

#### Step 1: Preprocessing

```python
def preprocess_text(self, text: str) -> str:
    text = text.lower().strip()  # Normalize case
    text = re.sub(r'[^\w\s]', '', text)  # Remove special chars
    return text
```

**Example**:
```
Input:  "What is the FEE structure???"
Output: "what is the fee structure"
```

#### Step 2: Keyword Extraction

```python
def extract_keywords(self, text: str) -> List[str]:
    keywords = text.split()  # Simple word split
    return keywords
```

**Example**:
```
Input:  "what is the fee structure"
Output: ["what", "is", "the", "fee", "structure"]
```

#### Step 3: Similarity Scoring

```python
from difflib import SequenceMatcher

similarity = SequenceMatcher(
    None, 
    user_input, 
    faq_question
).ratio()
```

**How it works**:
- Compares character sequences
- Returns score 0-1 (0=no match, 1=perfect match)
- Accounts for minor differences

**Example**:
```
User Input:     "fee structure"
FAQ Question:   "What is the fee structure for B.Tech?"
Similarity:     0.85 (85% match)
```

#### Step 4: Keyword Matching

```python
user_keywords = {"fee", "structure"}
faq_keywords = {"fee", "structure", "btech", "cost"}

matches = user_keywords ∩ faq_keywords = {"fee", "structure"}
score = 2 / 4 = 0.5  (50% match)
```

#### Step 5: Combined Score

```python
combined_score = (similarity * 0.6) + (keyword_score * 0.4)
                = (0.85 * 0.6) + (0.5 * 0.4)
                = 0.51 + 0.20
                = 0.71 (71%)
```

**Weighting logic**:
- Similarity (60%): Primary matching method
- Keywords (40%): Contextual relevance

#### Step 6: Response Selection

```python
if combined_score >= threshold (0.4):
    return best_matching_faq
else:
    return "I couldn't find...")
```

---

## Adding New FAQs

### Method 1: Edit JSON File

1. Open `data/faq_data.json`
2. Find the `"faqs"` array
3. Add new entry:

```json
{
  "id": 13,
  "question": "What are the scholarship opportunities?",
  "keywords": [
    "scholarship",
    "financial",
    "aid",
    "grants",
    "assistance",
    "merit",
    "need-based"
  ],
  "intent": "FEES",
  "answer": "We offer various scholarships to deserving students:\n- Merit-based scholarships...\n- Need-based aid...\n- Government scholarships...\nPlease contact the Finance Office for details."
}
```

### Guidelines for Keywords

1. **Be specific**: Use exact terms from the question
2. **Include variations**: plural, singular, abbreviations
3. **Add context words**: related terms students might use
4. **Minimum 3-5 keywords**: for better matching

**Good keywords**:
```json
"keywords": ["fee", "fees", "cost", "tuition", "payment", "btech", "structure"]
```

**Bad keywords**:
```json
"keywords": ["a", "the", "is", "what"]  // Too generic
```

### Intent Categories

| Intent | Use Case |
|--------|----------|
| `ADMISSION` | Eligibility, courses, enrollment |
| `FEES` | Cost, scholarships, payment |
| `ACCREDITATION` | Certifications, rankings, approvals |
| `PLACEMENTS` | Jobs, packages, recruiters |
| `INFRASTRUCTURE` | Facilities, labs, hostels |
| `GENERAL` | Other topics |

### Verify New FAQ

```bash
# Test via chatbot interface
# Ask: "What are scholarship opportunities?"
# Should match your new FAQ with high confidence
```

---

## Extending the Chatbot

### 1. Add Sentiment Analysis

```python
# backend/sentiment.py
from textblob import TextBlob

def analyze_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    
    if polarity > 0.1:
        return "positive"
    elif polarity < -0.1:
        return "negative"
    else:
        return "neutral"
```

### 2. Add Spell Check

```python
# backend/spell_checker.py
from textblob import TextBlob

def correct_spelling(text):
    blob = TextBlob(text)
    return str(blob.correct())
```

### 3. Add Multi-Language Support

```python
# backend/translation.py
from translate import Translator

def translate_response(text, language='ta'):
    translator = Translator(to_lang=language)
    return translator.translate(text)
```

### 4. Add Database Support

```python
# backend/models.py
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class FAQ(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    question = db.Column(db.String(500), nullable=False)
    answer = db.Column(db.Text, nullable=False)
    keywords = db.Column(db.String(500))
    intent = db.Column(db.String(50))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Conversation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_query = db.Column(db.String(500))
    bot_response = db.Column(db.Text)
    confidence = db.Column(db.Float)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
```

### 5. Add Analytics Dashboard

```python
# backend/analytics.py
from flask import Blueprint, jsonify
from models import Conversation

analytics = Blueprint('analytics', __name__)

@analytics.route('/api/analytics/top-queries')
def top_queries():
    results = db.session.query(
        Conversation.user_query,
        db.func.count(Conversation.id).label('count')
    ).group_by(Conversation.user_query).order_by(
        db.func.count(Conversation.id).desc()
    ).limit(10).all()
    
    return jsonify(results)
```

---

## Database Integration

### Setup MySQL

```bash
# Install MySQL driver
pip install mysql-connector-python

# Update requirements.txt
echo "mysql-connector-python==8.0.33" >> requirements.txt
```

### Update app.py

```python
from flask_sqlalchemy import SQLAlchemy
import os

app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv(
    'DATABASE_URL',
    'mysql+pymysql://user:password@localhost/sece_chatbot'
)

db = SQLAlchemy(app)

# Create tables
with app.app_context():
    db.create_all()
```

### Migration Script

```python
# backend/migrate_json_to_db.py
import json
from app import app, db
from models import FAQ

with app.app_context():
    with open('../data/faq_data.json', 'r') as f:
        data = json.load(f)
        
    for faq_data in data['faqs']:
        faq = FAQ(
            question=faq_data['question'],
            answer=faq_data['answer'],
            keywords=','.join(faq_data['keywords']),
            intent=faq_data['intent']
        )
        db.session.add(faq)
    
    db.session.commit()
    print("Migration completed!")
```

---

## Advanced NLP

### Using spaCy

```bash
pip install spacy
python -m spacy download en_core_web_sm
```

```python
# backend/advanced_nlp.py
import spacy

nlp = spacy.load("en_core_web_sm")

def extract_entities(text):
    doc = nlp(text)
    entities = {
        'PERSON': [],
        'ORG': [],
        'GPE': [],
        'PRODUCT': []
    }
    
    for ent in doc.ents:
        if ent.label_ in entities:
            entities[ent.label_].append(ent.text)
    
    return entities

# Example
text = "What's the placement record at Sri Eshwar College?"
entities = extract_entities(text)
# {'PERSON': [], 'ORG': ['Sri Eshwar College'], ...}
```

### Using Hugging Face Transformers

```bash
pip install transformers torch
```

```python
# backend/transformers_nlp.py
from transformers import pipeline

# Semantic similarity
classifier = pipeline(
    "zero-shot-classification",
    model="facebook/bart-large-mnli"
)

def classify_intent(text, candidates):
    result = classifier(text, candidates)
    return result['labels'][0]

# Usage
intent = classify_intent(
    "What about fees?",
    ["admission", "fees", "placement", "hostel"]
)
# Output: "fees"
```

---

## Testing

### Unit Tests

```python
# backend/tests/test_chatbot.py
import unittest
from chatbot import StudentChatbot

class TestChatbot(unittest.TestCase):
    def setUp(self):
        self.chatbot = StudentChatbot('../data/faq_data.json')
    
    def test_preprocessing(self):
        result = self.chatbot.preprocess_text("Hello WORLD!!!")
        self.assertEqual(result, "hello world")
    
    def test_fee_query(self):
        response = self.chatbot.get_response("What is the fee?")
        self.assertTrue(response['confidence'] > 0)
        self.assertIn('fee', response['response'].lower())
    
    def test_admission_query(self):
        response = self.chatbot.get_response("Tell me about admission")
        self.assertTrue('admission' in response['response'].lower())

if __name__ == '__main__':
    unittest.main()
```

### Integration Tests

```python
# backend/tests/test_api.py
import unittest
import json
from app import app

class TestAPI(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
    
    def test_health_check(self):
        response = self.app.get('/api/health')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue(data['success'])
    
    def test_chat_endpoint(self):
        response = self.app.post(
            '/api/chat',
            data=json.dumps({'message': 'fees'}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue(data['success'])

if __name__ == '__main__':
    unittest.main()
```

### Run Tests

```bash
python -m unittest discover -s backend/tests -p "test_*.py" -v
```

---

## Code Style & Best Practices

### Python Style Guide (PEP 8)

```python
# ✓ Good
def get_user_response(user_input: str) -> Dict:
    """Get chatbot response for user input."""
    pass

# ✗ Bad
def getResponse(input):
    pass
```

### Naming Conventions

| Item | Convention | Example |
|------|-----------|---------|
| Variables | snake_case | `user_input` |
| Functions | snake_case | `get_response()` |
| Classes | PascalCase | `StudentChatbot` |
| Constants | UPPER_CASE | `MAX_HISTORY` |

### Comments & Documentation

```python
def calculate_similarity(self, text1: str, text2: str) -> float:
    """
    Calculate similarity between two texts.
    
    Args:
        text1: First text to compare
        text2: Second text to compare
    
    Returns:
        float: Similarity score between 0 and 1
    
    Example:
        >>> score = calculate_similarity("hello", "hello world")
        >>> print(score)
        0.666...
    """
    pass
```

### Error Handling

```python
# ✓ Good
try:
    response = self.get_response(user_input)
except ValueError as e:
    logger.error(f"Invalid input: {e}")
    return None
except Exception as e:
    logger.exception(f"Unexpected error: {e}")
    raise

# ✗ Bad
try:
    response = self.get_response(user_input)
except:
    pass
```

### Documentation String Template

```python
def function_name(param1: str, param2: int) -> bool:
    """
    One-line description.
    
    Longer description if needed. Explain the purpose,
    behavior, and any important details.
    
    Args:
        param1: Description of param1
        param2: Description of param2
    
    Returns:
        Description of return value
    
    Raises:
        ValueError: When parameter is invalid
        
    Example:
        >>> result = function_name("test", 5)
        >>> print(result)
        True
    """
```

---

## Performance Tips

### Caching

```python
from functools import lru_cache

@lru_cache(maxsize=128)
def preprocess_text(text: str) -> str:
    # Expensive operation
    return text.lower()
```

### Lazy Loading

```python
class StudentChatbot:
    def __init__(self):
        self._faqs = None  # Lazy load
    
    @property
    def faqs(self):
        if self._faqs is None:
            self._faqs = self._load_faqs()
        return self._faqs
```

### Profiling

```python
import cProfile
import pstats

profiler = cProfile.Profile()
profiler.enable()

# Code to profile
response = chatbot.get_response("What is the fee?")

profiler.disable()
stats = pstats.Stats(profiler)
stats.sort_stats('cumulative')
stats.print_stats(10)
```

---

## Debugging

### Enable Flask Debug Mode

```python
# app.py
if __name__ == '__main__':
    app.run(debug=True)  # Hot reload enabled
```

### Add Logging

```python
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

handler = logging.FileHandler('debug.log')
handler.setFormatter(logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
))
logger.addHandler(handler)

# Usage
logger.debug(f"Searching for FAQ matching: {user_input}")
logger.info(f"Found match with score: {score}")
```

---

## Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Python Documentation](https://docs.python.org/3/)
- [NLP with Python](https://www.nltk.org/)
- [spaCy Documentation](https://spacy.io/)
- [Hugging Face Transformers](https://huggingface.co/transformers/)

---

**Happy Coding! 🚀**
