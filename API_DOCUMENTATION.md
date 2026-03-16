# Sri Eshwar College AI Chatbot - API Documentation

## Overview
This document provides comprehensive documentation for all available API endpoints in the SECE College Enquiry System. The system includes both basic chatbot endpoints and advanced NLP-powered AI endpoints for intelligent question-answering.

---

## Base URL
```
http://localhost:5000/api
```

---

## Key Features

### 1. **Basic Chat Endpoints**
- Simple Q&A functionality with FAQ matching
- Suitable for straightforward queries

### 2. **Advanced NLP Endpoints**
- Semantic similarity analysis
- Multi-factor relevance scoring
- Intent detection and routing
- Entity extraction
- Related FAQ discovery
- Answer quality evaluation
- Model comparison (Standard vs Advanced)

---

## API Endpoints

### 1. Basic Chat Endpoint
#### `POST /api/chat`
Send a message and receive a response from the standard chatbot.

**Request:**
```json
{
  "message": "What is the admission process?"
}
```

**Response:**
```json
{
  "success": true,
  "response": "To admission for B.Tech at Sri Eshwar College of Engineering...",
  "confidence": 0.75,
  "intent": "ADMISSION"
}
```

**Parameters:**
- `message` (string, required): The user's question

**Status Codes:**
- `200`: Success
- `400`: Empty message
- `500`: Server error

---

### 2. Advanced Chat Endpoint
#### `POST /api/advanced-chat`
Send a message and receive a comprehensive answer using the advanced NLP model.

**Request:**
```json
{
  "message": "What is the admission process?",
  "model": "advanced"
}
```

**Response:**
```json
{
  "success": true,
  "response": "Here's comprehensive information:\n\n• To admission for B.Tech...",
  "confidence": 41.31,
  "intent": "ADMISSION",
  "matched_faq_id": 1,
  "matched_faqs": [1, 12],
  "answer_sources": 3,
  "follow_up_tips": [
    "You might also ask: What are the admission eligibility criteria for B.Tech?"
  ]
}
```

**Parameters:**
- `message` (string, required): The user's question
- `model` (string, optional): "advanced" or "standard" - defaults to "advanced"

**Response Fields:**
- `success`: Operation status (boolean)
- `response`: The complete answer
- `confidence`: Confidence score (0-100)
- `intent`: Detected intent category
- `matched_faq_id`: Primary matched FAQ ID
- `matched_faqs`: List of related FAQ IDs
- `answer_sources`: Number of FAQs combined in answer
- `follow_up_tips`: Suggested follow-up questions

**Status Codes:**
- `200`: Success
- `400`: Empty message
- `500`: Server error

---

### 3. Advanced Search Endpoint
#### `POST /api/advanced-search`
Search FAQs with relevance ranking and detailed results.

**Request:**
```json
{
  "query": "placement opportunities",
  "limit": 5
}
```

**Response:**
```json
{
  "success": true,
  "query": "placement opportunities",
  "total": 5,
  "results": [
    {
      "id": 6,
      "question": "What are the placement statistics for 2025?",
      "answer": "Our placement statistics for 2025 are impressive...",
      "intent": "PLACEMENTS",
      "relevance_score": 38.04
    }
  ]
}
```

**Parameters:**
- `query` (string, required): Search query
- `limit` (integer, optional): Maximum results to return (default: 5)

**Status Codes:**
- `200`: Success
- `400`: Empty query
- `500`: Server error

---

### 4. Intent Detection Endpoint
#### `POST /api/intent-detection`
Analyze a question to detect its intent and route to appropriate department.

**Request:**
```json
{
  "question": "How much does B.Tech cost and are there scholarships available?"
}
```

**Response:**
```json
{
  "success": true,
  "question": "How much does B.Tech cost and are there scholarships available?",
  "detected_intent": "FEES",
  "department": {
    "department": "Finance Office",
    "email": "finance@sece.edu.in"
  }
}
```

**Intent Categories:**
- `ADMISSION` - Admissions and eligibility queries
- `FEES` - Fee structure and payment information
- `ACCREDITATION` - Accreditations and rankings
- `PLACEMENTS` - Placement statistics and opportunities
- `INFRASTRUCTURE` - Campus facilities and resources
- `GENERAL` - General inquiries

