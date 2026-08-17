---
style: plain
---

## <module> {doc}

This module collects helper functions and classes that "span" multiple levels
of MVC. In other words, these functions/classes introduce controlled coupling
for convenience's sake.


## render_to_response {doc}

    Returns a HttpResponse whose content is filled with the result of calling
    django.template.loader.render_to_string() with the passed arguments.
    

## render {doc}

    Returns a HttpResponse whose content is filled with the result of calling
    django.template.loader.render_to_string() with the passed arguments.
    

## redirect {doc}

    Returns an HttpResponseRedirect to the appropriate URL for the arguments
    passed.

    The arguments could be:

        * A model: the model's `get_absolute_url()` function will be called.

        * A view name, possibly with arguments: `urls.reverse()` will be used
          to reverse-resolve the name.

        * A URL, which will be used as-is for the redirect location.

    By default issues a temporary redirect; pass permanent=True to issue a
    permanent redirect
    

## _get_queryset {doc}

    Return a QuerySet or a Manager.
    Duck typing in action: any class with a `get()` method (for
    get_object_or_404) or a `filter()` method (for get_list_or_404) might do
    the job.
    

## _get_queryset#if:hasattr(klass, '_default_manager') {lead}
If it is a model class or anything else with ._default_manager

## get_object_or_404 {doc}

    Uses get() to return an object, or raises a Http404 exception if the object
    does not exist.

    klass may be a Model, Manager, or QuerySet object. All other passed
    arguments and keyword arguments are used in the get() query.

    Note: Like with get(), an MultipleObjectsReturned will be raised if more than one
    object is found.
    

## get_list_or_404 {doc}

    Uses filter() to return a list of objects, or raise a Http404 exception if
    the list is empty.

    klass may be a Model, Manager, or QuerySet object. All other passed
    arguments and keyword arguments are used in the filter() query.
    

## resolve_url {doc}

    Return a URL appropriate for the arguments passed.

    The arguments could be:

        * A model: the model's `get_absolute_url()` function will be called.

        * A view name, possibly with arguments: `urls.reverse()` will be used
          to reverse-resolve the name.

        * A URL, which will be returned as-is.
    

## resolve_url#if:hasattr(to, 'get_absolute_url') {lead}
If it's a model, use get_absolute_url()

## resolve_url#if:isinstance(to, Promise)/assign:to {lead}
Expand the lazy instance, as it can cause issues when it is passed
further to some Python functions like urlparse.

## resolve_url#if:isinstance(to, six.string_types)/if:to.startswith(('./', '../')) {lead}
Handle relative URLs

## resolve_url#try {lead}
Next try a reverse URL resolution.

## resolve_url#try/except:NoReverseMatch/if:callable(to) {lead}
If this is a callable, re-raise.

## resolve_url#try/except:NoReverseMatch/if:'/' not in to and '.' not in to {lead}
If this doesn't "feel" like a URL, re-raise.

## resolve_url#return {lead}
Finally, fall back and assume it's a URL
