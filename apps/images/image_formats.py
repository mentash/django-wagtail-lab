# Import images formats and register function
from wagtail.images.formats import Format, register_image_format


# Register custom image formats for the Wagtail image editor
register_image_format(
    Format(
        # Name of the image format
        name='thumbnail',
        # Label for the image format in the rich text editor
        label='150x150 Thumbnail',
        # CSS class for styling in the rich text editor
        classname='richtext-image thumbnail-150x150',
        # Filter specification for resizing the image to 150x150 pixels
        filter_spec='fill-150x150',
    )
)

# register_image_format(
#     Format(
#         name="landscape",
#         label="Landscape (16:9)",
#         classname="richtext-image landscape",
#         filter_spec="fill-1200x675",
#     )
# )