**Status Codes:**
- `200`: Success
- `400`: Empty question
- `500`: Server error

---

### 5. Question Analysis Endpoint
#### `POST /api/question-analysis`
Extract structured information from a question (intent, entities, preprocessing).

**Request:**
```json
{
  "question": "What is the highest placement package in 2025?"
}
```

**Response:**
```json
{
  "success": true,
  "question": "What is the highest placement package in 2025?",
  "intent": "PLACEMENTS",
  "preprocessed": "what is the highest placement package in 2025",
  "entities": {
    "numbers": ["2025"],
    "years": ["2025"],
    "terms": [],
    "location": []
  }
}
```

**Entity Types:**
- `numbers`: All numeric values found
- `years`: Years (2023-2025)
- `terms`: Educational terms (B.E, B.Tech, M.Tech, lateral)
- `location`: Geographic references

**Status Codes:**
- `200`: Success
- `400`: Empty question
- `500`: Server error

---

### 6. Related FAQs Endpoint
#### `GET /api/related-faqs/<faq_id>`
Get FAQs related to a specific FAQ for follow-up suggestions.

**Request:**
```
GET /api/related-faqs/6?limit=3
```

**Response:**
```json
{
  "success": true,
  "related_faqs": [
    {
      "id": 8,
      "question": "What are the major recruiters at SECE?",
      "answer": "Our major recruiters include...",
      "intent": "PLACEMENTS"
    }
  ],
  "count": 1
}
```

**Parameters:**
- `faq_id` (integer, required, in path): The FAQ ID to find related items
- `limit` (integer, optional, query param): Maximum results (default: 3)

**Status Codes:**
- `200`: Success
- `500`: Server error

---

### 7. Answer Quality Endpoint
#### `POST /api/answer-quality`
Evaluate the relevance/quality of an answer to a question.

**Request:**
```json
{
  "question": "What is the fee structure?",
  "answer": "The B.Tech course costs ₹1.72 Lakhs per annum"
}
```

**Response:**
```json
{
  "success": true,
  "question": "What is the fee structure?",
  "answer": "The B.Tech course costs ₹1.72 Lakhs per annum",
  "quality_score": 85.5,
  "quality_level": "High"
}
```

**Quality Levels:**
- `High` (score > 70): Highly relevant answer
- `Medium` (score 40-70): Partially relevant
- `Low` (score < 40): Low relevance

**Status Codes:**
- `200`: Success
- `400`: Missing question or answer
- `500`: Server error

---

### 8. Model Comparison Endpoint
#### `POST /api/compare-models`
Compare responses from standard and advanced models side-by-side.

**Request:**
```json
{
  "query": "Tell me about B.Tech admission requirements"
}
```

**Response:**
```json
{
  "success": true,
  "query": "Tell me about B.Tech admission requirements",
  "standard_model": {
    "response": "I could not find a specific answer...",
    "confidence": 0,
    "intent": "GENERAL"
  },
  "advanced_model": {
    "response": "Here's comprehensive information:\n\n• To admission...",
    "confidence": 48.45,
    "intent": "ADMISSION",
    "answer_sources": 3
  }
}
```

**Status Codes:**
- `200`: Success
- `400`: Empty query
- `500`: Server error

---

### 9. Health Check Endpoint
#### `GET /api/health`
Check if the server and chatbot are operating correctly.

**Response:**
```json
{
  "success": true,
  "status": "healthy",
  "faqs_loaded": 12
}
```

**Status Codes:**
- `200`: Server healthy
- `500`: Server error

---

### 10. FAQ List Endpoint
#### `GET /api/faq`
Get all available FAQs in the knowledge base.

**Response:**
```json
{
  "success": true,
  "faqs": [
    {
      "id": 1,
      "question": "What are the admission eligibility criteria for B.Tech at Sri Eshwar College?",
      "answer": "To admission for B.Tech...",
      "keywords": ["admission", "eligibility", "10+2", "B.Tech"],
      "intent": "ADMISSION"
    }
  ],
  "total": 12
}
```

**Status Codes:**
- `200`: Success
- `500`: Server error

---

### 11. Conversation History Endpoints

#### `GET /api/history`
Get conversation history.

