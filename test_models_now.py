import os, time
from dotenv import load_dotenv
from google import genai

load_dotenv('.env')
api_key = os.getenv('GEMINI_API_KEY')
print('Key:', api_key[:15] + '...')

client = genai.Client(api_key=api_key)

models_to_try = ['gemini-2.0-flash', 'gemini-2.0-flash-001', 'gemini-2.5-flash']

for model in models_to_try:
    try:
        print(f'Testing {model}...')
        response = client.models.generate_content(model=model, contents='Say: working!')
        print(f'SUCCESS with {model}: {response.text[:80]}')
        break
    except Exception as e:
        err = str(e)
        print(f'FAILED {model}: {err[:120]}')
        time.sleep(2)
