# Shopify QA Assistant - Multi-Turn RAG Chatbot - This repository COPY from my Intern repo of company organization I did an internship.

A sophisticated AI-powered Shopify Q&A assistant built with **Retrieval-Augmented Generation (RAG)** and multi-turn conversation support. The system uses hybrid search (BM25 + FAISS) for intelligent document retrieval, re-ranking for precision, and Google Gemini 2.5 Flash for natural language generation.

## Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                   Shopify QA System Architecture                 │
└─────────────────────────────────────────────────────────────────┘

User Query
    ↓
[Frontend: index.html] (Real-time Chat UI)
    ↓
[FastAPI Backend: main.py]
    ↓
[Routing] ─────→ Valid? ─────→ No ─→ [Fallback Response]
(router.py)      └─ Yes ↓
                    ↓
            [Multi-Turn Conversation]
            (conversation.py)
                    ↓
        [Chat History Management]
                    ↓
            [Query Contextualization Check]
            (response.py)
                    ├─ If follow-up detected:
                    │  └→ Rewrite question with context
                    └─ If standalone:
                       └→ Use original query
                    ↓
        [Hybrid Retrieval] (retriever.py)
        ├─ BM25 Search (keyword-based)
        └─ FAISS Search (semantic)
                    ↓
         [Reciprocal Rank Fusion] (RRF)
         Combine both results
                    ↓
          [Re-ranking] (reranker.py)
          BAAI/bge-reranker-base
                    ↓
       [Prompt Generation + LLM]
       Google Gemini 2.5 Flash
                    ↓
    [Streaming Response] (SSE Format)
                    ↓
[Frontend: Real-time Display]
```

## Key Features

### 1. **Multi-Turn Conversation**
- Maintains chat history (last 6 messages)
- Context-aware responses
- Automatic conversation ID management
- Persistent conversation sessions

### 2. **Intelligent Query Understanding**
- **Query Routing**: Validates if question is Shopify-related
- **Contextualization**: Detects follow-up questions and rewrites them with context
  - Pronouns detection: "it", "that", "this"
  - Comparative words: "vs", "better than", "alternative"
  - Follow-up indicators: "also", "how about", "what about"
  - Short follow-ups: < 6 words with history

### 3. **Hybrid Retrieval System**
- **BM25**: Fast keyword-based search (30% weight)
- **FAISS**: Semantic similarity search (70% weight)
- **RRF**: Reciprocal Rank Fusion combines both scores
- Retrieves top 60 candidates, re-ranks to top 10

### 4. **Semantic Re-ranking**
- Uses BAAI/bge-reranker-base model
- Scores relevance of each chunk
- Filters by domain keywords (shopify, store, merchant, etc.)
- Ensures only high-quality context is used

### 5. **Real-time Streaming**
- Server-Sent Events (SSE) streaming
- Progressive response display
- Client-side markdown formatting
- Live chat UI updates

### 6. **Response Formatting**
- Markdown support: **bold**, lists, code
- Proper text wrapping and line breaks
- Rich HTML rendering on frontend
- Security: HTML sanitization to prevent XSS

## Architecture

### Backend (FastAPI)

**`backend/main.py`** - REST API Server
- FastAPI application on `localhost:8000`
- CORS enabled for all origins
- Two chat endpoints:
  - `POST /chat` - Non-streaming response (complete JSON)
  - `POST /chat/stream` - Streaming response (SSE format)
- Request validation with Pydantic models
- Conversation state management

**`backend/index.html`** - Web UI
- Single-page chat application
- Real-time response streaming
- Conversation history display
- Markdown parsing for responses

### Core Modules (Python)

#### RAG Pipeline

**`RAG/retriever.py`** - Hybrid Search Engine
```python
Retriever(model)
├─ bm25_search(query, top_k)        # Keyword search
├─ faiss_search(query, top_k)       # Semantic search
└─ hybrid_search_RRF(query, top_k)  # Combined search
```

**`RAG/reranker.py`** - Re-ranking Module
```python
RerankerModule(model="BAAI/bge-reranker-base")
├─ rerank(query, results, top_n)      # Score and sort
└─ filter_context(results, filters)   # Quality filtering
```

#### LLM Pipeline

**`LLM/conversation.py`** - Multi-Turn Chatbot
```python
MultiTurnChatBot(retriever, reranker_mod)
├─ ask(query, stream=False)           # Main entry point
├─ _get_chat_history_messages()       # Get last 6 messages
└─ _format_chat_history(messages)     # Format for prompt
```

**`LLM/response.py`** - Response Generation
```python
generate_response_rag_stream(
    query,
    retriever, 
    reranker_mod,
    chat_history="",
    stream=True
)
├─ needs_contextualization()          # Check if rewrite needed
├─ contextualize_question()           # Rewrite with context
├─ hybrid_search_RRF()                # Retrieve chunks
└─ model.generate_content()           # Call Gemini API
```

**`LLM/router.py`** - Query Router
- Classifies user input as valid (0) or invalid (1)
- Routes off-topic questions to fallback response
- Uses Gemini 2.5 Flash for classification

**`LLM/fallback_response.py`** - Fallback Handler
- Generates friendly responses for off-topic questions
- Explains bot capabilities
- Redirects to Shopify topics

#### Data Processing

**`LLM/format_context.py`** - Context Formatting
- Combines retrieved chunks into formatted prompt section
- Preserves chunk metadata and context

**`LLM/grounding_search.py`** - Web Search
- Optional: Search internet for additional context
- Augments RAG with latest information

### Data Files

**`Chunked_file/`** - Processed Documents
- `chunks.json` - Main knowledge base chunks
- Each chunk contains: content, context, metadata

**`embeddings.npy`** - Pre-computed Embeddings
- NumPy array of embeddings
- Corresponds to chunks in chunks.json
- Used for FAISS indexing

**`PreprocessFile/`** - Source Documents
- Raw markdown files from Shopify docs
- Cleaning and preprocessing intermediate files

**`Raw File/`** - Original Source
- Original Shopify documentation
- Multiple format variations

## Data Flow

### Query Processing Flow

```
1. User sends: "What is Shopify?"

