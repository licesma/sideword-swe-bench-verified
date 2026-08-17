---
style: plain
---

## get_template {doc}

    Loads and returns a template for the given name.

    Raises TemplateDoesNotExist if no such template exists.
    

## select_template {doc}

    Loads and returns a template for one of the given names.

    Tries names in order and returns the first template found.

    Raises TemplateDoesNotExist if no such template exists.
    

## render_to_string {doc}

    Loads a template and renders it with a context. Returns a string.

    template_name may be a string or a list of strings.
    
