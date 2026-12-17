import pymupdf as fitz


def extract_text_from_pdf(filepath):
    """Extract text from an uploaded PDF document."""

    try:
        with fitz.open(filepath) as document:
            extracted_text = ""

            for page_number, page in enumerate(document, start=1):
                extracted_text += (
                    f"\n--- Page {page_number} ---\n"
                    + page.get_text()
                )

        return extracted_text

    except Exception as error:
        raise ValueError(
            f"Unable to read PDF: {error}"
        )
