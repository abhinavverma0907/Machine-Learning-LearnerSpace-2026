# Machine Learning LS '26

Prepared by: Abhinav Verma, IIT Bombay CSE 29' BTech

My assignments and notes for WnCC's [Machine Learning Learner's Space](https://github.com/wncc/Machine-Learning-LS-26).

## Project Highlights

- Completed assignments for the first two weeks of the course.
- Built a final RAG assistant in `Final Project/` using FAISS, sentence-transformers embeddings, and a Streamlit chat UI.
- The final project includes document ingestion, chunking, vector indexing, and multi-provider LLM integration.

## Final Project

The `Final Project/` folder contains an IITB-focused RAG chatbot called **IITB Insti-Assist** with:
- `build_index.py` to ingest PDFs and build the FAISS index.
- `app.py` as a Streamlit interface for chatting.
- `data_loader.py`, `chunker.py`, `embedder.py`, `vector_store.py`, and `llm.py` for the RAG pipeline.
- A sample `.env.example` for API key setup.

## About

Course by [Web and Coding Club (WnCC), IIT Bombay](https://github.com/wncc).