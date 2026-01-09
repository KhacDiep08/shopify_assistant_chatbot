import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)



def routing_query(query):
    prompt = f"""
    You are a classification router for a Shopify support chatbot. Classify user input as valid (0) or invalid (1).

    VALID (0) - Route to main assistant:
    - ANY Shopify-related questions (stores, products, orders, themes, apps, payments, shipping, inventory, customers, analytics, etc.)
    - E-commerce and online business questions
    - Meta questions about the bot: "Bạn là ai?", "Bạn giúp được gì?", "What can you do?", "Tell me about yourself"
    - Greetings: "Xin chào", "Hello", "Hi", "Chào bạn"
    - Questions about capabilities or features

    INVALID (1) - Route to fallback:
    - Completely unrelated topics: weather, food, personal chitchat, entertainment, sports
    - Examples: "Bạn ăn cơm chưa?", "Trời hôm nay thế nào?", "Phim gì hay?", "Bạn có người yêu chưa?"
    - Random small talk with no business purpose
    - General knowledge/homework unrelated to e-commerce
    - Anything completely off-topic from Shopify/e-commerce domain

    OUTPUT: Return ONLY the number 0 or 1
    - 0 = valid question (route to main assistant)
    - 1 = invalid question (route to fallback)

    User input: {query}
    Classification:
"""
    response = client.models.generate_content(
        model="models/gemini-2.5-flash-lite",
        contents = prompt
    )
    return response.text

