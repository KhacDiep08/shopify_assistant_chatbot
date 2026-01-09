from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import ChatOllama
import google.generativeai as genai
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.messages import HumanMessage, AIMessage
from LLM.response import generate_response_rag_stream
from LLM.router import routing_query
from LLM.fallback_response import fallback_response_generate

genai.configure(api_key="GEMINI_API_KEY")


class MultiTurnChatBot:
    def __init__(self, retriever, reranker_mod, llm_model="models/gemini-2.5-flash-lite"):
        self.message_history = ChatMessageHistory()
        self.retriever = retriever
        self.reranker = reranker_mod

        # Gemini rewrite model
        self.rewrite_model = genai.GenerativeModel(model_name=llm_model)

    def _retrieve_and_rerank(self, query: str):
        results_full = self.retriever.hybrid_search_RRF(query, top_k=60, k=60)
        results_reranked = self.reranker.rerank(query, results_full, top_n=10)
        return results_reranked
    
    def _get_chat_history_messages(self):
        messages = self.message_history.messages
        return messages[-6:] if len(messages) > 6 else messages
    
    def _format_chat_history(self, messages):
        formatted = []
        for msg in messages:
            if isinstance(msg, HumanMessage):
                formatted.append(f"User: {msg.content}")
            elif isinstance(msg, AIMessage):
                formatted.append(f"Assistant: {msg.content}")
        return "\n".join(formatted)
    
    def ask(self, query: str, stream: bool = False):
        """Main method: Process query with Multi-Turn RAG"""
        
        # Validate
        if not query or not isinstance(query, str) or not query.strip():
            if stream:
                yield "Please provide a valid question."
                return
            return "Please provide a valid question."
        
        query = query.strip()
        
        # ROUTING CHECK
        try:
            routing_result = routing_query(query)
            
            # Nếu query không hợp lệ (off-topic) -> trả về fallback response
            if int(routing_result) == 1:
                fallback_response = fallback_response_generate(query)
                
                # Lưu vào history
                self.message_history.add_user_message(query)
                self.message_history.add_ai_message(fallback_response)
                
                # ✅ FIX: Handle cả stream và non-stream mode
                if stream:
                    yield fallback_response
                    return
                else:
                    return fallback_response
                    
        except Exception as e:
            print(f"Routing error: {e}")
            # Nếu routing lỗi, tiếp tục xử lý bình thường
        
        # Query hợp lệ -> tiếp tục xử lý RAG bình thường
        
        # Get history
        chat_history_messages = self._get_chat_history_messages()
        chat_history_str = self._format_chat_history(chat_history_messages)
        
        if stream:
            full_response = ""
            for chunk in generate_response_rag_stream(
                query=query,
                retriever=self.retriever,
                reranker_mod=self.reranker,
                chat_history=chat_history_str,
                stream=True,
            ):
                full_response += chunk
                yield chunk
            
            # Lưu query GỐC
            self.message_history.add_user_message(query)
            self.message_history.add_ai_message(full_response)
        else:
            response = generate_response_rag_stream(
                query=query,
                retriever=self.retriever,
                reranker_mod=self.reranker,
                chat_history=chat_history_str,
                stream=False,
            )
            
            # Lưu query GỐC
            self.message_history.add_user_message(query)
            self.message_history.add_ai_message(response)
            
            return response