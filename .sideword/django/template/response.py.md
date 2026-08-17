---
style: plain
---

## SimpleTemplateResponse.template_name {lead}
It would seem obvious to call these next two members 'template' and
'context', but those names are reserved as part of the test Client
API. To avoid the name collision, we use different names.

## SimpleTemplateResponse._request {lead}
_request stores the current request object in subclasses that know
about requests, like TemplateResponse. It's defined in the base class
to minimize code duplication.
It's called self._request because self.request gets overwritten by
django.test.client.Client. Unlike template_name and context_data,
_request should not be considered part of the public API.

## SimpleTemplateResponse.__init__#call:super(SimpleTemplateResponse, self).__init__ {lead}
content argument doesn't make sense here because it will be replaced
with rendered template so we always pass empty string in order to
prevent errors and provide shorter signature.

## SimpleTemplateResponse._is_rendered {lead}
_is_rendered tracks whether the template and context has been baked
into a final response.
Super __init__ doesn't know any better than to set self.content to
the empty string we just gave it, which wrongly sets _is_rendered
True, so we initialize it to False after the call to super __init__.

## SimpleTemplateResponse.__getstate__ {doc}
Pickling support function.

        Ensures that the object can't be pickled before it has been
        rendered, and that the pickled state only includes rendered
        data, not the data used to construct the response.
        

## SimpleTemplateResponse.resolve_template {doc}
Accepts a template object, path-to-template or list of paths

## SimpleTemplateResponse.rendered_content {doc}
Returns the freshly rendered content for the template and context
        described by the TemplateResponse.

        This *does not* set the final content of the response. To set the
        response content, you must either call render(), or set the
        content explicitly using the value of this property.
        

## SimpleTemplateResponse.add_post_render_callback {doc}
Adds a new post-rendering callback.

        If the response has already been rendered,
        invoke the callback immediately.
        

## SimpleTemplateResponse.render {doc}
Renders (thereby finalizing) the content of the response.

        If the content has already been rendered, this is a no-op.

        Returns the baked response instance.
        

## SimpleTemplateResponse.content~2 {doc}
Sets the content for the response
        
