# file_parser.py

import io
import PyPDF2
import docx

def get_text_from_pdf(file_stream):
    """
    Extracts text from a PDF file stream.

    Args:
        file_stream: A file-like object (stream) containing the PDF data.

    Returns:
        A string containing all the extracted text from the PDF.
        Returns an empty string if extraction fails.
    """
    try:
        # Create a PDF reader object from the stream
        reader = PyPDF2.PdfReader(file_stream)
        
        # Initialize an empty string to store the text
        extracted_text = ""
        
        # Loop through each page in the PDF
        for page in reader.pages:
            # Extract text from the page and append it to our string
            extracted_text += page.extract_text() + "\n" # Add a newline for separation
            
        return extracted_text
    except Exception as e:
        print(f"Error reading PDF file: {e}")
        return ""

def get_text_from_docx(file_stream):
    """
    Extracts text from a DOCX file stream.

    Args:
        file_stream: A file-like object (stream) containing the DOCX data.

    Returns:
        A string containing all the extracted text from the DOCX.
        Returns an empty string if extraction fails.
    """
    try:
        # Create a Document object from the stream
        document = docx.Document(file_stream)
        
        # Use a list comprehension to get the text from each paragraph
        all_paragraphs = [p.text for p in document.paragraphs]
        
        # Join the paragraphs with a double newline to preserve structure
        return "\n\n".join(all_paragraphs)
    except Exception as e:
        print(f"Error reading DOCX file: {e}")
        return ""

def parse_file(uploaded_file):
    """
    Parses an uploaded file (PDF or DOCX) and extracts its text.
    This is the main function that your Streamlit app will call.

    Args:
        uploaded_file: The file object from Streamlit's file_uploader.

    Returns:
        A string containing the extracted text, or None if the file type is unsupported.
    """
    # Get the filename and determine the file type
    filename = uploaded_file.name
    
    # Create a BytesIO stream from the uploaded file's content
    file_stream = io.BytesIO(uploaded_file.getvalue())
    
    if filename.endswith(".pdf"):
        print("Parsing PDF file...")
        return get_text_from_pdf(file_stream)
    elif filename.endswith(".docx"):
        print("Parsing DOCX file...")
        return get_text_from_docx(file_stream)
    else:
        print(f"Unsupported file type: {filename}")
        # You can raise a ValueError or return None/error message
        return None

# --- Testing Block ---
# This allows you to test the script directly without running the Streamlit app
if __name__ == '__main__':
    # To test this, create two files in the same directory:
    # 1. A simple PDF file named 'test.pdf'
    # 2. A simple Word document named 'test.docx'

    try:
        with open('test.pdf', 'rb') as f:
            print("\n--- Testing PDF Parser ---")
            # We wrap the file object to simulate a Streamlit UploadedFile object
            from unittest.mock import MagicMock
            mock_uploaded_file = MagicMock()
            mock_uploaded_file.name = 'test.pdf'
            mock_uploaded_file.getvalue.return_value = f.read()
            
            pdf_text = parse_file(mock_uploaded_file)
            print(pdf_text[:500] + "...") # Print first 500 characters
    except FileNotFoundError:
        print("Create a 'test.pdf' file to run the PDF parser test.")

    try:
        with open('test.docx', 'rb') as f:
            print("\n--- Testing DOCX Parser ---")
            from unittest.mock import MagicMock
            mock_uploaded_file = MagicMock()
            mock_uploaded_file.name = 'test.docx'
            mock_uploaded_file.getvalue.return_value = f.read()

            docx_text = parse_file(mock_uploaded_file)
            print(docx_text)
    except FileNotFoundError:
        print("Create a 'test.docx' file to run the DOCX parser test.")