# 🛍️ Shopify QA Backend

Simple FastAPI backend with HTML test UI.

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Set API Key
```bash
# Windows PowerShell
$env:GEMINI_API_KEY = "your-api-key"

# Linux/Mac
export GEMINI_API_KEY="your-api-key"
```

### 3. Run Server
```bash
python main.py
```

Expected output:
```
============================================================
  Shopify QA Backend
============================================================

🚀 Server starting...
📍 http://localhost:8000
📖 API Docs: http://localhost:8000/docs
🧪 Test: http://localhost:8000/index.html
============================================================
```

### 4. Test API

#### Option 1: Web UI (Recommended)
Open browser: **http://localhost:8000/index.html**

Type your questions and get instant answers!

#### Option 2: API Docs
Visit: **http://localhost:8000/docs**

Interactive Swagger UI

#### Option 3: cURL
```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d "{\"message\": \"What is Shopify?\"}"
```

#### Option 4: Python
```python
import requests

response = requests.post(
    'http://localhost:8000/chat',
    json={'message': 'How to add products?'}
)

print(response.json()['response'])
```

## API Endpoints

### POST /chat
Send a message and get response

**Request:**
```json
{
  "message": "What is the pricing?",
  "conversation_id": "optional-id"
}
```

**Response:**
```json
{
  "response": "The basic plan...",
  "conversation_id": "auto-generated-id"
}
```

### GET /health
Check server status

### GET /docs
Interactive API documentation

## Files

- **main.py** - FastAPI server
- **index.html** - Web UI for testing
- **requirements.txt** - Dependencies

## Features

✅ Simple FastAPI backend  
✅ Beautiful HTML test UI  
✅ Multi-turn conversations  
✅ CORS enabled  
✅ Auto-reload supported  

## Troubleshooting

**Port 8000 already in use:**
```bash
python main.py --port 8001
```

**Import error:**
```bash
pip install -r requirements.txt
```

**Cannot connect:**
Make sure `main.py` is running

## Next Steps

1. ✅ Server running at http://localhost:8000
2. ✅ Test at http://localhost:8000/index.html
3. ✅ Integrate with your frontend
4. ✅ Deploy to production

Happy coding! 🚀
