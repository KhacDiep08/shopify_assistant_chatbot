from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory
from langchain_core.runnables import RunnableLambda
from langchain_core.output_parsers import StrOutputParser

from LLM.response import generate_response_rag_stream, generate_response_rag  


from langchain.memory import ConversationBufferMemory
from langchain_core.messages import HumanMessage, AIMessage
from LLM.response import generate_response_rag


class ChatBot:
    def __init__(self, retriever, reranker_mod):
        self.memory = ConversationBufferMemory(return_messages=True)
        self.retriever = retriever
        self.reranker = reranker_mod

    def _format_chat_history(self, messages):
        formatted = []
        for msg in messages[-6:]:
            if isinstance(msg, HumanMessage):
                formatted.append(f"User: {msg.content}")
            elif isinstance(msg, AIMessage):
                formatted.append(f"Assistant: {msg.content}")
        return "\n".join(formatted)

    def ask(self, query: str, stream: bool = False):
        """
        Process query with optional streaming
        
        Args:
            query: User's question
            stream: If True, return generator for streaming
        """
        if not query or not isinstance(query, str):
            if stream:
                yield "Please provide a valid question."
                return
            return "Please provide a valid question."
        
        query = query.strip()
        if len(query) == 0:
            if stream:
                yield "Please ask a question about your Shopify store."
                return
            return "Please ask a question about your Shopify store."
        
        # Get chat history
        history = self.memory.load_memory_variables({})
        chat_history = self._format_chat_history(history.get("history", []))
        
        if stream:
            # Streaming mode
            full_response = ""
            for chunk in generate_response_rag_stream(
                query=query,
                retriever=self.retriever,
                reranker_mod=self.reranker,
                chat_history=chat_history,
                stream=True
            ):
                full_response += chunk
                yield chunk
            
            # Save to memory after streaming complete
            self.memory.save_context(
                {"input": query},
                {"output": full_response}
            )
        else:
            # Non-streaming mode (như cũ)
            response = generate_response_rag_stream(
                query=query,
                retriever=self.retriever,
                reranker_mod=self.reranker,
                chat_history=chat_history,
                stream=False
            )
            
            self.memory.save_context(
                {"input": query},
                {"output": response}
            )
            
            return response
    
    def clear_history(self):
        self.memory.clear()
    
    def get_conversation_length(self) -> int:
        history = self.memory.load_memory_variables({})
        messages = history.get("history", [])
        return len(messages) // 2