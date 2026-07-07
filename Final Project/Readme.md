# 🎓 IITB Insti-Assist — A RAG-Powered AI Assistant for IIT Bombay

A Retrieval-Augmented Generation (RAG) system that answers questions about IIT Bombay by grounding an LLM in real institute documents. Built as the final project for WnCC's Introduction to Machine Learning & NLP course.

---

## ✨ Features

- **Grounded answers** — responds only from retrieved context, says "I don't know" otherwise to prevent hallucination.
- **Source citations** — shows which document was used for generating the answer.
- **Minimalistic Streamlit Web UI** — clean, lightweight chat interface.
- **Multi-provider LLM support** — works with Google Gemini, OpenAI, or Anthropic Claude.

---

## 📁 Project Structure

```
Final Project/
├── app.py                  # Streamlit web interface
├── build_index.py          # One-time script to ingest docs & build vector index
├── config.py               # Central configuration (paths, settings)
├── data_loader.py          # Document loader (PDF parsing, text reading)
├── chunker.py              # sliding-window chunking with sentence snapping
├── embedder.py             # Embedding generator (sentence-transformers)
├── vector_store.py         # FAISS vector database wrapper (save, load, search)
├── llm.py                  # LLM API callers and grounded system prompt
├── requirements.txt        # Python dependencies
├── WRITEUP.md              # Project write-up covering scope, strategy, and limitations
├── .env.example            # Template for setting up API keys
├── .gitignore              # Files ignored by git
└── data/
    ├── raw/                # Store raw source PDFs (ugrulebook, academic calendar, etc.)
    └── processed/          # Placeholder for processed files
```

---

## 🚀 Quick Start Instructions

### 1. Set up virtual environment
From inside the `Final Project` folder, initialize and activate the virtual environment:
```bash
# Initialize venv
python -m venv venv

# Activate venv (Windows)
.\venv\Scripts\activate

# Activate venv (macOS/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Set your API Key
Create a `.env` file from the example template:
```bash
copy .env.example .env
```
Open the `.env` file in a text editor and paste your Google API key (recommended free tier from [Google AI Studio](https://aistudio.google.com/)):
```env
GOOGLE_API_KEY=your_gemini_api_key_here
```

### 3. Add source documents
Put your raw reference files in the `data/raw/` folder. The repository includes:
*   `ugrulebook.pdf`
*   `Academic_Calendar_2026-27_FINAL.pdf`
*   `RulesforAwardofMedalsandAcademicprizesforUGandPG.pdf`
*   `procedures201521July.pdf`
*   `punishments201521July.pdf`

### 4. Build the vector store index
In the terminal, run the ingestion script:
```bash
python build_index.py
```
This reads the PDFs, chunks the text, creates vector embeddings, and builds a FAISS index saved to `vector_store/`.

### 5. Launch the Web Assistant
Run the Streamlit application:
```bash
streamlit run app.py
```
This launches a browser tab at `http://localhost:8501` to start chatting with the assistant!

---

## 🏗️ Technical Architecture

```
User Question
      │
      ▼
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│  Embed Query │────▶│  FAISS Search │────▶│  Top-K Chunks│
└─────────────┘     └──────────────┘     └──────┬──────┘
                                                 │
                                                 ▼
                                        ┌────────────────┐
                                        │ LLM + Context  │
                                        │ (Grounded Prompt│
                                        └───────┬────────┘
                                                │
                                                ▼
                                        ┌────────────────┐
                                        │ Answer + Sources│
                                        └────────────────┘
```

---

## 📝 Deliverables Checklist

- [x] GitHub repo with full source code
- [x] Clear `README.md` explaining setup/run instructions (this file)
- [x] 2-page write-up (`WRITEUP.md`) covering scope and implementation details
- [x] Functional Streamlit web chat demo
