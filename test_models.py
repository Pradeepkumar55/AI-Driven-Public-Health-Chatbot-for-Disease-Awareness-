import os
from google import genai
from dotenv import load_dotenv

load_dotenv(".env")
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

models = ["gemini-1.5-flash-8b", "gemini-1.5-pro", "gemini-1.0-pro"]

for model in models:
    try:
        response = client.models.generate_content(model=model, contents="Hello")
        print(f"SUCCESS with {model}: {response.text[:20]}...")
    except Exception as e:
        print(f"FAILED with {model}: {type(e).__name__} - {str(e)}")
