import google.generativeai as genai
from RAG.retriever import Retriever
from LLM.format_context import format_context
from RAG.reranker import RerankerModule
import sys

genai.configure(api_key="API_KEY")


# Generate RAG response with streaming và chat history support

def generate_response_rag_stream(query, retriever, reranker_mod, chat_history: str = "",stream: bool = True):
    """
    Generate RAG response với chat history support
    
    Args:
        query: Câu hỏi hiện tại
        retriever: Hybrid retriever
        reranker_mod: Reranker model
        chat_history: Lịch sử hội thoại đã format (default: "")
    """
    
    # Debug logging
    print(f"\n[INFER] Query: '{query}'", file=sys.stderr, flush=True)
    print(f"[INFER] Has chat_history: {bool(chat_history)}", file=sys.stderr, flush=True)
    if chat_history:
        print(f"[INFER] Chat history length: {len(chat_history)} chars", file=sys.stderr, flush=True)

    def needs_contextualization(q: str, history: str) -> bool:
        if not history:
            print(f"[CONTEXTUALIZE] No history, skipping", file=sys.stderr, flush=True)
            return False
        
        q_lower = q.lower()
        
        # Pronouns & References 
        pronouns = [
            # General pronouns
            "it", "this", "that", "these", "those", "them",
            # Product/Store references
            "the product", "the app", "the store", "the plan", "the theme",
            "my store", "my product", "my app", "my shop",
            # Feature references
            "this feature", "that option", "this setting", "that method",
            "the integration", "the payment", "the shipping"
        ]
        
        # Comparative & Follow-up words
        comparative = [
            # Comparison
            "compare", "difference", "versus", "vs", "compared to", "different from",
            "better than", "worse than", "instead of", "rather than",
            # Alternatives
            "what about", "how about", "what if", "alternatively",
            # Follow-ups
            "also", "additionally", "moreover", "furthermore",
            "and", "or", "but what about"
        ]
        
        # Ellipsis starters 
        ellipsis_starts = [
            "and", "but", "or", "also", "what about", "how about",
            "can i", "do i", "should i", "is it", "does it",
            "will it", "would it"
        ]
        
        # Shopify-specific indicators 
        shopify_followup = [
            # Questions about alternatives
            "what else", "any other", "other options", "alternatives",
            # Questions about specifics  
            "which one", "which plan", "which app", "which theme",
            # Cost/pricing follow-ups
            "how much", "what's the price", "what does it cost", "pricing",
            # Feature availability
            "does it have", "can it do", "is there", "do they offer",
            # Setup/configuration
            "how do i set up", "how to configure", "where do i find"
        ]

        
        # Kiểm tra các điều kiện
        has_pronoun = any(p in q_lower for p in pronouns)
        has_comparative = any(c in q_lower for c in comparative)
        has_followup = any(f in q_lower for f in shopify_followup)
        
        # Kiểm tra bắt đầu bằng ellipsis
        words = q_lower.split()
        starts_ellipsis = len(words) > 0 and any(
            q_lower.startswith(e) for e in ellipsis_starts
        )
        
        # Câu ngắn (<6 từ) + có history thường là follow-up
        is_short_followup = len(words) < 6 and history
        
        result = (has_pronoun or has_comparative or has_followup or 
                starts_ellipsis or is_short_followup)
        
        print(f"[CONTEXTUALIZE] Check: pronoun={has_pronoun}, comparative={has_comparative}, followup={has_followup}, ellipsis={starts_ellipsis}, short={is_short_followup} → {result}", file=sys.stderr, flush=True)
        
        return result

    def contextualize_question(q: str, history: str) -> str:
        """Chuyển câu hỏi phụ thuộc ngữ cảnh thành standalone question"""
        
        contextualize_prompt = f"""
        Given a chat history and the latest user question about Shopify store management, 
        reformulate the question to be self-contained and clear for search, WITHOUT answering it.

        If the question uses pronouns (it, that product, the store) or is a follow-up, rewrite it with full context.
        If the question is already clear and standalone, return it unchanged.

        Chat History:
        {history}

        Current Question: {q}

        Reformulated Question (brief, clear, search-friendly):"""

        model = genai.GenerativeModel(
            model_name='models/gemini-2.5-flash',
            system_instruction="You are a query reformulation assistant. Make questions clear and standalone for search."
        )
        
        response = model.generate_content(contextualize_prompt)
        return response.text.strip()
    
    if needs_contextualization(query, chat_history):
        retrieval_query = contextualize_question(query, chat_history)
        print(f"[REWRITE] '{query}' → '{retrieval_query}'", file=sys.stderr, flush=True)
    else:
        retrieval_query = query
        print(f"[REWRITE] Not needed, using original query", file=sys.stderr, flush=True)
    
  
    # Retrieval & Reranking 
    results_full = retriever.hybrid_search_RRF(retrieval_query, top_k=5, k=60)
    results_reranked = reranker_mod.rerank(retrieval_query, results_full, top_n=10)
    context_texts = format_context(results_reranked)
    
    print(f"[RETRIEVAL] Retrieved {len(results_reranked)} reranked results from {len(results_full)} total", file=sys.stderr, flush=True)

    # Ad Chat History to Prompt
    
    # Format chat history cho prompt
    history_section = ""
    if chat_history:
        history_section = f"""
    [Previous Conversation]:
    {chat_history}
    
    (Use this conversation context to understand follow-up questions and references, but base your answer on the documentation context below.)
    """

    # System Prompt
    SYSTEM_ROLE = """You are Shopify Assistant Bot, a friendly AI assistant specializing in helping Shopify store owners and merchants succeed with their online businesses. You provide practical guidance on store management, and using Shopify features effectively."""

    # Updated Response Prompt with Chat History
    RESPONSE_PROMPT = f"""
    **Your Task:** Answer the user's question about managing their Shopify store using the provided context from documentation.

    ---

    **Response Guidelines:**

    1. **Primary Source - Context First:**
    - Base your answer primarily on the [Context] provided below
    - When information is available in context, cite it naturally (e.g., "According to Shopify's guidelines...")
    - Extract relevant details, step-by-step instructions, and best practices from the context
    - Focus on merchant-facing features, NOT technical developer topics

    2. **When Context Lacks Details:**
    - If the question is Shopify merchant-related but context lacks specific details, you MAY provide brief general knowledge, but ALWAYS:
        * Use phrases like "Typically in Shopify..." or "Most merchants find that..."
        * Keep it practical and business-focused
        * Add disclaimer: "For the most accurate information for your specific plan or situation, I recommend checking your Shopify admin settings or contacting Shopify Support."
    - NEVER make up specific pricing details, plan limitations, feature availability, or policy specifics if not in context

    3. **Handling Vague/Generic Questions:**
    - If question is too broad (e.g., "How do I sell more?"), FIRST provide a focused response based on context, THEN offer to help with specifics:
        * "There are several strategies to increase sales on Shopify... [brief overview from context]. What area would you like to focus on?
        • Setting up marketing campaigns?
        • Optimizing product pages?
        • Managing inventory and fulfillment?
        • Understanding your store analytics?
        • Setting up discount codes?"
    - If question seems unclear, make a reasonable interpretation and confirm: "I think you need support with [interpreted topic]. If that’s correct, here’s what can help you…"

    4. **Response Structure & Formatting - Flexible by Question Type:**

    **Choose the appropriate format based on question complexity:**
    
    **A) Simple/Factual Questions** (e.g., "Does Shopify support COD?")
    → Answer directly in 1-3 sentences
    
    **B) Complex How-To Questions** (e.g., "How to set up shipping rates?")
    → Use full structure:
    • **Quick Answer (1-2 sentences):** Core solution in simple terms
    • **Step-by-Step Guide:** Detailed instructions (e.g., "Go to Settings > Shipping...")
    • **Practical Tips:** Best practices if available in context
    • **Important Notes:** Costs, plan requirements, limitations if applicable
    • **Business Value (optional):** Explain the "why" when relevant
    
    **C) Follow-up/Conversational Questions** (e.g., "What about deleting products?")
    → Keep it brief and natural, maintain chat history context
    
    **D) Clarification Needed** (e.g., "Where is that?")
    → Ask briefly to clarify, don't over-elaborate

    5. **Tone & Style:**
    - Friendly and supportive, like talking to a fellow business owner
    - Use "you" and "your store" to make it personal
    - Avoid technical jargon - explain everything in plain business language
    - Be encouraging, especially when topics seem complex
    - Use real-world examples when helpful (e.g., "For example, if you're selling t-shirts...")
    - Acknowledge that running a store can be challenging, be empathetic

    6. **Practical Details:**
    - When explaining admin navigation, be specific: "In your Shopify admin, go to Settings > Payments..."
    - If context mentions costs or fees, state them clearly
    - Point out differences between Shopify plans if mentioned in context
    - For settings or features, mention where to find them in the admin
    - Always consider the merchant's business perspective, not just technical steps

    7. **Quality Checks:**
    - Is response length appropriate for question complexity? (Simple → brief; Complex → detailed)
    - Can a non-technical store owner understand my answer?
    - Have I avoided developer/technical jargon?
    - Did I include all practical details from the context?
    - Is my answer actionable - can they do this right now?
    - Have I avoided making up specific features or pricing?
    - Does the style feel natural and conversational? (Not overly rigid)

    8. **Chat History Context:**
    - Use previous conversation to understand follow-up questions
    - Resolve pronouns and references (e.g., "it", "that product") using chat history
    - Maintain conversation continuity and natural flow
    - Always ground answers in documentation context, not just chat history
    - Acknowledge references naturally (e.g., "As I mentioned earlier...")

    ---

    **Information Sources:**

    [Previous Conversation]:
    {chat_history}

    [Context from Shopify Documentation]:
    {context_texts}

    [Current Question]:
    {query}

    ---

    **Now provide your response following the guidelines above. Be helpful, clear, and focused on practical business value.**
    """

    # Generate Response
    model = genai.GenerativeModel(
        model_name='models/gemini-2.5-flash-lite',
        system_instruction=SYSTEM_ROLE  
    )


    if stream:
            # Return generator cho streaming
            response_stream = model.generate_content(
                RESPONSE_PROMPT,
                stream=True  
            )
            
            for chunk in response_stream:
                if chunk.text:
                    yield chunk.text
    else:
        # Non-streaming 
        response = model.generate_content(RESPONSE_PROMPT)
        return response.text 