2. VALIDATION
   ├─ Check if empty/invalid
   └─ Trim whitespace

3. ROUTING
   ├─ Is it Shopify-related? → Yes
   └─ Off-topic? → Return fallback response

4. CONTEXTUALIZATION CHECK
   ├─ Has chat history? → No
   ├─ Needs rewriting? → No
   └─ Use original query

5. RETRIEVAL
   ├─ BM25 search → top 30 keyword matches
   ├─ FAISS search → top 30 semantic matches
   └─ RRF fusion → top 60 combined results

6. RE-RANKING
   ├─ Score all 60 chunks
   ├─ Filter by domain keywords
   └─ Select top 10 highest quality

7. PROMPT CREATION
   ├─ System prompt: "You are ShopifyGPT..."
   ├─ Chat history: (empty for first message)
   ├─ Context: Formatted top 10 chunks
   └─ Query: "What is Shopify?"

8. LLM GENERATION
   ├─ Call Gemini 2.5 Flash
   ├─ Stream chunks as they arrive
   └─ Yield: "Shopify is a platform for..."

9. FRONTEND DISPLAY
   ├─ Real-time streaming
   ├─ Markdown formatting
   └─ Save to history

10. HISTORY SAVE
    ├─ Store user query
    └─ Store full response
```

### Multi-Turn Follow-up Flow

```
1. Second message: "How about pricing?"

2. CONTEXTUALIZATION CHECK
   ├─ Has chat history? → Yes
   ├─ Detected: comparative word "about"
   └─ Needs rewriting? → Yes

3. CONTEXT REWRITE (using Gemini)
   ├─ Input: "How about pricing?" + history
   ├─ Output: "What is Shopify pricing and plan costs?"
   └─ Use rewritten query for retrieval

4. Rest is same as step 5-10
```

## API Endpoints

### Health Check
```bash
GET /health
```
Response: `{"status": "healthy"}`

### Non-Streaming Chat
```bash
POST /chat
Content-Type: application/json

{
  "message": "What is Shopify?",
  "conversation_id": null
}
```
Response:
```json
{
  "response": "Shopify is a platform for...",
  "conversation_id": "abc123xyz"
}
```

### Streaming Chat
```bash
POST /chat/stream
Content-Type: application/json

{
  "message": "What is Shopify?",
  "conversation_id": "abc123xyz"
}
```
Response (Server-Sent Events):
```
data: {"type": "metadata", "conversation_id": "abc123xyz"}

data: {"type": "chunk", "content": "Shopify"}
data: {"type": "chunk", "content": " is "}
data: {"type": "chunk", "content": "a platform"}
...

data: {"type": "done", "full_response": "Shopify is a platform..."}
```

## Installation & Setup

### Prerequisites
- Python 3.9+
- pip or conda
- 2GB+ RAM
- Internet connection (for Gemini API)

### Step 1: Clone Repository
```bash
git clone <repo-url>
cd Shopify_QAs
```

### Step 2: Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### Step 3: Set Gemini API Key
```bash
# Windows PowerShell
$env:GEMINI_API_KEY = "your-api-key-here"

