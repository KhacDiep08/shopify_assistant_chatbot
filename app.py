import os
from dotenv import load_dotenv
import gradio as gr
import json
import numpy as np
from LLM.conversation import MultiTurnChatBot as ChatBot
from RAG.retriever import Retriever
from RAG.reranker import RerankerModule
from pyngrok import ngrok, conf
from sentence_transformers import SentenceTransformer
import google.generativeai as genai

load_dotenv()

# INITIALIZE COMPONENTS
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

conf.get_default().auth_token = "365cifeQxKHGmadYQXwS2wqsCpO_2oPy8xjDiz62TG5mNATyT"

# Load chunks
file_path = "Chunked_file/chunks.json"

with open(file_path, "r", encoding="utf-8") as f:
    data = json.load(f)

# Load corpus
text = [chunk["content"] for chunk in data]

# Load embeddings
embedding_path = "embeddings.npy"
embeddings = np.load(embedding_path)

# Load model
model = SentenceTransformer("BAAI/bge-base-en-v1.5")


print("Loading components...")
retriever = Retriever(model=model)
retriever.set_data(data)
corpus = retriever.build_bm25(text)  # lấy corpus từ object
dimension = embeddings.shape[1]
retriever.build_faiss_index(np.array(embeddings))
reranker = RerankerModule()
chatbot_instance = ChatBot(retriever=retriever, reranker_mod=reranker)
print("Ready!")


# CHAT FUNCTIONS WITH STREAMING


def chat_streaming(message, history):
    """Streaming chat function"""
    if not message or not message.strip():
        yield history
        return
    
    try:
        # Show typing indicator
        yield history + [[message, "⏳ Generating response..."]]
        
        # Stream actual response
        partial_response = ""
        for chunk in chatbot_instance.ask(message, stream=True):
            partial_response += chunk
            yield history + [[message, partial_response]]
    
    except Exception as e:
        print(f"Error: {e}")
        yield history + [[message, "❌ Something went wrong. Please try again."]]

def clear():
    """Clear chat history"""
    chatbot_instance.clear_history()
    return []


# GRADIO INTERFACE


with gr.Blocks(title="ShopifyGPT") as demo:
    
    gr.Markdown("# 🛍️ Shopify Assistant")
    gr.Markdown("Ask me anything about managing your Shopify store!")
    
    chatbot = gr.Chatbot(
        height=500,
        show_copy_button=True
    )
    
    with gr.Row():
        msg = gr.Textbox(
            placeholder="Type your question here...",
            show_label=False,
            scale=4
        )
        send = gr.Button("Send", variant="primary", scale=1)
    
    clear_btn = gr.Button("Clear Chat")
    
    send.click(
        chat_streaming,  
        [msg, chatbot], 
        chatbot
    ).then(
        lambda: "", 
        None, 
        msg
    )
    
    msg.submit(
        chat_streaming,  
        [msg, chatbot], 
        chatbot
    ).then(
        lambda: "", 
        None, 
        msg
    )
    
    clear_btn.click(clear, None, chatbot)


# LAUNCH


if __name__ == "__main__":
    # Start ngrok tunnel
    '''public_url = ngrok.connect(7860)
    print(f"🌐 Public URL: {public_url}")'''
    
    demo.launch(
        server_port=7864,
        share=False
    )