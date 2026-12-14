
import pymupdf

def extract_resume_text(pdf_file):

    pdf_bytes = pdf_file.getvalue()

    document = pymupdf.open(
        stream=pdf_bytes,
        filetype="pdf"
    )

    text = ""

    for page in document:
        text += page.get_text()

    document.close()

    return text
