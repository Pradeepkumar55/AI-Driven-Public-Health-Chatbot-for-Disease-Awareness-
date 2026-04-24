import os
from google import genai
from dotenv import load_dotenv

load_dotenv(".env")
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

for model in ["gemini-1.5-flash-002", "gemini-1.5-flash-latest", "gemini-pro"]:
    print(f"Testing {model}...")
    try:
        response = client.models.generate_content(model=model, contents="Hello")
        print(f"SUCCESS with {model}: {response.text[:20]}...")
    except Exception as e:
        print(f"FAILED with {model}: {type(e).__name__} - {str(e)}")
