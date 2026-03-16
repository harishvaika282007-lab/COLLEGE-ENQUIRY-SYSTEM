# 🧪 API Testing Guide - Sri Eshwar College Chatbot

## Quick Start - Test All Endpoints

This guide provides step-by-step instructions to test all 13 API endpoints of the Advanced AI Chatbot system.

---

## Prerequisites

1. **Server Running**
   ```bash
   cd backend
   python app.py
   ```
   Output should show: `Running on http://127.0.0.1:5000`

2. **Testing Tool Options**
   - PowerShell (Windows) - Use Invoke-WebRequest
   - curl (Linux/Mac) - Use curl command
   - Postman - Import collection
   - Python - Use requests library
   - Browser - For GET requests

---

## Testing with PowerShell (Windows)

### Setup (Run Once)
```powershell
$BaseUrl = "http://localhost:5000/api"
$Headers = @{"Content-Type" = "application/json"}
```

### 1. Health Check
```powershell
Invoke-WebRequest -Uri "$BaseUrl/health" -Method GET -UseBasicParsing | Select-Object -ExpandProperty Content
```

**Expected Response:**
```json
{"success": true, "status": "healthy", "faqs_loaded": 12}
```

---

### 2. Get All FAQs
```powershell
Invoke-WebRequest -Uri "$BaseUrl/faq" -Method GET -UseBasicParsing | Select-Object -ExpandProperty Content
```

**Expected Response:**
```json
{"success": true, "faqs": [...], "total": 12}
```

---

### 3. Basic Chat Endpoint
```powershell
$body = @{"message" = "What is the fee structure?"} | ConvertTo-Json
Invoke-WebRequest -Uri "$BaseUrl/chat" -Method POST -Headers $Headers -Body $body -UseBasicParsing | Select-Object -ExpandProperty Content
```

**Expected Response:**
```json
{
  "success": true,
  "response": "The B.Tech course costs ₹1.72 Lakhs per annum...",
  "confidence": 95.5,
  "intent": "FEES"
}
```

---

### 4. Advanced Chat Endpoint ⭐
```powershell
$body = @{"message" = "Tell me about B.Tech admission requirements"; "model" = "advanced"} | ConvertTo-Json
Invoke-WebRequest -Uri "$BaseUrl/advanced-chat" -Method POST -Headers $Headers -Body $body -UseBasicParsing | Select-Object -ExpandProperty Content
```

**Expected Response:**
```json
{
  "success": true,
  "response": "Here's comprehensive information:\n\n• To admission for B.Tech...",
  "confidence": 48.45,
  "intent": "ADMISSION",
  "answer_sources": 3,
  "follow_up_tips": ["You might also ask: What are the admission eligibility criteria..."]
}
```

---

### 5. Advanced Search
```powershell
$body = @{"query" = "placement opportunities"; "limit" = 5} | ConvertTo-Json
Invoke-WebRequest -Uri "$BaseUrl/advanced-search" -Method POST -Headers $Headers -Body $body -UseBasicParsing | Select-Object -ExpandProperty Content
```

**Expected Response:**
```json
{
  "success": true,
  "query": "placement opportunities",
  "total": 5,
  "results": [
    {
      "id": 6,
      "question": "What are the placement statistics for 2025?",
      "relevance_score": 38.04
    }
  ]
}
```

---

### 6. Intent Detection
```powershell
$body = @{"question" = "How much does B.Tech cost and are there scholarships available?"} | ConvertTo-Json
Invoke-WebRequest -Uri "$BaseUrl/intent-detection" -Method POST -Headers $Headers -Body $body -UseBasicParsing | Select-Object -ExpandProperty Content
```

**Expected Response:**
```json
{
  "success": true,
  "detected_intent": "FEES",
  "department": {
    "department": "Finance Office",
    "email": "finance@sece.edu.in"
  }
}
```

---

