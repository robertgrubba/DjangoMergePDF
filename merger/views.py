from django.http import HttpResponse, JsonResponse
from django.shortcuts import render

from .pdf_service import merge_pdfs, read_metadata


def index(request):
    return render(request, "merger/index.html")


def metadata(request):

    if request.method != "POST":
        return JsonResponse(
            {"error": "Dozwolona jest tylko metoda POST."},
            status=405,
        )

    uploaded_file = request.FILES.get("file")

    if uploaded_file is None:
        return JsonResponse(
            {"error": "Nie przesłano pliku."},
            status=400,
        )

    if not uploaded_file.name.lower().endswith(".pdf"):
        return JsonResponse(
            {"error": "Plik nie jest PDF-em."},
            status=400,
        )

    try:
        pdf_bytes = uploaded_file.read()

        return JsonResponse(
            read_metadata(pdf_bytes)
        )

    except Exception as exc:
        return JsonResponse(
            {
                "error": f"Nie udało się odczytać PDF-a: {exc}"
            },
            status=400,
        )


def merge_pdf(request):

    if request.method != "POST":
        return HttpResponse(
            "Dozwolona jest tylko metoda POST.",
            status=405,
        )

    uploaded_files = request.FILES.getlist("files")

    pdf_files = [
        file
        for file in uploaded_files
        if file.name.lower().endswith(".pdf")
    ]

    if len(pdf_files) < 2:
        return HttpResponse(
            "Wybierz co najmniej dwa pliki PDF.",
            status=400,
        )

    try:

        pdf_bytes = [
            file.read()
            for file in pdf_files
        ]

        metadata = {
            "title": request.POST.get(
                "title",
                "",
            ).strip(),

            "author": request.POST.get(
                "author",
                "",
            ).strip(),

            "subject": request.POST.get(
                "subject",
                "",
            ).strip(),

            "keywords": request.POST.get(
                "keywords",
                "",
            ).strip(),

            "creator": request.POST.get(
                "creator",
                "MergePDF",
            ).strip(),

            "producer": request.POST.get(
                "producer",
                "MergePDF + pypdf",
            ).strip(),
        }

        result = merge_pdfs(
            pdf_bytes,
            metadata,
        )

    except Exception as exc:

        return HttpResponse(
            f"Nie udało się połączyć plików PDF:\n\n{exc}",
            status=500,
            content_type="text/plain; charset=utf-8",
        )

    output_name = request.POST.get(
        "output_name",
        "Scalone.pdf",
    ).strip()

    if not output_name:
        output_name = "Scalone.pdf"

    if not output_name.lower().endswith(".pdf"):
        output_name += ".pdf"

    output_name = (
        output_name
        .replace("/", "_")
        .replace("\\", "_")
    )

    response = HttpResponse(
        result,
        content_type="application/pdf",
    )

    response["Content-Disposition"] = (
        "attachment; "
        f'filename="{output_name}"'
    )

    return response
