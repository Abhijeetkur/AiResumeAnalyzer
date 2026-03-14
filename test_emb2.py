import os
from google import genai
from google.genai import types
import sys

api_key = os.environ.get("GOOGLE_API_KEY", "dummy")
try:
    client = genai.Client(api_key=api_key)
    print("Testing RAW google-genai embed_content...")
    # List available models
    models = list(client.models.list())
    print([m.name for m in models if "embed" in m.name.lower()])
except Exception as e:
    print("Error listing models:", e)
    
