import os

from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("LLM_API_KEY")
if api_key is None:
    print("LLM_API_KEY is missing from .env")
else:
    print(f"Key loaded: {len(api_key)} characters")