**Response:**
```json
{
  "success": true,
  "history": [
    {
      "user_message": "What is the fee structure?",
      "bot_response": "The B.Tech course costs ₹1.72 Lakhs per annum",
      "timestamp": "2025-01-15T10:30:00"
    }
  ]
}
```

**Status Codes:**
- `200`: Success
- `500`: Server error

---

#### `POST /api/clear-history`
Clear the conversation history.

**Response:**
```json
{
  "success": true,
  "message": "Conversation history cleared"
}
```

**Status Codes:**
- `200`: Success
- `500`: Server error

---

## Advanced NLP Model Features

### Relevance Scoring Algorithm
The advanced NLP model uses a weighted combination of three factors:

```
Total Score = (45% × Semantic Similarity) + (35% × Keyword Overlap) + (20% × Intent Match)
```

- **Semantic Similarity**: Uses multiple text comparison techniques
  - Direct string similarity (SequenceMatcher)
  - Word overlap ratio
  - Longest common substring ratio

- **Keyword Overlap**: Measures matching keywords between query and FAQ

- **Intent Match**: Checks if query intent matches FAQ category

### Confidence Threshold
- Default threshold: 0.35 (35%)
- Answers with confidence below threshold trigger fallback responses
- Suggestions for rephrasing are provided

### Multi-FAQ Combining
When multiple relevant FAQs are found (score > threshold - 0.1), the system combines answers for comprehensive responses.

---

## Error Handling

All endpoints follow consistent error response format:

```json
{
  "success": false,
  "error": "Description of the error"
}
```

**Common Error Messages:**
- `"Empty message"` - POST request with empty message field
- `"Empty query"` - Search query is empty
- `"Empty question"` - Question parameter missing
- `"Server error"` - Internal server exception

---

## Best Practices

### 1. Query Formulation
- Use specific, clear language
- Include relevant keywords
- Be concise but descriptive
- Example: Instead of "Hi", use "What is the B.Tech fee?"

### 2. Error Handling
- Always check `success` field before using response data
- Implement user-friendly error messages
- Log API errors for debugging

### 3. Performance
- Cache FAQ list to reduce redundant requests
- Batch similar queries
- Implement client-side debouncing for input

### 4. Intent Routing
- Use intent detection to route to appropriate departments
- Provide department contact info from response
- Save time by automated department routing

---

## Example Usage Scenarios

### Scenario 1: Simple Query
```javascript
// User asks: "What is the fee structure?"
fetch('/api/chat', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({message: "What is the fee structure?"})
})
.then(res => res.json())
.then(data => console.log(data.response));
```

### Scenario 2: Complex Query with Advanced Model
```javascript
// Query with multiple intent signals
fetch('/api/advanced-chat', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({
    message: "Tell me about all aspects of studying at SECE",
    model: "advanced"
  })
})
.then(res => res.json())
.then(data => {
  console.log(`Confidence: ${data.confidence}%`);
  console.log(`Combined from ${data.answer_sources} sources`);
  console.log(data.response);
});
```

### Scenario 3: Intent-Based Routing
```javascript
// Identify intent for department routing
fetch('/api/intent-detection', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({question: user_question})
})
.then(res => res.json())
.then(data => {
  console.log(`Route to: ${data.department.department}`);
  console.log(`Email: ${data.department.email}`);
});
```

### Scenario 4: Search with Ranking
```javascript
// Full-text search with relevance ranking
fetch('/api/advanced-search', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({
    query: "placement packages salary offers",
    limit: 5
  })
})
.then(res => res.json())
.then(data => {
  data.results.forEach(faq => {
    console.log(`${faq.question} (Relevance: ${faq.relevance_score}%)`);
  });
});
```

---

## Version History

- **v2.0** (Current): Advanced NLP model with semantic analysis
  - 8 new API endpoints
  - Multi-factor relevance scoring
  - Entity extraction and intent detection
  - Model comparison functionality

- **v1.0**: Basic chatbot with FAQ matching
  - Simple Q&A functionality
  - Keyword-based matching
  - Conversation history

---

## Support & Contact

For questions or issues with the API:
- **Email**: admissions@sece.edu.in
- **Phone**: +91-XXXXX-XXXXX
- **Website**: www.sece.edu.in

---

## License

This API is provided by Sri Eshwar College of Engineering for internal and authorized use only.
