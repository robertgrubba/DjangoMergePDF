from django.urls import path

from . import views


urlpatterns = [
    path("", views.index, name="index"),
    path("merge/", views.merge_pdf, name="merge_pdf"),
    path("metadata/", views.metadata, name="metadata"),
]
