# segmenter.py

import spacy

# Load the small English model for spaCy.
# This model is efficient and great for tasks like sentence splitting.
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("Downloading spaCy model 'en_core_web_sm'...")
    from spacy.cli import download
    download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

def split_into_clauses(raw_text: str) -> list[str]:
    """
    Splits a long string of text into a list of sentences (clauses).
    This uses spaCy's NLP pipeline for accurate sentence boundary detection.

    Args:
        raw_text: The raw text extracted from a document.

    Returns:
        A list of strings, where each string is a sentence from the text.
    """
    if not raw_text or not isinstance(raw_text, str):
        return []

    # Process the text with the spaCy pipeline
    doc = nlp(raw_text)

    # Extract sentences and convert them to strings, filtering out empty ones.
    # We also strip leading/trailing whitespace from each sentence.
    clauses = [sent.text.strip() for sent in doc.sents if sent.text.strip()]
    
    return clauses

# --- Testing Block ---
# This allows you to test this script directly.
if __name__ == '__main__':
    print("--- Testing Clause Segmenter ---")
    
    # A sample contract text with various sentence structures.
    sample_text = """
    This is an agreement between Party A and Party B. The service shall commence on October 1st, 2025.
    
    Payment will be due within 30 days of invoice receipt. What happens in case of a dispute? The governing law shall be that of India.
    All notices must be sent by registered post. This agreement is confidential.
    """
    
    print("\nOriginal Text:")
    print(sample_text)
    
    # Split the text into clauses
    extracted_clauses = split_into_clauses(sample_text)
    
    print("\nExtracted Clauses:")
    # Print each clause with its number
    for i, clause in enumerate(extracted_clauses, 1):
        print(f"{i}. {clause}")

    print(f"\nSuccessfully split the text into {len(extracted_clauses)} clauses.")