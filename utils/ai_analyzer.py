import os
import json
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_classic.chains import create_retrieval_chain

def analyze_resume(api_key: str, resume_text: str, job_description: str) -> dict:
    """
    Analyzes a resume against a job description using a Langchain RAG pipeline.
    
    Args:
        api_key: The user's Google Gemini API key.
        resume_text: Text extracted from the resume.
        job_description: The provided job description.
        
    Returns:
        dict: A dictionary containing the analysis results.
    """
    if not api_key:
        raise ValueError("Google Gemini API Key is missing.")

    # Temporarily set the API key in the environment for Langchain
    os.environ["GOOGLE_API_KEY"] = api_key

    # 1. Chunking the resume
    # While a single resume fits the context window, chunking it demonstrates true RAG capability
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    docs = text_splitter.create_documents([resume_text])
    
    # 2. Embeddings and Vector Store
    try:
        # Depending on the API Key's region and tier, different embedding models are supported. Let's fallback gracefully.
        embedding_models = [
            "text-embedding-004",
            "models/text-embedding-004", 
            "gemini-embedding-001",
            "models/embedding-001"
        ]
        
        vector_store = None
        for emb_model in embedding_models:
            try:
                embeddings = GoogleGenerativeAIEmbeddings(model=emb_model)
                vector_store = FAISS.from_documents(docs, embedding=embeddings)
                break # If successful, break out
            except Exception as inner_e:
                continue # Try the next one
                
        if not vector_store:
            raise Exception("None of the standard Gemini Embedding models were accepted by your API key. Make sure your project has billing enabled or supports embeddings.")
            
        retriever = vector_store.as_retriever(search_kwargs={"k": 5}) # Retrieve top 5 relevant chunks
    except Exception as e:
        raise Exception(f"Failed to create embeddings or vector store: {str(e)}")

    # 3. Setup LLM
    try:
        llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.1)
    except Exception as e:
        raise Exception(f"Failed to initialize Gemini LLM: {str(e)}")

    # 4. Prompt Template for RAG
    prompt_template = """
You are an expert ATS (Applicant Tracking System) software and a highly experienced technical recruiter. 
You are given specific chunks of a candidate's resume and a job description.
Your task is to analyze the resume against the job description STRICTLY using the provided context chunks.

Contact information or boilerplate might be missing, focus on the skills and experience.

Context (Resume Chunks):
{context}

Job Description:
{input}

Evaluate the resume objectively and return your analysis strictly as a JSON object with the following structure:
{{
    "MatchPercentage": <an integer between 0 and 100 representing how well the resume matches the job description>,
    "Summary": "<a short 2-3 sentence summary of the candidate's fit>",
    "MissingKeywords": ["keyword1", "keyword2", ...],
    "Strengths": ["strength1", "strength2", ...],
    "ImprovementSuggestions": ["suggestion1", "suggestion2", ...]
}}

If the context does not contain enough info, evaluate based on what is there.
Output only the RAW JSON object without any markdown block formatting like json.
"""
    try:
        prompt = PromptTemplate(
            template=prompt_template,
            input_variables=["context", "input"]
        )
        
        # 5. Create Retrieval Chain and Invoke
        document_chain = create_stuff_documents_chain(llm, prompt)
        retrieval_chain = create_retrieval_chain(retriever, document_chain)
        
        response = retrieval_chain.invoke({"input": job_description})
        response_text = response['answer'].strip()
        
        # Clean up any potential markdown wrapper just in case
        if response_text.startswith("```json"):
            response_text = response_text[7:]
        if response_text.endswith("```"):
            response_text = response_text[:-3]
            
        result = json.loads(response_text.strip())
        return result
        
    except json.JSONDecodeError as e:
        raise Exception("Failed to parse the AI model's response as JSON. The model might have returned an improperly formatted string.") from e
    except Exception as e:
        raise Exception(f"Failed to generate RAG analysis: {str(e)}")
    finally:
        # Cleanup env variable to prevent side effects in the running session
        if "GOOGLE_API_KEY" in os.environ:
            del os.environ["GOOGLE_API_KEY"]
