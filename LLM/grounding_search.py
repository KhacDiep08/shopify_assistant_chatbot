import google.generativeai as genai

client = genai.Client(api_key = "AIzaSyADxHVvsw-ZlWcXg3ddZ_TJUjesKEqyPiU")

grounding_tool = types.Tool(
    google_search=types.GoogleSearch()
)

config = types.GenerateContentConfig(
    tools=[grounding_tool]
)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Who won the euro 2024?",
    config=config,
)

print(response.text)