# Or create .env file
echo "GEMINI_API_KEY=your-api-key-here" > .env
```

### Step 4: Start Server
```bash
python main.py
```

Server will start on `http://localhost:8000`

## Usage

### Web UI
1. Open http://localhost:8000 in browser
2. Type your question
3. Watch response stream in real-time
4. Continue conversation - history is maintained

### cURL
```bash
# First message
curl -X POST http://localhost:8000/chat/stream \
  -H "Content-Type: application/json" \
  -d '{"message": "What is Shopify?"}'

# Follow-up (include conversation_id)
curl -X POST http://localhost:8000/chat/stream \
  -H "Content-Type: application/json" \
  -d '{"message": "Tell me about pricing", "conversation_id": "abc123xyz"}'
```

### Python
```python
import requests
import json

response = requests.post(
    "http://localhost:8000/chat/stream",
    json={"message": "What is Shopify?"},
    stream=True
)

for line in response.iter_lines():
    if line.startswith(b"data: "):
        data = json.loads(line[6:])
        if data['type'] == 'chunk':
            print(data['content'], end='', flush=True)
```

## Configuration

### Model Configuration

**Embedding Model** (in `backend/main.py`)
```python
model = SentenceTransformer("khacdiep2208/bge-base-en-v1.5-shopify-finetuned")
```
- Fine-tuned BGE model for Shopify domain
- 768-dimensional embeddings

**Re-ranking Model** (in `RAG/reranker.py`)
```python
FlagReranker("BAAI/bge-reranker-base")
```
- General-purpose re-ranker
- Ranks document relevance

**LLM Model** (in `LLM/conversation.py`)
```python
genai.GenerativeModel("models/gemini-2.5-flash-lite")
```
- Fast and efficient Gemini model
- Used for query rewriting and response generation

### Retrieval Parameters

In `LLM/response.py`:
```python
# Hybrid search configuration
results_full = retriever.hybrid_search_RRF(
    query, 
    top_k=5,      # Initial retrieval size
    k=60,         # Total candidates to RRF
    weight_bm25=0.3,    # BM25 contribution
    weight_faiss=0.7    # FAISS contribution
)

# Re-ranking configuration
results_reranked = reranker_mod.rerank(
    query,
    results_full,
    top_n=10      # Final context chunks
)
```

## Project Structure

```
Shopify_QAs/
├── backend/                      # FastAPI Server
│   ├── main.py                  # API endpoints
│   ├── index.html               # Web UI
│   ├── requirements.txt          # Python dependencies
│   ├── start.bat / start.sh      # Startup scripts
│   └── README.md                # Backend docs
│
├── LLM/                          # Language Model Pipeline
│   ├── conversation.py          # Multi-turn chatbot
│   ├── response.py              # Response generation
│   ├── router.py                # Query routing
│   ├── fallback_response.py      # Off-topic handler
│   ├── format_context.py         # Context formatting
│   ├── grounding_search.py       # Web search (optional)
│   └── __init__.py
│
├── RAG/                          # Retrieval-Augmented Generation
│   ├── retriever.py             # Hybrid search engine
│   ├── reranker.py              # Re-ranking module
│   ├── embedding.py             # Standard embeddings
│   ├── embedding_finetuned.py   # Fine-tuned embeddings
│   └── __init__.py
│
├── Chunked_file/                # Processed Knowledge Base
│   └── chunks.json              # Main documents
│
├── PreprocessFile/              # Data Processing
│   └── *.md                     # Cleaned documents
│
├── Raw File/                    # Original Source
│   └── *.md                     # Original docs
│
├── Notebook/                    # Jupyter Notebooks
│   ├── crawl_data.ipynb         # Data collection
│   ├── preprocess.ipynb         # Text preprocessing
│   ├── chunking.ipynb           # Document chunking
│   ├── pipeline.ipynb           # Full RAG pipeline
│   └── ...
│
├── embeddings.npy               # Pre-computed embeddings
├── .env                         # API keys (gitignored)
└── README.md                    # This file
```

## Performance Characteristics

### Latency
- **First response**: ~2-3 seconds (components loading + LLM generation)
- **Streaming chunks**: ~100-200ms per chunk
- **Total response time**: ~5-10 seconds (full response)

### Token Usage
- **Per query**: ~1000-2000 tokens input, ~500-1000 tokens output
- **Gemini Pricing**: ~$0.075 per 1M input tokens, ~$0.30 per 1M output tokens

### Memory Usage
- **Initial load**: ~800MB (models + embeddings + FAISS index)
- **Per conversation**: ~10-50KB (message history)

## Debugging & Logging

