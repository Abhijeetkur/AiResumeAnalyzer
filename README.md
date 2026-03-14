# 📄 Full-Stack AI Resume Analyzer

An advanced, AI-powered application designed to analyze resumes against specific job descriptions, evaluating candidates like an Applicant Tracking System (ATS). 

Built to be a complete showcase project for **AI Engineer** and **Full-Stack Software Engineer** portfolios.

## 🌟 Features
- **Retrieval-Augmented Generation (RAG)**: Uses `LangChain` and `FAISS` to chunk and embed PDF text into a local vector database for precise semantic search.
- **Generative AI Analysis**: Leverages Google's `Gemini 2.5 Flash` LLM (via `langchain-google-genai`) to act as an expert technical recruiter, synthesizing multidimensional candidate data.
- **Robust API Backend**: Uses `FastAPI` for a highly performant, type-hinted REST server that natively handles multi-part file uploads and AI orchestration logic.
- **Modern React Frontend**: A beautiful, premium UI built with `Vite` and `React`, completely decoupled from the backend. Features a sleek dark mode theme, glassmorphism CSS, and responsive layouts.

## 🛠️ Tech Stack
**Backend**:
- Python 3.9+ 
- FastAPI
- LangChain & FAISS (Vector Store)
- Google Generative AI Embeddings
- PyPDF2

**Frontend**:
- UI: React, Vite, HTML/CSS
- Styling: Custom Vanilla CSS (Modern premium dark theme)
- Requests: Fetch API handling CORS natively

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/ai-resume-analyzer.git
cd ai-resume-analyzer
```

### 2. Setup the Python Backend
```bash
# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate   # On Windows
# source venv/bin/activate # On macOS/Linux

# Install backend dependencies
pip install -r requirements.txt
```

### 3. Setup the React Frontend
```bash
cd frontend
npm install
cd ..
```

### 4. Run the Full-Stack Application
We have provided a helpful PowerShell script to run both servers simultaneously.
```bash
# On Windows
.\run_dev.ps1
```
*(Alternatively, you can manually run `uvicorn backend.main:app --reload` and `npm run dev` in two separate terminals).*

## 📸 Usage
1. First, ensure you have set your `GEMINI_API_KEY` inside your `.env` file (you can use `.env.example` as a template).
2. Open the React application in your browser (typically `http://localhost:5173`).
3. Upload your resume in **PDF format**.
4. Paste the **Job Description** of the role you're targeting.
5. Click **Run AI Analysis**.
6. Review your overall match score, discover missing keywords, and follow the action items to improve your odds!

---
*Created as a premium portfolio project demonstrating modern Full-Stack and AI Engineering capabilities.*
