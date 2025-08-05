import streamlit as st
from utils import load_pdf, create_vector_store
from rag_chain import answer_question

st.set_page_config(page_title="Chat with PDF", layout="wide")
st.title("📄 Chat with your PDF")

uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])
query = st.text_input("Ask a question about the PDF")

if uploaded_file and query:
    with st.spinner("Reading and thinking..."):
        texts = load_pdf(uploaded_file)
        db = create_vector_store(texts)
        answer = answer_question(db, query)
        st.success(answer)