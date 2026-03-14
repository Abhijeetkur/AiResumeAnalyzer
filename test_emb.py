from pydantic import ValidationError
from langchain_google_genai import GoogleGenerativeAIEmbeddings
import traceback

try:
    emb = GoogleGenerativeAIEmbeddings(model='models/text-embedding-004', google_api_key='dummy')
    print("Success with models/text-embedding-004")
except ValidationError as e:
    print("Validation error models/text-embedding-004:")
    print(e)
    
try:
    emb = GoogleGenerativeAIEmbeddings(model='text-embedding-004', google_api_key='dummy')
    print("Success with text-embedding-004")
except ValidationError as e:
    print("Validation error text-embedding-004:")
    print(e)
    
try:
    emb = GoogleGenerativeAIEmbeddings(model='models/embedding-001', google_api_key='dummy')
    print("Success with models/embedding-001")
except ValidationError as e:
    print("Validation error models/embedding-001:")
    print(e)
