import streamlit as st
from src.ingestion.loader import extract_text_from_pdf
from src.ingestion.splitter import split_text

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Enterprise Banking Assistant",
    page_icon="🏦",
    layout="wide"
)

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:
    st.title("🏦 Banking AI")
    st.markdown("---")
    st.write("**Version:** v1.0")
    st.write("**Status:** Development")
    st.markdown("---")
    st.info("Upload banking documents and ask questions.")

# -----------------------------
# Main Page
# -----------------------------
st.title("🏦 Enterprise Banking Knowledge Assistant")

st.markdown("""
Welcome to the **Enterprise Banking Knowledge Assistant**.

This application helps bank employees search and interact with banking documents using Generative AI.
""")

st.divider()

uploaded_files = st.file_uploader(
    "📄 Upload Banking Documents",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files:

    st.success(f"{len(uploaded_files)} file(s) uploaded successfully!")

    for uploaded_file in uploaded_files:

        extracted_text = extract_text_from_pdf(uploaded_file)

        with st.expander(uploaded_file.name):
            st.write(extracted_text[:3000])


chunks = split_text(extracted_text)

st.write(f"Total Chunks: {len(chunks)}")

for i, chunk in enumerate(chunks):

    with st.expander(f"Chunk {i+1}"):

        st.write(chunk)            