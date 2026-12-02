from django.db import models
from wagtail.models import Page
from wagtail.fields import RichTextField
from wagtail.admin.panels import FieldPanel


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

    def get_context(self, request):
        """Include published child BlogPages in the index page context."""
        context = super().get_context(request)
        # get_children(): direct child pages, .live(): only published, .public(): no privacy restrictions, .specific(): load BlogPage instances
        context['blog_pages'] = self.get_children().live().public().specific()
        return context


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

    content_panels = Page.content_panels + [
        FieldPanel('subtitle'),
        FieldPanel('body'),
    ]
