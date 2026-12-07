from django.db import models
from wagtail.admin.panels import FieldPanel
from wagtail.fields import RichTextField
from wagtail.images import get_image_model
from wagtail.documents import get_document_model

from wagtail.models import Page


class HomePage(Page):
    subtitle = models.CharField(max_length=100, blank=True, null=True)
    body = RichTextField(blank=True, null=True)

    max_count = 1

    # Optional foreign key to the custom image model defined in apps/images/models.py
    image = models.ForeignKey(
        # Figures out what the image model is`
        get_image_model(),  # This will resolve to 'images.CustomImage'
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='+'
    )


    document = models.ForeignKey(
        get_document_model(),  # This will resolve to 'documents.CustomDocument'
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='+'
    )

    # Internal CTA URL (link to another page within the Wagtail site)
    cta_url = models.ForeignKey(
        # Assuming the CTA URL is a link to another page within the Wagtail site
        'wagtailcore.Page',  
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='+'
    )

    content_panels = [
        FieldPanel('subtitle'),
        FieldPanel('cta_url'),
        FieldPanel('body'),
        FieldPanel('image'),
        FieldPanel('document'),
    ]