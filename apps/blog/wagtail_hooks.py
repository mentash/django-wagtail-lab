from taggit.models import Tag

from wagtail.admin.panels import FieldPanel
from wagtail.snippets.models import register_snippet
from wagtail.snippets.views.snippets import SnippetViewSet


@register_snippet
class TagSnippetViewSet(SnippetViewSet):
    model = Tag
    # icon = "tag"
    add_to_admin_menu = True
    menu_label = "Tags" # Label for the admin menu item
    menu_icon = "tag"
    menu_order = 200 # Position of the menu item in the admin menu
    list_display = ("name", "slug")
    search_fields = ("name",)
    panels = [
        FieldPanel("name"),
        FieldPanel("slug"),
    ]
