---
style: sphinx
---

## _default_template_ctx_processor {doc}
Default template context processor.  Injects `request`,
    `session` and `g`.
    

## Environment {doc}
Works like a regular Jinja2 environment but has some additional
    knowledge of how Flask's blueprint works so that it can prepend the
    name of the blueprint to referenced templates if necessary.
    

## DispatchingJinjaLoader {doc}
A loader that looks for templates in the application and all
    the blueprint folders.
    

## render_template {doc}
Render a template by name with the given context.

    :param template_name_or_list: The name of the template to render. If
        a list is given, the first name to exist will be rendered.
    :param context: The variables to make available in the template.
    

## render_template_string {doc}
Render a template from the given source string with the given
    context.

    :param source: The source code of the template to render.
    :param context: The variables to make available in the template.
    

## _stream#if:request {lead}
If a request context is active, keep it while generating.

## stream_template {doc}
Render a template by name with the given context as a stream.
    This returns an iterator of strings, which can be used as a
    streaming response from a view.

    :param template_name_or_list: The name of the template to render. If
        a list is given, the first name to exist will be rendered.
    :param context: The variables to make available in the template.

    .. versionadded:: 2.2
    

## stream_template_string {doc}
Render a template from the given source string with the given
    context as a stream. This returns an iterator of strings, which can
    be used as a streaming response from a view.

    :param source: The source code of the template to render.
    :param context: The variables to make available in the template.

    .. versionadded:: 2.2
    
