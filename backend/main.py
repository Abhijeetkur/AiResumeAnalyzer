from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import Dict
import sys
import os

# Add the parent directory to sys.path so we can import from `utils`
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.pdf_extractor import extract_text_from_pdf
from utils.ai_analyzer import analyze_resume

app = FastAPI(title="AI Resume Analyzer API")

# Configure CORS to allow the React frontend to communicate with this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For production, specify your frontend's URL here
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from dotenv import load_dotenv

# Explicitly point to the .env file in the root directory
env_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '.env')
load_dotenv(dotenv_path=env_path)

@app.get("/")
def read_root():
    return {"message": "Welcome to the AI Resume Analyzer API."}

@app.post("/api/analyze")
async def analyze_fit(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
) -> Dict:
    """
    Endpoint to analyze a resume PDF against a job description using Gemini API.
    """
    if not resume.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")
        
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise HTTPException(status_code=500, detail="GEMINI_API_KEY is not configured on the backend server.")
        
    try:
        # 1. Read the PDF content (SpooledTemporaryFile works with PyPDF2)
        resume_text = extract_text_from_pdf(resume.file)
        
        # 2. Analyze the extracted text
        results = analyze_resume(api_key, resume_text, job_description)
        
        return results
        
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis Failed: {str(e)}")
