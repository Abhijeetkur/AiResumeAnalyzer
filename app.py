import os
import streamlit as st
from dotenv import load_dotenv

from utils.pdf_extractor import extract_text_from_pdf
from utils.ai_analyzer import analyze_resume

# Load environment variables
load_dotenv()

# Configure the page
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for a better UI
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stProgress .st-bo {
        background-color: #28a745;
    }
    .css-1d391kg {
        padding-top: 3rem;
    }
    </style>
""", unsafe_allow_html=True)

# Main Title and Description
st.title("📄 AI Resume Analyzer")
st.markdown("""
    Welcome to the **AI-powered Resume Analyzer**. This tool leverages Google's Gemini LLM to review your resume against a specific job description, simulating an Applicant Tracking System (ATS).
    It evaluating the match percentage, identifies missing keywords, and provides actionable feedback to help you land your dream job!
""")
st.divider()

# Sidebar for API Key Management
with st.sidebar:
    st.title("⚙️ Settings")
    st.markdown("This application requires a Google Gemini API Key.")
    
    api_key_env = os.environ.get("GEMINI_API_KEY")
    if api_key_env:
        st.success("API Key actively loaded from environment.")
        api_key = api_key_env
    else:
        st.warning("API Key not found in environment.")
        api_key = st.text_input("Enter your Google Gemini API Key:", type="password")
        if api_key:
            st.success("API Key successfully registered!")
        
    st.markdown("---")
    st.markdown("Built with ❤️ using Streamlit & Gemini API.")

# Columns for inputs
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("1. Upload Resume")
    uploaded_file = st.file_uploader("Upload your resume (PDF only)", type=["pdf"])

with col2:
    st.subheader("2. Job Description")
    job_description = st.text_area("Paste the actual job description here:", height=200, placeholder="e.g. We are looking for a Senior Software Engineer with 5+ years of experience in Python, AWS... ")

# Analyze Button
if st.button("Analyze Resume Fit", use_container_width=True, type="primary"):
    if not api_key:
        st.error("Error: Please provide a valid Gemini API Key in the sidebar to proceed.")
    elif not uploaded_file:
        st.error("Error: Please upload your resume in PDF format.")
    elif not job_description.strip():
        st.error("Error: Please provide the job description text.")
    else:
        with st.spinner("🤖 AI is reading your resume and comparing it against the requirements..."):
            try:
                # 1. Extract text from the PDF
                resume_text = extract_text_from_pdf(uploaded_file)
                
                # 2. Analyze the extracted text and JD using GenAI
                results = analyze_resume(api_key, resume_text, job_description)
                
                st.success("Analysis Complete!")
                st.markdown("---")
                
                # 3. Present Results cleanly
                res_col1, res_col2 = st.columns([1, 2])
                
                with res_col1:
                    match_score = results.get("MatchPercentage", 0)
                    st.metric(label="ATS Match Score", value=f"{match_score}%")
                    st.progress(match_score / 100)
                    
                    if match_score >= 80:
                        st.success("Great match! Your resume is highly tailored for this role.")
                    elif match_score >= 50:
                        st.warning("Good potential, but needs more focused keywords.")
                    else:
                        st.error("Low match. Significant tailoring recommended.")
                    
                with res_col2:
                    st.subheader("Executive Summary")
                    st.info(results.get("Summary", "No summary provided."))
                    
                st.divider()
                
                st.subheader("🎯 Keyword Analysis")
                missing_keywords = results.get("MissingKeywords", [])
                if missing_keywords:
                    # Render as styled pills/tags
                    tags = " ".join([f"`{k}`" for k in missing_keywords])
                    st.markdown(f"**Missing Keywords (Consider adding these if you have the experience):**")
                    st.markdown(tags)
                else:
                    st.success("No major keywords missing! Your resume covers the key terminology.")
                
                st.divider()
                
                col_str, col_imp = st.columns([1, 1])
                
                with col_str:
                    st.subheader("💪 Core Strengths")
                    for strength in results.get("Strengths", []):
                        st.markdown(f"- **{strength}**")
                        
                with col_imp:
                    st.subheader("📈 Areas for Improvement")
                    for imp in results.get("ImprovementSuggestions", []):
                        st.markdown(f"- *{imp}*")
                        
            except ValueError as ve:
                st.error(f"Configuration Error: {str(ve)}")
            except Exception as e:
                st.error(f"Analysis Failed: {str(e)}")
