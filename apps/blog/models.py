from django.db import models
from django.test.utils import tag

from modelcluster.fields import ParentalKey
from modelcluster.tags import ClusterTaggableManager
from taggit.models import TaggedItemBase

from wagtail.models import Page
from wagtail.fields import RichTextField
from wagtail.admin.panels import FieldPanel
from wagtail.images import get_image_model
from django.core.exceptions import ValidationError

class BlogIndexPage(Page):
    # Define the template for the blog index page
    template = "blog/blog_index_page.html"

    # Limit the number of blog index pages to one instance
    max_count = 1
    # Set parent page type to only allow this page under the home page
    parent_page_types = ['home.HomePage']
    # Set child page type to only allow blog pages under this index page
    subpage_types = ['blog.BlogPage']


    # Define Page's field panels for the admin interface
    subtitle = models.CharField(max_length=100, blank=True)
    body = RichTextField(blank=True)

    content_panels = Page.content_panels + [
        FieldPanel('subtitle'),
        FieldPanel('body'),
    ]
    
    # Customize the context for the blog index page to include child blog pages
    def get_context(self, request):
        """Include published child BlogPages in the index page context."""
        context = super().get_context(request)
        # get_children(): direct child pages, .live(): only published, .public(): no privacy restrictions, .specific(): load BlogPage instances
        context['blog_pages'] = self.get_children().live().public().specific()
        # Return the new context including child blog pages to the template
        return context

# Intermediate model for tagging BlogPage instances
class BlogPageTag(TaggedItemBase):
    content_object = ParentalKey(
        'blog.BlogPage',
        related_name='tagged_items',
        on_delete=models.CASCADE
    )

# Blog post/detail page
class BlogPage(Page):
    # Define the template for the blog detail page
    template = "blog/blog_page.html"
    # Set parent page type to only allow this page under the blog index page
    parent_page_types = ['blog.BlogIndexPage']
    # Set child page type to not allow any subpages under the blog detail page
    subpage_types = []

    subtitle = models.CharField(max_length=100, blank=True)
    body = RichTextField(blank=True)

    tags = ClusterTaggableManager(
        through='blog.BlogPageTag', 
        blank=True
        )
    image  = models.ForeignKey(
        get_image_model(),
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='+'
    )


    def clean(self):
        super().clean()
        
        # All errors will be collected in this dictionary
        # Keys are the field names for which errors are being collected
        # Values are the corresponding error messages
        errors = {}
        

        # Check if the image field is set, if not add an error message
        if not self.image:
            errors['image'] = 'An image is required for the blog post.'

        # Check if both external and internal CTA fields are set simultaneously
        if self.external_cta and self.internal_cta:
            errors['external_cta'] = 'Can not have both fields set at the same time. Only one of external or internal CTA can be set.'
            errors['internal_cta'] = 'Can not have both fields set at the same time. Only one of external or internal CTA can be set.'

        # Check if the title, subtitle, or slug contains the word "blog" and add an error if it does
        if 'blog' in self.title.lower():
            errors['title'] = 'The title should not contain the word "blog".'
        
        if 'blog' in self.subtitle.lower():
            errors['subtitle'] = 'The subtitle should not contain the word "blog".'
        
        if 'blog' in self.slug.lower():
            errors['slug'] = 'The slug should not contain the word "blog".'

        if errors:
            from django.core.exceptions import ValidationError
            raise ValidationError(errors)

    # Define Page's field panels for the admin interface
    content_panels = Page.content_panels + [
        FieldPanel('subtitle'),
        FieldPanel('body'),
        FieldPanel('image'),
        FieldPanel('tags'),
    ]
