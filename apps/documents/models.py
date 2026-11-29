from django.db import models
from wagtail.documents.models import Document, AbstractDocument


class CustomDocument(AbstractDocument):
    description = models.CharField(max_length=255, blank=True)

    # Add the description field to the admin form fields
    # Description doesn't show up in the admin form by default
    admin_form_fields = Document.admin_form_fields + (
        "description", 
    )