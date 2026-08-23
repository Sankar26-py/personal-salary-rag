#import fitz
import pymupdf


def extract_text_from_pdf(pdf_path : str ) -> str:
    """
    Extracts text from a PDF file.

    Args:
        pdf_path (str): The path to the PDF file."""

    doc =  pymupdf.open(pdf_path) # Open the PDF file using PyMuPDF (fitz)
    extracted_text = []
    try:
        for page in doc: # Loop through each page in the PDF document
            text = page.get_text() # Extract the text from the current page
            extracted_text.append(text) # Add the extracted text to the list of extracted text
    finally:
        doc.close()

    return "\n".join(extracted_text) # Join the extracted text from all pages 
                                        #into a single string and return it