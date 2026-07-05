import fitz  # PyMuPDF


def extract_resume_text(pdf_file):
    """
    Extract text from uploaded PDF resume.
    Returns the extracted text as a string.
    """

    text = ""

    pdf_document = fitz.open(stream=pdf_file.read(), filetype="pdf")

    for page in pdf_document:
        text += page.get_text()

    pdf_document.close()

    return text