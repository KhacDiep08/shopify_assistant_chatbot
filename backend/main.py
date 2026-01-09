import json
import numpy as np
import os
import sys
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional
from contextlib import asynccontextmanager
from sentence_transformers import SentenceTransformer
import google.generativeai as genai

load_dotenv()

# Add parent directory to path for imports
sys.path.insert(0, os.path.abspath(".."))

from LLM.conversation import MultiTurnChatBot as ChatBot
from RAG.retriever import Retriever
from RAG.reranker import RerankerModule

# MODELS

class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = Field(None)


class ChatResponse(BaseModel):
    response: str
    conversation_id: str


# APP SETUP

app = FastAPI(title="Shopify QA API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8000",
        "http://localhost:3000",
        "https://stupidbot.click",
        "https://www.stupidbot.click"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# GLOBAL STATE

class State:
    retriever = None
    reranker = None
    chatbot = None
    conversations = {}

state = State()

# STARTUP

@app.on_event("startup")
async def startup():
    """Load components on startup"""
    global state
    
    print("Loading components...")
    
    try:
        # Configure Gemini
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        genai.configure(api_key=api_key)
        
        # Load chunks
        with open("../Chunked_file/chunks.json", "r", encoding="utf-8") as f:
            data = json.load(f)
        
        # Load embeddings
        embeddings = np.load("../embeddings.npy")
        text = [chunk["content"] for chunk in data]
        
        # Load model & retriever
        model = SentenceTransformer("khacdiep2208/bge-base-en-v1.5-shopify-finetuned")
        state.retriever = Retriever(model=model)
        state.retriever.set_data(data)
        state.retriever.build_bm25(text)
        state.retriever.build_faiss_index(np.array(embeddings))
        
        # Load reranker & chatbot
        state.reranker = RerankerModule()
        state.chatbot = ChatBot(retriever=state.retriever, reranker_mod=state.reranker)
        
        print("[OK] Components loaded!")
    
    except Exception as e:
        print(f"[ERROR] Loading failed: {e}")


# ROUTES

@app.get("/")
def root():
    return {"status": "running", "docs": "/docs"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Chat endpoint"""
    
    if not request.message.strip():
        raise Exception("Message cannot be empty")
    
    # Get or create conversation
    conv_id = request.conversation_id
    if not conv_id or conv_id not in state.conversations:
        conv_id = str(hash(request.message))
        state.conversations[conv_id] = ChatBot(
            retriever=state.retriever,
            reranker_mod=state.reranker
        )
    
    chatbot = state.conversations[conv_id]
    response = chatbot.ask(request.message, stream=False)
    
    return ChatResponse(
        response=response,
        conversation_id=conv_id
    )


@app.post("/chat/stream")
async def chat_stream(request: ChatRequest):
    """Streaming chat endpoint"""
    
    if not request.message.strip():
        raise Exception("Message cannot be empty")
    
    # Get or create conversation
    conv_id = request.conversation_id
    if not conv_id or conv_id not in state.conversations:
        conv_id = str(hash(request.message))
        state.conversations[conv_id] = ChatBot(
            retriever=state.retriever,
            reranker_mod=state.reranker
        )
    
    chatbot = state.conversations[conv_id]
    
    async def response_generator():
        """Stream response chunks as SSE"""
        try:
            # Get streaming response
            response_stream = chatbot.ask(request.message, stream=True)
            
            # Send conversation ID first
            yield f"data: {json.dumps({'type': 'metadata', 'conversation_id': conv_id})}\n\n"
            
            # Stream response chunks
            full_response = ""
            for chunk in response_stream:
                if chunk:
                    full_response += chunk
                    # Send chunk as SSE
                    yield f"data: {json.dumps({'type': 'chunk', 'content': chunk})}\n\n"
            
            # Send completion signal
            yield f"data: {json.dumps({'type': 'done', 'full_response': full_response})}\n\n"
        
        except Exception as e:
            yield f"data: {json.dumps({'type': 'error', 'error': str(e)})}\n\n"
    
    return StreamingResponse(
        response_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no",
            "Connection": "keep-alive"
        }
    )


# MAIN

if __name__ == "__main__":
    import uvicorn
    
    print("\n" + "="*60)
    print("  Shopify QA Backend")
    print("="*60)
    print("\nServer starting...")
    print("http://localhost:8000")
    print("API Docs: http://localhost:8000/docs")
    print("Test: http://localhost:8000/index.html")
    print("="*60 + "\n")
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=False
    )
