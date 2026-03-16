# 🚀 Quick Start Guide - SECE AI Chatbot

## 5-Minute Setup

### Step 1: Install Python Dependencies
```bash
cd "student enquiry system 2"
pip install -r requirements.txt
```

### Step 2: Start the Server
```bash
cd backend
python app.py
```

### Step 3: Open in Browser
Visit: **http://localhost:5000**

That's it! 🎉

---

## Testing the Chatbot

### Pre-loaded Test Queries

Try these questions in the chatbot:

1. **"What is the fee structure for B.Tech?"**
   - Expected: Complete fee information

2. **"Tell me about placements"**
   - Expected: 2025 placement statistics

3. **"Does SECE have NBA accreditation?"**
   - Expected: YES with accreditation details

4. **"What are the hostel facilities?"**
   - Expected: Hostel amenities description

5. **"What is the NIRF ranking?"**
   - Expected: 2024 NIRF ranking (201-300)

---

## Browser Console Commands (For Testing)

Open DevTools (F12) → Console and use:

```javascript
// Test a specific query
testChat("What is the fee structure?");

// Get conversation history
getHistory();

// Get all FAQs
getAllFAQs();
```

---

## Common Issues & Quick Fixes

| Issue | Solution |
|-------|----------|
| Port 5000 busy | Kill process or use: `python -m flask run --port 8000` |
| Module not found | Run: `pip install --upgrade -r requirements.txt` |
| JSON error in FAQs | Check `data/faq_data.json` syntax (use jsonlint.com) |
| CORS errors | Ensure Flask-CORS is installed |

---

## File Structure Quick Reference

```
📦 student enquiry system 2
 ├── 🐍 backend/
 │   ├── app.py              ← Start here
 │   └── chatbot.py          ← NLP logic
 ├── 🌐 frontend/
 │   ├── index.html          ← User interface
 │   ├── style.css           ← Styling
 │   └── script.js           ← Chat logic
 ├── 📊 data/
 │   └── faq_data.json       ← College info
 └── 📝 README.md            ← Full documentation
```

---

## Next Steps

1. **Customize College Info**: Edit `data/faq_data.json`
2. **Add More FAQs**: Add entries to the same JSON file
3. **Deploy**: Follow [DEPLOYMENT.md](DEPLOYMENT.md)
4. **Monitor**: Check conversation history via `/api/history`

---

## Key Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Main chat interface |
| `/api/chat` | POST | Send message to chatbot |
| `/api/suggestions` | POST | Get FAQ suggestions |
| `/api/faq` | GET | Get all FAQs |
| `/api/health` | GET | Server status |
| `/api/history` | GET | Conversation history |

---

## Need Help?

- 📖 Read the full [README.md](README.md)
- 🔧 Check [DEPLOYMENT.md](DEPLOYMENT.md) for production setup
- 💻 Open an issue on GitHub
- 📧 Contact: admissions@sece.edu.in

---

**Happy Chatting! 💬**