### 7. Question Analysis
```powershell
$body = @{"question" = "What is the highest placement package in 2025?"} | ConvertTo-Json
Invoke-WebRequest -Uri "$BaseUrl/question-analysis" -Method POST -Headers $Headers -Body $body -UseBasicParsing | Select-Object -ExpandProperty Content
```

**Expected Response:**
```json
{
  "success": true,
  "intent": "PLACEMENTS",
  "entities": {
    "numbers": ["2025"],
    "years": ["2025"],
    "terms": [],
    "location": []
  }
}
```

---

### 8. Related FAQs
```powershell
Invoke-WebRequest -Uri "$BaseUrl/related-faqs/6?limit=3" -Method GET -UseBasicParsing | Select-Object -ExpandProperty Content
```

**Expected Response:**
```json
{
  "success": true,
  "related_faqs": [...],
  "count": 1
}
```

---

### 9. Answer Quality
```powershell
$body = @{"question" = "What is the fee structure?"; "answer" = "The B.Tech course costs ₹1.72 Lakhs per annum"} | ConvertTo-Json
Invoke-WebRequest -Uri "$BaseUrl/answer-quality" -Method POST -Headers $Headers -Body $body -UseBasicParsing | Select-Object -ExpandProperty Content
```

**Expected Response:**
```json
{
  "success": true,
  "quality_score": 85.5,
  "quality_level": "High"
}
```

---

### 10. Model Comparison
```powershell
$body = @{"query" = "Tell me about B.Tech admission requirements"} | ConvertTo-Json
Invoke-WebRequest -Uri "$BaseUrl/compare-models" -Method POST -Headers $Headers -Body $body -UseBasicParsing | Select-Object -ExpandProperty Content
```

**Expected Response:**
```json
{
  "success": true,
  "standard_model": {
    "response": "I could not find...",
    "confidence": 0,
    "intent": "GENERAL"
  },
  "advanced_model": {
    "response": "Here's comprehensive information...",
    "confidence": 48.45,
    "intent": "ADMISSION"
  }
}
```

---

### 11. Suggestions Endpoint
```powershell
$body = @{"input" = "admission"; "limit" = 3} | ConvertTo-Json
Invoke-WebRequest -Uri "$BaseUrl/suggestions" -Method POST -Headers $Headers -Body $body -UseBasicParsing | Select-Object -ExpandProperty Content
```

**Expected Response:**
```json
{
  "success": true,
  "suggestions": [
    {
      "question": "What are the admission eligibility criteria for B.Tech...",
      "score": 89.2,
      "faq_id": 1
    }
  ]
}
```

---

### 12. Get Conversation History
```powershell
Invoke-WebRequest -Uri "$BaseUrl/history" -Method GET -UseBasicParsing | Select-Object -ExpandProperty Content
```

**Expected Response:**
```json
{
  "success": true,
  "history": [
    {
      "user_message": "...",
      "bot_response": "...",
      "timestamp": "2025-01-15T10:30:00"
    }
  ]
}
```

---

### 13. Clear History
```powershell
Invoke-WebRequest -Uri "$BaseUrl/clear-history" -Method POST -UseBasicParsing | Select-Object -ExpandProperty Content
```

**Expected Response:**
```json
{
  "success": true,
  "message": "Conversation history cleared"
}
```

---

## Testing Using curl (Linux/Mac)

### 1. Health Check
```bash
curl http://localhost:5000/api/health
```

### 2. Advanced Chat
```bash
curl -X POST http://localhost:5000/api/advanced-chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is the admission process?", "model": "advanced"}'
```

### 3. Intent Detection
```bash
curl -X POST http://localhost:5000/api/intent-detection \
  -H "Content-Type: application/json" \
  -d '{"question": "How much does it cost?"}'
```

### 4. Advanced Search
```bash
curl -X POST http://localhost:5000/api/advanced-search \
  -H "Content-Type: application/json" \
  -d '{"query": "placements", "limit": 5}'
```

