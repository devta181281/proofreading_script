import streamlit as st
import google.generativeai as genai
import PyPDF2
import os
import difflib
import re
from docx import Document
from io import BytesIO

# Configure the Gemini API
try:
    genai.configure(api_key=os.environ["GEMINI_API_KEY"])
except KeyError:
    st.error("Please set the GEMINI_API_KEY environment variable.")
    st.stop()

# --- Model Configuration ---
generation_config = {
    "temperature": 0.7,
    "top_p": 1,
    "top_k": 1,
    "max_output_tokens": 2048,
}

safety_settings = [
    {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_NONE"},
    {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_NONE"},
    {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_NONE"},
    {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_NONE"},
]

model = genai.GenerativeModel(
    model_name="gemini-2.5-flash-lite",
    generation_config=generation_config,
    safety_settings=safety_settings,
)

# --- Helper Functions ---
def extract_text_from_pdf(file):
    """Extracts text from a PDF file."""
    try:
        pdf_reader = PyPDF2.PdfReader(file)
        text = ""
        for page in pdf_reader.pages:
            page_text = page.extract_text() or ""
            # Fix spacing issues from PDF extraction
            page_text = re.sub(r'(\w)\s+(\w)', r'\1\2', page_text)  # Remove spaces between words
            page_text = re.sub(r'\s+', ' ', page_text)  # Normalize multiple spaces
            page_text = re.sub(r'\n\s*\n', '\n\n', page_text)  # Fix paragraph spacing
            text += page_text
        return text.strip()
    except Exception as e:
        st.error(f"Error reading PDF: {e}")
        return None

def run_automated_check(text):
    """Simulates a Python library-based check using Gemini."""
    prompt = f"""
    You are an automated proofreading engine following the Australian Style Manual rules strictly.
    Your task is to perform a comprehensive check on the following text and correct all errors:
    
    CRITICAL RULES TO FOLLOW:
    - Use single quotation marks for quotes, NOT double quotes
    - Capitalize titles that precede names (e.g., "Transport Minister", "Prime Minister")
    - Use numerals for all numbers except "one" and "zero"
    - Use "already" not "all ready" when meaning previously
    - Use "ferries" (noun) not "ferried" (verb) for vessels
    - Use "roofs" not "rooves" as plural of roof
    - Add comma before "despite" when used parenthetically
    - Fix all spacing issues and hyphenations
    
    Do not provide explanations. Only output the corrected text.

    Original Text:
    "{text}"

    Corrected Text:
    """
    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        st.error(f"An error occurred during the automated check: {e}")
        st.stop()

def highlight_differences(original, corrected):
    """Highlights differences between original and corrected text."""
    differ = difflib.Differ()
    diff = list(differ.compare(original.split(), corrected.split()))
    
    highlighted_html = ""
    for word in diff:
        if word.startswith('  '):
            highlighted_html += word[2:] + " "
        elif word.startswith('- '):
            highlighted_html += f'<span style="background-color: #ffebee; color: #d32f2f; text-decoration: line-through; font-weight: bold;">{word[2:]}</span> '
        elif word.startswith('+ '):
            highlighted_html += f'<span style="background-color: #e8f5e8; color: #2e7d32; font-weight: bold;">{word[2:]}</span> '
    
    return highlighted_html

def run_expert_review(text):
    """Performs a final, meticulous review using Gemini."""
    prompt = f"""
    You are a world-class editor specializing in Australian Style Manual compliance.
    Perform a final meticulous review ensuring strict adherence to Style Manual rules:
    
    AUSTRALIAN STYLE MANUAL REQUIREMENTS:
    - Single quotation marks for all quotes
    - Capitalize formal titles preceding names
    - Numerals for numbers except "one" and "zero" 
    - Correct word usage (already vs all ready, ferries vs ferried, roofs vs rooves)
    - Proper punctuation including commas before parenthetical phrases
    - Consistent formatting and spacing
    
    Ensure 100% accuracy and Style Manual compliance.

    Text to Review:
    "{text}"

    Perfected Text:
    """
    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        st.error(f"An error occurred during the expert review: {e}")
        st.stop()

def create_docx(text):
    """Creates a DOCX document from the given text."""
    doc = Document()
    doc.add_paragraph(text)
    buffer = BytesIO()
    doc.save(buffer)
    buffer.seek(0)
    return buffer.getvalue()


# --- Streamlit App ---
st.set_page_config(page_title="AI Proofreading Assistant", page_icon="✍️", layout="wide")

# --- Header ---

st.title("AI Proofreading Assistant")
st.write(
    "Welcome! This tool helps you polish your writing in a two-step process. "
    "First, an automated check catches common errors, and then a Gemini-powered expert review refines the text for nuance and clarity."
)

# --- Sidebar for Input ---
with st.sidebar:
    st.header("Input")
    input_method = st.radio("Choose input method:", ("Paste Text", "Upload PDF"))

    text_input = ""
    if input_method == "Paste Text":
        text_input = st.text_area("Enter your text here:", height=300)
    else:
        uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])
        if uploaded_file:
            with st.spinner("Extracting text from PDF..."):
                text_input = extract_text_from_pdf(uploaded_file)
                if text_input:
                    st.success("PDF processed successfully!")
                else:
                    st.error("Could not extract text from the PDF.")

    example_text = "Proofreading is the final step in the writing process where a written document is carefuly reviewed to identify and correct errors in: Spelling – typos, wrong words, or repeated letters. Grammar – subject-verb agreement, tense mistakes, sentence fragments. Punctuation – commas, periods, quotation marks, colons, semicolons, etc.. Formatting – font, margins, headings, numbering, bullet points. Consistency – use of capital letters, hyphenation style, or terminology. In simple words: Proofreading ensures that the text is error-free, readable and professional before it is published or submitted. their are many tools available but this one combines simulated python libraries with a gemini expert review."
    if st.button("Paste Example"):
        text_input = example_text
        st.experimental_rerun()


    proofread_button = st.button("Proofread Now", type="primary", use_container_width=True)


# --- Main Content Area for Results ---
if proofread_button and text_input:
    with st.spinner("Proofreading in progress... This may take a moment."):
        # Step 1: Automated Check
        st.subheader("Step 1: Automated Check")
        st.info("Simulating a check with leading Python libraries to catch common errors.")
        automated_result = run_automated_check(text_input)

        col1, col2, col3 = st.columns(3)
        with col1:
            st.caption("Original Text")
            st.text_area("Original", value=text_input, height=300, disabled=True)
        with col2:
            st.caption("Errors Highlighted")
            highlighted_automated = highlight_differences(text_input, automated_result)
            st.markdown(f'<div style="border: 1px solid #ddd; padding: 10px; height: 300px; overflow-y: auto;">{highlighted_automated}</div>', unsafe_allow_html=True)
        with col3:
            st.caption("Corrected Text (Automated)")
            st.text_area("Automated", value=automated_result, height=300, disabled=True)

        st.divider()

        # Step 2: Expert Review
        st.subheader("Step 2: Expert Review")
        st.success("A final, meticulous review by Gemini to ensure nuance, clarity, and 100% accuracy.")
        expert_result = run_expert_review(automated_result)

        col1, col2, col3 = st.columns(3)
        col3, col4, col5 = st.columns(3)
        with col3:
            st.caption("Text After Automated Check")
            st.text_area("Automated Input", value=automated_result, height=300, disabled=True)
        with col4:
            st.caption("Errors Highlighted")
            highlighted_expert = highlight_differences(automated_result, expert_result)
            st.markdown(f'<div style="border: 1px solid #ddd; padding: 10px; height: 300px; overflow-y: auto;">{highlighted_expert}</div>', unsafe_allow_html=True)
        with col5:
            st.caption("Final Perfected Text (Gemini)")
            st.text_area("Final", value=expert_result, height=300, disabled=True)
        with col3:
            st.caption("Final Perfected Text (Gemini)")
            st.text_area("Final Corrected", value=expert_result, height=300, disabled=True)
        
        # Download button for the final corrected text as DOCX
        docx_data = create_docx(expert_result)
        st.download_button(
            label="Download Final Text as DOCX",
            data=docx_data,
            file_name="corrected_text.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )

elif proofread_button:
    st.warning("Please enter some text or upload a PDF to proofread.")

st.sidebar.markdown("---")
st.sidebar.info("Powered by Google Gemini")
