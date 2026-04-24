import os
from google import genai
from dotenv import load_dotenv

load_dotenv(".env")
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

with open("test_final.txt", "w") as f:
    for model in ["gemini-1.5-flash", "gemini-2.0-flash"]:
        f.write(f"\n--- Testing {model} ---\n")
        try:
            response = client.models.generate_content(model=model, contents="Hello")
            f.write(f"SUCCESS: {response.text[:50]}\n")
        except Exception as e:
            f.write(f"FAILED: {type(e).__name__}\n")
            f.write(f"MESSAGE: {str(e)}\n")
            if hasattr(e, 'response') and e.response:
                f.write(f"RESPONSE JSON: {e.response.json()}\n")

print("Done")
