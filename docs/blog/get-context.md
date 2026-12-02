# `BlogIndexPage.get_context` & Wagtail Page QuerySets

## What the code does

```python
def get_context(self, request):
    context = super().get_context(request)
    context['blog_pages'] = self.get_children().live().public().specific()
    return context
```

- **`def get_context(self, request):`** — Overrides Wagtail's `Page.get_context()` to add extra variables to the template context (like `get_context_data()` in Django class-based views).
- **`context = super().get_context(request)`** — Loads Wagtail's default context (`page`, `self`, `request`, etc.).
- **`self.get_children()`** — Fetches all direct child pages under this `BlogIndexPage` as generic `Page` objects.
- **`.live()`** — Filters out unpublished drafts.
- **`.public()`** — Excludes pages with Wagtail privacy restrictions (e.g., password-protected or login-only pages).
- **`.specific()`** — Converts those generic `Page` objects into their actual subclass (`BlogPage`) so your template can access `BlogPage` fields like `post.subtitle` and `post.body`. Always place `.specific()` **after** filters like `.live()` and `.public()` so the database filters first.
- **`return context`** — Passes the context to `blog_index_page.html`, where you can loop over `{% for post in blog_pages %}`.

---

## Should you use `.public()` instead of `.specific()`?

**No—they do completely different things**, so `.public()` cannot replace `.specific()`:

- **`.public()`** is a **visibility filter** (like `.live()`): it excludes pages that have Wagtail privacy restrictions (e.g., password-protected or login-only pages). It still returns generic `Page` objects.
- **`.specific()`** is a **model-type resolver**: it loads the actual `BlogPage` instances so custom fields (`subtitle`, `body`, etc.) are available.

If you want both, chain them together:

```python
context['blog_pages'] = self.get_children().live().public().specific()
```

> **Tip:** If you only want `BlogPage` children—and want to sort them cleanly, e.g. newest first—you can also query `BlogPage` directly without needing `.specific()`:
> ```python
> BlogPage.objects.child_of(self).live().public()
> ```
