# AI Proofreading Assistant

Welcome to the AI Proofreading Assistant! This Streamlit application leverages the power of Google Gemini to provide a two-step proofreading process, ensuring your text adheres to the Australian Style Manual rules.

## Features

- **Text Input:** Paste your text directly into the application.
- **PDF Upload:** Upload PDF files for text extraction and proofreading.
- **Two-Step Proofreading:**
    1. **Automated Check:** An initial check (simulated using Gemini) to catch common errors and apply basic style corrections.
    2. **Expert Review:** A final, meticulous review by Gemini to refine the text for nuance, clarity, and strict adherence to the Australian Style Manual.
- **Difference Highlighting:** Easily visualize the changes made between the original text, the automated check, and the final expert review.
- **Australian Style Manual Compliance:** Both proofreading steps are designed to follow the Australian Style Manual rules, including specific guidelines for quotation marks, capitalization of titles, numeral usage, and common word usage.

## Setup and Installation

Follow these steps to get the AI Proofreading Assistant up and running on your local machine.

### Prerequisites

- Python 3.8+
- A Google Gemini API Key

### 1. Clone the Repository

```bash
git clone <repository_url> # Replace with your repository URL
cd proofreading_backend
```

### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
.\venv\Scripts\activate # On Windows
source venv/bin/activate # On macOS/Linux
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your Google Gemini API Key

The application requires a Google Gemini API Key. You can obtain one from the [Google AI Studio](https://aistudio.google.com/app/apikey).

Set your API key as an environment variable:

**On Windows:**

```bash
$env:GEMINI_API_KEY="YOUR_API_KEY"
```

**On macOS/Linux:**

```bash
export GEMINI_API_KEY="YOUR_API_KEY"
```

Replace `"YOUR_API_KEY"` with your actual Gemini API key.

## How to Run the Application

Once you have installed the dependencies and set your API key, you can run the Streamlit application:

```bash
streamlit run app.py
```

This command will open the application in your web browser. If it doesn't open automatically, navigate to `http://localhost:8501` in your browser.

## Usage

1. **Choose Input Method:** In the sidebar, select either "Paste Text" to directly enter your content or "Upload PDF" to upload a PDF file.
2. **Enter/Upload Text:**
    - If "Paste Text" is selected, type or paste your text into the provided text area.
    - If "Upload PDF" is selected, click the "Browse files" button to upload your PDF.
3. **Proofread:** Click the "Proofread Now" button.
4. **Review Results:** The application will display the original text, the text after the automated check (with differences highlighted), and the final perfected text after the expert review (also with differences highlighted).

Enjoy polishing your writing with the AI Proofreading Assistant!
