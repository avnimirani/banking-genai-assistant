from pypdf import PdfReader
def extract_text_from_pdf(uploaded_file):
    """
    Extracts all text from a PDF file. """
    reader = PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text