---
style: plain
---

## Engine.get_default#import:django.template {lead}
Since Engine is imported in django.template and since
DjangoTemplates is a wrapper around this Engine class,
local imports are required to avoid import loops.

## Engine.from_string {doc}

        Return a compiled Template object for the given template code,
        handling template inheritance recursively.
        

## Engine.get_template {doc}

        Return a compiled Template object for the given template name,
        handling template inheritance recursively.
        

## Engine.get_template#if:not hasattr(template, 'render')/assign:template {lead}
template needs to be compiled

## Engine.render_to_string {doc}

        Render the template specified by template_name with the given context.
        For use in Django's test suite.
        

## Engine.render_to_string#if:isinstance(context, Context) {lead}
Django < 1.8 accepted a Context in `context` even though that's
unintended. Preserve this ability but don't rewrap `context`.

## Engine.select_template {doc}

        Given a list of template names, return the first that can be loaded.
        

## Engine.select_template#raise:TemplateDoesNotExist {lead}
If we get here, none of the templates could be loaded
