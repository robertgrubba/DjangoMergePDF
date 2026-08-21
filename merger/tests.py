import io

from django.test import TestCase

from pypdf import PdfReader, PdfWriter

from .pdf_service import (
    merge_pdfs,
    read_metadata,
)


def create_test_pdf(
    pages=1,
    title="",
    author="",
):

    buffer = io.BytesIO()

    writer = PdfWriter()

    for _ in range(pages):

        writer.add_blank_page(
            width=595,
            height=842,
        )

    writer.add_metadata({
        "/Title": title,
        "/Author": author,
    })

    writer.write(buffer)

    return buffer.getvalue()


class PdfServiceTests(TestCase):

    def test_read_metadata(self):

        pdf = create_test_pdf(
            title="Test",
            author="Robert",
        )

        metadata = read_metadata(pdf)

        self.assertEqual(
            metadata["title"],
            "Test",
        )

        self.assertEqual(
            metadata["author"],
            "Robert",
        )


    def test_merge_pdfs(self):

        pdf1 = create_test_pdf(
            pages=2
        )

        pdf2 = create_test_pdf(
            pages=3
        )

        result = merge_pdfs(
            [pdf1, pdf2],
            {
                "title": "Scalony PDF",
                "author": "Robert",
                "subject": "Test",
                "keywords": "pdf,test",
                "creator": "MergePDF",
                "producer": "MergePDF",
            },
        )

        reader = PdfReader(
                io.BytesIO(result)
            )

        self.assertEqual(
            len(reader.pages),
            5,
        )

        self.assertEqual(
            reader.metadata.title,
            "Scalony PDF",
        )


class ViewTests(TestCase):

    def test_index(self):

        response = self.client.get("/")

        self.assertEqual(
            response.status_code,
            200,
        )

# Create your tests here.
