# Import images formats and register function
from wagtail.images.formats import Format, register_image_format


# Register custom image formats for the Wagtail image editor
register_image_format(
    Format(
        'custom', 
        'Custom', 
        'richtext-image custom-class', 
        'width-800'
    )
)
