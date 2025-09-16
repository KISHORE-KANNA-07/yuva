# app.py

import streamlit as st
from file_parser import parse_file
from segmenter import split_into_clauses
from analyzer import analyze_clauses

# --- Streamlit Page Configuration ---
st.set_page_config(
    page_title="Legal Contract Analysis Bot",
    page_icon="⚖️",
    layout="wide"
)

# --- App Header ---
st.title("⚖️ GenAI Contract Analysis & Risk Assessment Bot")
st.write("""
    Upload your legal contract (PDF or DOCX) to receive a clause-by-clause analysis,
    risk assessment, and plain-language summary. **This is not legal advice.**
""")
st.warning("Disclaimer: This AI tool provides an automated analysis and is for informational purposes only. It is not a substitute for professional legal advice. Always consult with a qualified lawyer for any legal matters.", icon="⚠️")


# --- File Uploader ---
uploaded_file = st.file_uploader(
    "Choose a contract file (PDF or DOCX)",
    type=['pdf', 'docx']
)

# --- Main Logic ---
if uploaded_file is not None:
    # 1. Parse the file to extract text
    with st.spinner("Step 1/3: Extracting text from the document..."):
        raw_text = parse_file(uploaded_file)
        if not raw_text:
            st.error("Could not extract text from the file. Please try another document.")
            st.stop()
    st.success("✅ Step 1/3: Text successfully extracted.")

    # 2. Segment the text into clauses
    with st.spinner("Step 2/3: Splitting the contract into clauses..."):
        clauses = split_into_clauses(raw_text)
        if not clauses:
            st.error("Could not identify any clauses in the text.")
            st.stop()
    st.success(f"✅ Step 2/3: Identified {len(clauses)} clauses for analysis.")

    # 3. Analyze the clauses with AI
    with st.spinner(f"Step 3/3: Analyzing {len(clauses)} clauses with Gemini AI... This may take a moment."):
        analysis_results = analyze_clauses(clauses)
        if not analysis_results or any(res.get("error") for res in analysis_results):
            st.warning("Some clauses could not be analyzed. Results may be incomplete.")
    st.success("✅ Step 3/3: AI Analysis complete!")
    st.balloons()

    # --- Display Results ---
    st.header("Contract Analysis Report", divider="rainbow")

    # Calculate overall risk score
    risk_scores = {'High': 10, 'Medium': 5, 'Low': 1}
    total_score = 0
    risk_counts = {'High': 0, 'Medium': 0, 'Low': 0}
    
    for result in analysis_results:
        if "risk_level" in result:
            risk_level = result['risk_level']
            total_score += risk_scores.get(risk_level, 0)
            if risk_level in risk_counts:
                risk_counts[risk_level] += 1
    
    # Display summary metrics
    col1, col2, col3 = st.columns(3)
    col1.metric("Overall Risk Score", f"{total_score} / {len(analysis_results)*10}")
    col2.metric("High-Risk Clauses", risk_counts['High'], delta_color="inverse")
    col3.metric("Medium-Risk Clauses", risk_counts['Medium'], delta_color="off")

    # Display clause-by-clause breakdown
    st.subheader("Clause-by-Clause Breakdown")
    for i, result in enumerate(analysis_results):
        if "error" in result:
            with st.expander(f"⚠️ Clause {i+1}: Analysis Failed"):
                st.error(f"Could not analyze this clause. Error: {result['error']}")
            continue

        risk = result.get('risk_level', 'Unknown')
        
        # Determine emoji and color for expander
        if risk == 'High':
            icon = "🔴"
        elif risk == 'Medium':
            icon = "🟡"
        else:
            icon = "🟢"

        with st.expander(f"{icon} **Clause {i+1} | Risk Level: {risk}**"):
            st.markdown(f"**Plain Language Summary:**\n> {result.get('clause_summary', 'N/A')}")
            st.markdown(f"**Potential Risk:**\n> {result.get('risk_explanation', 'N/A')}")
            st.markdown(f"**Suggested Action:**\n> {result.get('suggestion', 'N/A')}")
            
            compliance_flag = result.get('compliance_flag', 'None noted')
            if compliance_flag != "None noted":
                st.info(f"**Compliance Flag:**\n> {compliance_flag}", icon="🇮🇳")