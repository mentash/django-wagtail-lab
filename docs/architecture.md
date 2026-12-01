# Workistra Architecture Guide

This document outlines the architecture and conventions for **Workistra**, a unified business and editorial platform combining **Wagtail** (editorial CMS, blog, media management) with **Django** (IAM, profiles, dashboards, analytics, CRM, HR, memberships, enrollments, and domain logic).

---

## 1. Project Layout (`apps/` by Domain)

All domain apps live under `apps/` rather than splitting into separate `cms/` and `apps/` directories. Grouping by domain allows apps to share models and blend Wagtail + Django features cleanly as they evolve.

```text
config/                  # Django project settings, root URLs, WSGI, base templates/static
├── settings/
│   ├── base.py          # Shared settings (WAGTAIL_SITE_NAME, custom media models, etc.)
│   ├── dev.py           # Local development overrides
│   └── production.py    # Production overrides (DB, STORAGES, WAGTAILADMIN_BASE_URL, etc.)
├── templates/           # Project-wide templates & wagtailadmin overrides
└── urls.py              # Pure Django routes mounted above wagtail_urls

apps/
├── accounts/            # (Planned) Custom User, Profile, IAM roles/groups, auth
├── images/              # Shared CustomImage & CustomRendition (WAGTAILIMAGES_IMAGE_MODEL)
├── documents/           # Shared CustomDocument (WAGTAILDOCS_DOCUMENT_MODEL)
├── blog/                # Wagtail editorial blog (BlogIndexPage, BlogPage)
└── <domain_apps>/       # Business apps: crm, hr, memberships, enrollments, analytics, etc.
```

> **Note:** Keep business logic and algorithms in `services.py` (or domain modules) inside each app so they stay decoupled from both Wagtail `Page` models and Django views.

---

## 2. Shared Media Across All Apps

Configured in `config/settings/base.py`:
- `WAGTAILIMAGES_IMAGE_MODEL = "images.CustomImage"` (`apps/images/models.py`)
- `WAGTAILDOCS_DOCUMENT_MODEL = "documents.CustomDocument"` (`apps/documents/models.py`)

Both Wagtail apps and pure Django apps should reference these shared models rather than creating separate image/file upload models:
- **In models:** Use `wagtail.images.get_image_model()` / `wagtail.documents.get_document_model()` (or `"images.CustomImage"` / `"documents.CustomDocument"`).
- **In templates:** Use `{% load wagtailimages_tags %}` (`{% image obj.image fill-800x400 %}`) in both Wagtail and pure Django templates.

---

## 3. URL Routing & Templates

### Wagtail `Page` Apps (`apps/blog/`, `home/`, etc.)
- **Routing:** Handled automatically by `path("", include(wagtail_urls))` at the bottom of `config/urls.py`. No `urls.py` or `views.py` is needed for standard Wagtail pages.
- **Sub-routes:** For filtering (e.g., `/blog/tag/<slug>/`, `/blog/category/<slug>/`), prefer `RoutablePageMixin` or query parameters on `BlogIndexPage` rather than separate `Page` models.
- **Template naming convention:**
  `<app_label>/templates/<app_label>/<snake_case_model_name>.html`
  (e.g., `apps/blog/templates/blog/blog_index_page.html` and `apps/blog/templates/blog/blog_page.html`).

### Pure Django Apps (`accounts`, `crm`, `hr`, `analytics`, `memberships`, etc.)
- **Routing:** Use standard Django `urls.py` and `views.py`, mounted **above** `wagtail_urls` in `config/urls.py` (or under clear prefixes like `/dashboard/`, `/profile/`, `/api/`, `/crm/`, `/hr/`).
- **Avoid slug collisions:** Because Django evaluates `urlpatterns` top-to-bottom, explicit Django route prefixes take precedence over root-level Wagtail page slugs.

---

## 4. Unified IAM & Capability-Driven Portal

Wagtail builds directly on Django's authentication and permission system (`User`, `Group`, `Permission`).

- **Single `User` + `Profile` (`apps/accounts/`):**
  - Both back-office staff (admins, publishers, content creators, HR, CRM) and external members share the same `User` and `Profile` models (with profile avatars referencing `images.CustomImage`).
  - Define `AUTH_USER_MODEL` early before production data and migrations accumulate.
- **Role-Based Access Control (Django `Group`s + Permissions):**
  - Map roles (e.g., `Content Creator`, `Publisher`, `HR`, `CRM`, `Member`, `Admin`) to Django `Group`s and permissions.
  - The same permissions govern **Wagtail CMS workflows** (draft vs. publish, collection access) and **Django business modules** (`user.has_perm(...)`).
- **Two Complementary Surfaces:**
  1. **Unified Workistra Portal (`/dashboard/`, `/profile/`, `/analytics/`, etc.):** Capability-driven UI where every authenticated user—staff or member—sees their profile and only the business modules/dashboards their IAM role permits.
  2. **Wagtail Admin (`/admin/`):** Dedicated to editorial publishing, page tree management, and shared media (`CustomImage`, `CustomDocument`), accessible to roles with Wagtail's `access_admin` permission. Pure Django models can also be surfaced here via `ModelViewSet` or `SnippetViewSet` when staff need CMS-integrated CRUD.

---

## 5. Wagtail Admin Branding & Settings

- **Site name:** Configured via `WAGTAIL_SITE_NAME` in `config/settings/base.py` (independent of the `config/` Python package name).
- **Admin logo / login / favicon:** Override `wagtailadmin/base.html` (`{% block branding_logo %}`), `wagtailadmin/login.html`, or `wagtailadmin/admin_base.html` inside `config/templates/wagtailadmin/`.
- **Environment split:** Keep shared Wagtail config (media models, allowed extensions, upload limits) in `config/settings/base.py`, and override `WAGTAILADMIN_BASE_URL`, `STORAGES`, `DATABASES`, and `WAGTAILSEARCH_BACKENDS` in `dev.py` / `production.py`.