---

## Testing Using Python

```python
import requests
import json

BASE_URL = "http://localhost:5000/api"

# Health Check
response = requests.get(f"{BASE_URL}/health")
print("Health:", response.json())

# Advanced Chat
data = {
    "message": "Tell me about placements",
    "model": "advanced"
}
response = requests.post(f"{BASE_URL}/advanced-chat", json=data)
print("Response:", response.json())

# Intent Detection
data = {"question": "What about fees?"}
response = requests.post(f"{BASE_URL}/intent-detection", json=data)
print("Intent:", response.json())

# Advanced Search
data = {"query": "admission", "limit": 5}
response = requests.post(f"{BASE_URL}/advanced-search", json=data)
print("Search Results:", response.json())
```

---

## Testing Using Postman

### Setup Collection

1. **Create New Collection** - "SECE Chatbot API"

2. **Add Requests:**

| Method | Endpoint | Body |
|--------|----------|------|
| POST | `{{base_url}}/advanced-chat` | `{"message": "What is admission?", "model": "advanced"}` |
| POST | `{{base_url}}/advanced-search` | `{"query": "placement", "limit": 5}` |
| POST | `{{base_url}}/intent-detection` | `{"question": "How much cost?"}` |
| GET | `{{base_url}}/health` | - |
| GET | `{{base_url}}/faq` | - |

3. **Set Environment Variable**
   ```
   base_url = http://localhost:5000/api
   ```

---

## Test Scenarios

### Scenario 1: Admission Query
```
Input: "What do I need to get admitted to B.Tech?"
Expected Endpoint: /api/advanced-chat
Expected Intent: ADMISSION
Expected Confidence: > 30%
Expected Sources: 2-3 FAQs combined
```

### Scenario 2: Fee Information
```
Input: "How much does it cost?"
Expected Endpoint: /api/intent-detection
Expected Intent: FEES
Expected Department: Finance Office
```

### Scenario 3: Placement Information
```
Input: "Tell me about placements and top recruiters"
Expected Endpoint: /api/advanced-chat
Expected Intent: PLACEMENTS
Expected Answer Sources: 2+
```

### Scenario 4: Search with Multiple Results
```
Input: "infrastructure facilities hostel"
Expected Endpoint: /api/advanced-search
Expected Results: 3-5 ranked FAQs
Expected Top Result: Infrastructure-related FAQ
```

---

## Performance Benchmarks

### Expected Response Times

| Endpoint | Expected Time | Max Acceptable |
|----------|---------------|-----------------|
| `/api/health` | <50ms | 100ms |
| `/api/chat` | 50-100ms | 200ms |
| `/api/advanced-chat` | 150-300ms | 500ms |
| `/api/advanced-search` | 100-200ms | 400ms |
| `/api/intent-detection` | 50-100ms | 200ms |
| `/api/question-analysis` | 80-150ms | 300ms |
| `/api/related-faqs/<id>` | 50-100ms | 200ms |
| `/api/answer-quality` | 100-150ms | 300ms |
| `/api/compare-models` | 200-350ms | 500ms |

---

## Error Handling Test Cases

### Test 1: Empty Message
```powershell
$body = @{"message" = ""} | ConvertTo-Json
Invoke-WebRequest -Uri "$BaseUrl/chat" -Method POST -Headers $Headers -Body $body -UseBasicParsing
```
**Expected:** `{"success": false, "error": "Empty message"}`

### Test 2: Invalid Endpoint
```powershell
Invoke-WebRequest -Uri "$BaseUrl/invalid-endpoint" -Method GET
```
**Expected:** 404 Not Found

### Test 3: Wrong Request Method
```powershell
Invoke-WebRequest -Uri "$BaseUrl/advanced-chat" -Method GET
```
**Expected:** 405 Method Not Allowed

