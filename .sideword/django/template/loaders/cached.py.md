---
style: plain
---

## <module> {doc}

Wrapper class that takes a list of template loaders as an argument and attempts
to load templates from them in order, caching the result.


## Loader.find_template_cache {trail}
RemovedInDjango20Warning

## Loader.get_template {doc}

        Perform the caching that gives this loader its name. Often many of the
        templates attempted will be missing, so memory use is of concern here.
        To keep it in check, caching behavior is a little complicated when a
        template is not found. See ticket #26306 for more details.

        With template debugging disabled, cache the TemplateDoesNotExist class
        for every missing template and raise a new instance of it after
        fetching it from the cache.

        With template debugging enabled, a unique TemplateDoesNotExist object
        is cached for each missing template to preserve debug data. When
        raising an exception, Python sets __traceback__, __context__, and
        __cause__ attributes on it. Those attributes can contain references to
        all sorts of objects up the call chain and caching them creates a
        memory leak. Thus, unraised copies of the exceptions are cached and
        copies of those copies are raised after they're fetched from the cache.
        

## Loader.get_template_sources#for:loader in self.loaders/if:func_supports_parameter(loader.get_template_sources, 'template_dirs') {lead}
RemovedInDjango20Warning: Add template_dirs for compatibility
with old loaders

## Loader.cache_key {doc}

        Generate a cache key for the template name, dirs, and skip.

        If skip is provided, only origins that match template_name are included
        in the cache key. This ensures each template is only parsed and cached
        once if contained in different extend chains like:

            x -> a -> a
            y -> a -> a
            z -> a -> a
        

## Loader.supports_recursion {doc}

        RemovedInDjango20Warning: This is an internal property used by the
        ExtendsNode during the deprecation of non-recursive loaders.
        

## Loader.find_template {doc}

        RemovedInDjango20Warning: An internal method to lookup the template
        name in all the configured loaders.
        

## Loader.load_template#if:template_tuple is TemplateDoesNotExist {lead}
A cached previous failure:

## Loader.load_template#if:template_tuple is TemplateDoesNotExist/elif:template_tuple is None/if:not hasattr(template, 'render')/try/except:TemplateDoesNotExist/assign:self.template_cache[key] {lead}
If compiling the template we found raises TemplateDoesNotExist,
back off to returning the source and display name for the template
we were asked to load. This allows for correct identification (later)
of the actual template that does not exist.

## Loader.reset {doc}
Empty the template cache.

## Loader.reset#call:self.find_template_cache.clear {trail}
RemovedInDjango20Warning
