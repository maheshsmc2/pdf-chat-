# Chat with PDF (RAG-based)

Upload any PDF and ask questions about it — powered by Retrieval-Augmented Generation (RAG) using LangChain and OpenAI.

## Features

- PDF parsing with PyMuPDF
- Text chunking and vector search using FAISS
- OpenAI GPT-3.5 for answering contextually

## How to Run

```bash
pip install -r requirements.txt
export OPENAI_API_KEY=your_key_here
streamlit run app.py
```