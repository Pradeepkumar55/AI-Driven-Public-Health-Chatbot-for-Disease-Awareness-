import os, traceback
from dotenv import load_dotenv
from google import genai

load_dotenv('.env')
api_key = os.getenv('GEMINI_API_KEY')

if not api_key:
    print('PROBLEM: API key is None!')
else:
    print(f'Key loaded: {api_key[:15]}...')
    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model='gemini-1.5-flash',
            contents='Say: API key is working!'
        )
        print('SUCCESS! API key is working.')
        print('Response:', response.text[:150])
    except Exception as e:
        print('ERROR TYPE:', type(e).__name__)
        print('ERROR:', str(e))
