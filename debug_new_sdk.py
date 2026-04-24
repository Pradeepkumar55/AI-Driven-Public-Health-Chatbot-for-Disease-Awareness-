from google import genai
import os
from dotenv import load_dotenv

load_dotenv(".env")
api_key = os.getenv("GEMINI_API_KEY")

print(f"Testing with key: {api_key[:10]}...")

client = genai.Client(api_key=api_key)

try:
    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents="Hello"
    )
    print("SUCCESS:", response.text)
except Exception as e:
    print("ERROR TYPE:", type(e))
    print("ERROR MESSAGE:", str(e))
