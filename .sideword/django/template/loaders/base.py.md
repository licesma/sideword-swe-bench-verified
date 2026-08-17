---
style: plain
---

## Loader.get_template {doc}

        Call self.get_template_sources() and return a Template object for
        the first template matching template_name. If skip is provided, ignore
        template origins in skip. This is used to avoid recursion during
        template extending.
        

## Loader.get_template_sources {doc}

        An iterator that yields possible matching template paths for a
        template name.
        

## Loader.reset {doc}

        Reset any state maintained by the loader instance (e.g. cached
        templates or cached loader modules).
        
