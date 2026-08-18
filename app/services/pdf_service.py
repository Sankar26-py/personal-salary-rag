import fitz


def extract_text_from_pdf(pdf_path : str ) -> str:
    """
    Extracts text from a PDF file.

    Args:
        pdf_path (str): The path to the PDF file."""

    doc = fitz.open(pdf_path)
    extracted_text = []
    for page in doc:
        text = page.get_text()
        extracted_text.append(text)
    doc.close()

    return "\n".join(extracted_text)
        