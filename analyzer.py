# analyzer.py
import sys
print(sys.executable)
import os
import json
import time # <-- ADD THIS LINE
import google.generativai as genai

# --- API Key Configuration ---
try:
    genai.configure(api_key=os.environ["GEMINI_API_KEY"])
except KeyError:
    print("🔴 ERROR: GEMINI_API_KEY environment variable not set.")
    print("Please set the key and run the script again.")
    exit()

# This is the master prompt that instructs the Gemini model.
PROMPT_TEMPLATE = """
Analyze the following contract clause from the perspective of an AI legal assistant for an Indian Small Business Owner. Do not provide legal advice.

Your response MUST be a valid JSON object with these exact keys:
- "clause_summary": A one-sentence summary in simple business language.
- "risk_level": A string, either "High", "Medium", or "Low".
- "risk_explanation": A brief explanation of the primary risk to the business owner.
- "suggestion": A negotiation point or an alternative phrasing for the owner to discuss with a lawyer.
- "compliance_flag": Mention any potential issues related to common Indian laws (like the Contract Act or Labour laws) that a lawyer should review. If none, the value should be "None noted".

Here is the clause to analyze:
---
CLAUSE: "{clause_text}"
---
"""

def analyze_clauses(clauses: list[str]) -> list[dict]:
    """
    Analyzes a list of contract clauses using the Google Gemini model.

    Args:
        clauses: A list of strings, where each string is a clause.

    Returns:
        A list of dictionaries, where each dictionary is the JSON analysis
        of the corresponding clause.
    """
    model = genai.GenerativeModel(
    "gemini-pro",
    generation_config={"response_mime_type": "application/json"}
    )
    
    analysis_results = []

    for clause in clauses:
        print(f"Analyzing clause: '{clause[:50]}...'")
        try:
            full_prompt = PROMPT_TEMPLATE.format(clause_text=clause)
            response = model.generate_content(full_prompt)
            result_json = json.loads(response.text)
            analysis_results.append(result_json)

        except json.JSONDecodeError:
            print(f"🔴 WARNING: Failed to decode JSON for clause: '{clause}'")
            analysis_results.append({"error": "Failed to get valid JSON from AI."})
        except Exception as e:
            print(f"🔴 ERROR: An API error occurred for clause: '{clause}'. Error: {e}")
            analysis_results.append({"error": str(e)})
        
        time.sleep(1) # <-- ADD THIS LINE to wait for 1 second before the next request

    return analysis_results

# --- Testing Block ---
if __name__ == '__main__':
    print("--- Testing AI Analysis Engine (with Google Gemini) ---")

    sample_clauses = [
        "This is an agreement between Party A and Party B.",
        "The service shall commence on October 1st, 2025.",
        "Payment will be due within 30 days of invoice receipt.",
        "The governing law shall be that of India.",
        "This agreement is confidential."
    ]

    results = analyze_clauses(sample_clauses)

    print("\n--- AI Analysis Results ---")
    print(json.dumps(results, indent=2))