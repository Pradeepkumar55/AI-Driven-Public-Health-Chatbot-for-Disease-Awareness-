import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv(".env")
api_key = os.getenv("GEMINI_API_KEY")

print(f"Key used: {api_key[:10]}...")

genai.configure(api_key=api_key)

try:
    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content("test")
    print("RESPONSE TEXT:", response.text)
except Exception as e:
    print("ERROR TYPE:", type(e))
    print("ERROR MESSAGE:", str(e))
