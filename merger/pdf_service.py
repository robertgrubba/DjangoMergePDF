from io import BytesIO

from pypdf import PdfReader, PdfWriter


METADATA_FIELDS = {
    "title": "/Title",
    "author": "/Author",
    "subject": "/Subject",
    "keywords": "/Keywords",
    "creator": "/Creator",
    "producer": "/Producer",
}


def read_metadata(pdf_bytes):
    reader = PdfReader(BytesIO(pdf_bytes))

    metadata = reader.metadata or {}

    result = {}

    for name, pdf_name in METADATA_FIELDS.items():
        value = metadata.get(pdf_name, "")
        result[name] = str(value) if value else ""

    return result


def merge_pdfs(pdf_files, metadata):
    writer = PdfWriter()

    for pdf_bytes in pdf_files:
        reader = PdfReader(BytesIO(pdf_bytes))

        for page in reader.pages:
            writer.add_page(page)

    pdf_metadata = {}

    for name, pdf_name in METADATA_FIELDS.items():
        value = metadata.get(name, "")

        if value:
            pdf_metadata[pdf_name] = str(value)

    writer.add_metadata(pdf_metadata)

    output = BytesIO()

    writer.write(output)

    return output.getvalue()
