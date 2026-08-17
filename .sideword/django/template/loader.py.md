---
style: plain
---

## get_template {doc}

    Load and return a template for the given name.

    Raise TemplateDoesNotExist if no such template exists.
    

## select_template {doc}

    Load and return a template for one of the given names.

    Try names in order and return the first template found.

    Raise TemplateDoesNotExist if no such template exists.
    

## render_to_string {doc}

    Load a template and render it with a context. Return a string.

    template_name may be a string or a list of strings.
    
