---
style: plain
---

## Loader.__call__#return {lead}
RemovedInDjango20Warning: Allow loaders to be called like functions.

## Loader.get_template {doc}

        Calls self.get_template_sources() and returns a Template object for
        the first template matching template_name. If skip is provided,
        template origins in skip are ignored. This is used to avoid recursion
        during template extending.
        

## Loader.get_template#if:func_supports_parameter(self.get_template_sources, 'template_dirs') {lead}
RemovedInDjango20Warning: Add template_dirs for compatibility with
old loaders

## Loader.load_template#try/except:TemplateDoesNotExist/return {lead}
If compiling the template we found raises TemplateDoesNotExist,
back off to returning the source and display name for the
template we were asked to load. This allows for correct
identification of the actual template that does not exist.

## Loader.get_template_sources {doc}

        An iterator that yields possible matching template paths for a
        template name.
        

## Loader.load_template_source {doc}

        RemovedInDjango20Warning: Returns a tuple containing the source and
        origin for the given template name.
        

## Loader.reset {doc}

        Resets any state maintained by the loader instance (e.g. cached
        templates or cached loader modules).
        

## Loader.supports_recursion {doc}

        RemovedInDjango20Warning: This is an internal property used by the
        ExtendsNode during the deprecation of non-recursive loaders.
        
