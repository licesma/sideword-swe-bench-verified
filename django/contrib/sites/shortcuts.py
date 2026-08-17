from __future__ import unicode_literals

from django.apps import apps


def get_current_site(request):
    if apps.is_installed('django.contrib.sites'):
        from .models import Site
        return Site.objects.get_current(request)
    else:
        from .requests import RequestSite
        return RequestSite(request)