### Test 4: Missing Required Field
```powershell
$body = @{"wrong_field" = "value"} | ConvertTo-Json
Invoke-WebRequest -Uri "$BaseUrl/intent-detection" -Method POST -Headers $Headers -Body $body -UseBasicParsing
```
**Expected:** `{"success": false, "error": "Missing required field"}`

---

## Automated Testing Script

### PowerShell Test Suite
```powershell
# Save as test-api.ps1

$BaseUrl = "http://localhost:5000/api"
$Headers = @{"Content-Type" = "application/json"}
$TestsPassed = 0
$TestsFailed = 0

function Test-Endpoint {
    param([string]$Name, [string]$Endpoint, [string]$Body, [string]$Method)
    
    try {
        if ($Method -eq "GET") {
            $response = Invoke-WebRequest -Uri $Endpoint -Method GET -UseBasicParsing
        } else {
            $response = Invoke-WebRequest -Uri $Endpoint -Method POST -Headers $Headers -Body $Body -UseBasicParsing
        }
        
        if ($response.StatusCode -eq 200) {
            Write-Host "✅ $Name" -ForegroundColor Green
            $global:TestsPassed++
        } else {
            Write-Host "❌ $Name (Status: $($response.StatusCode))" -ForegroundColor Red
            $global:TestsFailed++
        }
    } catch {
        Write-Host "❌ $Name (Error: $_)" -ForegroundColor Red
        $global:TestsFailed++
    }
}

# Run Tests
Write-Host "Starting API Tests..." -ForegroundColor Cyan

Test-Endpoint "Health Check" "$BaseUrl/health" "" "GET"

$chatBody = @{"message" = "What is the fee?"} | ConvertTo-Json
Test-Endpoint "Basic Chat" "$BaseUrl/chat" $chatBody "POST"

$advChatBody = @{"message" = "What is admission?"; "model" = "advanced"} | ConvertTo-Json
Test-Endpoint "Advanced Chat" "$BaseUrl/advanced-chat" $advChatBody "POST"

$searchBody = @{"query" = "placement"; "limit" = 5} | ConvertTo-Json
Test-Endpoint "Advanced Search" "$BaseUrl/advanced-search" $searchBody "POST"

$intentBody = @{"question" = "How much?"} | ConvertTo-Json
Test-Endpoint "Intent Detection" "$BaseUrl/intent-detection" $intentBody "POST"

Test-Endpoint "Get FAQs" "$BaseUrl/faq" "" "GET"

# Report
Write-Host "`n=== Test Results ===" -ForegroundColor Cyan
Write-Host "Passed: $TestsPassed" -ForegroundColor Green
Write-Host "Failed: $TestsFailed" -ForegroundColor Red
Write-Host "Total: $($TestsPassed + $TestsFailed)" -ForegroundColor Cyan
```

**Run it:**
```powershell
.\test-api.ps1
```

---

## Troubleshooting

### Server Connection Issues
```powershell
# Check if server is running
Test-NetConnection localhost -Port 5000

# Check services
Get-Process python | Where-Object {$_.ProcessName -like "*python*"}
```

### JSON Format Issues
```powershell
# Verify JSON syntax
$body = @{"message" = "test"} | ConvertTo-Json
$body | ConvertFrom-Json
```

### Missing FAQs
```powershell
# Get all FAQs to verify
Invoke-WebRequest -Uri "http://localhost:5000/api/faq" -Method GET -UseBasicParsing | Select-Object -ExpandProperty Content
```

---

## Success Checklist

- ✅ Server responds to `/api/health`
- ✅ All 11 endpoints return status 200
- ✅ Advanced chat provides confidence scores
- ✅ Intent detection correctly categorizes queries
- ✅ Search returns ranked results
- ✅ Error handling works correctly
- ✅ Response times within acceptable limits
- ✅ Frontend loads and sends messages

---

**All Tests Complete!** 🎉

Once all endpoints are verified working, the system is ready for production deployment.
