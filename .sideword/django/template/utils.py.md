---
style: plain
---

## EngineHandler.__init__ {doc}

        templates is an optional list of template engine definitions
        (structured like settings.TEMPLATES).
        

## EngineHandler.templates#for:tpl in self._templates/try/assign:default_name {lead}
This will raise an exception if 'BACKEND' doesn't exist or
isn't a string containing at least one dot.

## EngineHandler.__getitem__#try/except:KeyError/assign:params {lead}
If importing or initializing the backend raises an exception,
self._engines[alias] isn't set and this code may get executed
again, so we must preserve the original params. See #24265.

## get_app_template_dirs {doc}

    Return an iterable of paths of directories to load app templates from.

    dirname is the name of the subdirectory containing templates inside
    installed applications.
    

## get_app_template_dirs#return {lead}
Immutable return value because it will be cached and shared by callers.
