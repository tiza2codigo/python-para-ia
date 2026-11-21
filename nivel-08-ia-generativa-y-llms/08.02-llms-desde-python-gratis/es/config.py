import os

from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("LLM_API_KEY")
if api_key is None:
    print("Falta LLM_API_KEY en el archivo .env")
else:
    print(f"Clave cargada: {len(api_key)} caracteres")
