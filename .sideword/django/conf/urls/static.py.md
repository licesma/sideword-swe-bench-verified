---
style: plain
---

## static {doc}

    Helper function to return a URL pattern for serving files in debug mode.

    from django.conf import settings
    from django.conf.urls.static import static

    urlpatterns = [
        # ... the rest of your URLconf goes here ...
    ] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    

## static#if:not settings.DEBUG or (prefix and '://' in prefix) {lead}
No-op if not in debug mode or an non-local prefix
