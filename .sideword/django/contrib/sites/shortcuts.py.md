---
style: plain
---

## get_current_site {doc}

    Checks if contrib.sites is installed and returns either the current
    ``Site`` object or a ``RequestSite`` object based on the request.
    

## get_current_site#if:apps.is_installed('django.contrib.sites') {lead}
Imports are inside the function because its point is to avoid importing
the Site models when django.contrib.sites isn't installed.
