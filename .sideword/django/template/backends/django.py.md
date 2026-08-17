---
style: plain
---

## <module>#import:__future__ {lead}
Since this package contains a "django" module, this is required on Python 2.

## DjangoTemplates.get_templatetag_libraries {doc}

        Return a collation of template tag libraries from installed
        applications and the supplied custom_libraries argument.
        

## copy_exception {doc}

    Create a new TemplateDoesNotExist. Preserve its declared attributes and
    template debug data but discard __traceback__, __context__, and __cause__
    to make this object suitable for keeping around (in a cache, for example).
    

## reraise {doc}

    Reraise TemplateDoesNotExist while maintaining template debug information.
    

## get_installed_libraries {doc}

    Return the built-in template tag libraries and those from installed
    applications. Libraries are stored in a dictionary where keys are the
    individual module names, not the full module paths. Example:
    django.templatetags.i18n is stored as i18n.
    

## get_installed_libraries#for:candidate in candidates/try/except:ImportError/continue {lead}
No templatetags package defined. This is safe to ignore.

## get_package_libraries {doc}

    Recursively yield template tag libraries defined in submodules of a
    package.
    