### Enable Debug Logs
Logs are automatically printed to stderr:

```
[INFER] Query: 'What is Shopify?'
[INFER] Has chat_history: False
[CONTEXTUALIZE] No history, skipping
[REWRITE] Not needed, using original query
[RETRIEVAL] Retrieved 10 reranked results from 60 total
```

### Server Console Output
```
Loading components...
[OK] Components loaded!
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Browser Console
- Check Network tab for SSE stream
- Check Console for JavaScript errors
- Network response should be `text/event-stream`

## Troubleshooting

### Issue: Server crashes on startup
**Solution**: Check Gemini API key
```bash
echo $env:GEMINI_API_KEY  # Windows
echo $GEMINI_API_KEY      # Linux/Mac
```

### Issue: Empty responses
**Possible causes**:
- Gemini API rate limited
- chunks.json not found
- embeddings.npy not found
- No matching context for query

**Solution**: Check file paths in `backend/main.py` startup

### Issue: Streaming not working
**Check**:
- Browser supports fetch API
- Server returns `text/event-stream` header
- No errors in browser console
- Network connection stable

### Issue: No debug logs visible
**Solution**: Logs go to stderr - capture both streams:
```bash
python main.py 2>&1  # Combine stdout and stderr
```

## Future Improvements

- [ ] WebSocket support for true real-time two-way communication
- [ ] Conversation persistence to database
- [ ] Response caching for common questions
- [ ] Rate limiting and authentication
- [ ] Multi-language support
- [ ] User feedback system for training
- [ ] Analytics and usage tracking
- [ ] Admin dashboard for knowledge base management

## Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| FastAPI | 0.104.1 | Web framework |
| Uvicorn | 0.24.0 | ASGI server |
| sentence-transformers | 5.1.2 | Embedding model |
| faiss-cpu | 1.12.0 | Vector search |
| rank-bm25 | 0.2.2 | Keyword search |
| FlagEmbedding | 1.2.8 | Re-ranking model |
| google-generativeai | 0.8.5 | Gemini API |
| langchain | 0.3.27 | Message history |
| pydantic | 2.5.0 | Data validation |

## License

This project is built for educational and commercial use.

## Author

Created as a comprehensive RAG chatbot for Shopify support and Q&A automation.

---

## Quick Start Cheat Sheet

```bash
# Installation
cd backend
pip install -r requirements.txt

# Set API key
$env:GEMINI_API_KEY = "your-key"

# Start server
python main.py

# Test in browser
# Open: http://localhost:8000

# Stop server
# Press: Ctrl+C
```

## Document Indexing

The system indexes Shopify documentation with the following structure:

**Chunk Schema**:
```json
{
  "content": "Full text of the chunk...",
  "context": "Where this came from (e.g., Products → Manage Products)",
  "metadata": {
    "source": "shopify_products.md",
    "section": "Manage Products",
    "page": 1
  }
}
```

**Total Knowledge Base**:
- ~1000+ Shopify documentation chunks
- Covers: Products, Orders, Themes, Apps, Payments, Shipping, Analytics
- Updated periodically with latest Shopify docs

## Advanced Topics

### Query Contextualization Examples

| Query | History | Needs Rewrite? | Rewritten To |
|-------|---------|---|---|
| "What is Shopify?" | None | ❌ No | (original) |
| "How about pricing?" | "What is Shopify?" | ✅ Yes | "What is Shopify pricing?" |
| "Tell me more" | "How to add products?" | ✅ Yes | "How to add products? Tell me more details." |
| "Are there alternatives?" | "What is Shopify?" | ✅ Yes | "Are there alternatives to Shopify?" |
| "What are the features?" | None | ❌ No | (original) |

### Hybrid Search Weights

The system uses RRF (Reciprocal Rank Fusion) to combine:
- **BM25** (30%): Fast keyword matching, good for specific terms
- **FAISS** (70%): Semantic understanding, good for concept matching

This balance ensures both precision (keywords) and recall (semantics).

### Response Prompt Structure

The prompt sent to Gemini follows this structure:

```
SYSTEM ROLE:
"You are ShopifyGPT, a friendly AI assistant..."

TASK:
"Answer the user's question using provided context"

RESPONSE GUIDELINES:
- Use context first
- Avoid making up details
- Provide structured answers
- Be friendly and business-focused
- Use practical examples

CONTEXT:
[Formatted top 10 chunks from RAG]

CHAT HISTORY (if available):
[Previous 6 messages for context]

CURRENT QUESTION:
[User's question]
```

This ensures consistent, high-quality responses grounded in real documentation.

---

**For questions or issues, refer to the inline code comments or check the logging output for detailed debugging information.**
