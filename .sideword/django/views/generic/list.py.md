---
style: plain
---

## MultipleObjectMixin {doc}

    A mixin for views manipulating multiple objects.
    

## MultipleObjectMixin.get_queryset {doc}

        Return the list of items for this view.

        The return value must be an iterable and may be an instance of
        `QuerySet` in which case `QuerySet` specific behavior will be enabled.
        

## MultipleObjectMixin.get_ordering {doc}

        Return the field or fields to use for ordering the queryset.
        

## MultipleObjectMixin.paginate_queryset {doc}

        Paginate the queryset, if needed.
        

## MultipleObjectMixin.get_paginate_by {doc}

        Get the number of items to paginate by, or ``None`` for no pagination.
        

## MultipleObjectMixin.get_paginator {doc}

        Return an instance of the paginator for this view.
        

## MultipleObjectMixin.get_paginate_orphans {doc}

        Returns the maximum number of orphans extend the last page by when
        paginating.
        

## MultipleObjectMixin.get_allow_empty {doc}

        Returns ``True`` if the view should display empty lists, and ``False``
        if a 404 should be raised instead.
        

## MultipleObjectMixin.get_context_object_name {doc}

        Get the name of the item to be used in the context.
        

## MultipleObjectMixin.get_context_data {doc}

        Get the context for this view.
        

## BaseListView {doc}

    A base view for displaying a list of objects.
    

## BaseListView.get#if:not allow_empty/if:self.get_paginate_by(self.object_list) is not None and hasattr(self.object_list, 'exists') {lead}
When pagination is enabled and object_list is a queryset,
it's better to do a cheap query than to load the unpaginated
queryset in memory.

## MultipleObjectTemplateResponseMixin {doc}

    Mixin for responding with a template and list of objects.
    

## MultipleObjectTemplateResponseMixin.get_template_names {doc}

        Return a list of template names to be used for the request. Must return
        a list. May not be called if render_to_response is overridden.
        

## MultipleObjectTemplateResponseMixin.get_template_names#try/except:ImproperlyConfigured/assign:names {lead}
If template_name isn't specified, it's not a problem --
we just start with an empty list.

## MultipleObjectTemplateResponseMixin.get_template_names#if:hasattr(self.object_list, 'model') {lead}
If the list is a queryset, we'll invent a template name based on the
app and model name. This name gets put at the end of the template
name list so that user-supplied names override the automatically-
generated ones.

## ListView {doc}

    Render some list of objects, set by `self.model` or `self.queryset`.
    `self.queryset` can actually be any iterable of items, not just a queryset.
    
