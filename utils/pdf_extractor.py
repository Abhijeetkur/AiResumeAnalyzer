import PyPDF2
import io

def extract_text_from_pdf(pdf_file) -> str:
    """
    Extracts text from an uploaded PDF file.
    
    Args:
        pdf_file: File-like object (e.g. from Streamlit st.file_uploader)
        
    Returns:
        str: The extracted text from the PDF.
    """
    try:
        reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n"
        return text.strip()
    except Exception as e:
        raise Exception(f"Failed to extract text from PDF: {str(e)}")
