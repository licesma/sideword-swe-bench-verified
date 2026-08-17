---
style: plain
---

## ContextMixin {doc}

    A default context mixin that passes the keyword arguments received by
    get_context_data() as the template context.
    

## View {doc}

    Intentionally simple parent class for all views. Only implements
    dispatch-by-method and simple sanity checking.
    

## View.__init__ {doc}

        Constructor. Called in the URLconf; can contain helpful extra
        keyword arguments, and other things.
        

## View.__init__#for:key, value in kwargs.items() {lead}
Go through keyword arguments, and either save their values to our
instance, or raise an error.

## View.as_view {doc}
Main entry point for a request-response process.

## View.as_view#assign:view.__doc__ {lead}
__name__ and __qualname__ are intentionally left unchanged as
view_class should be used to robustly determine the name of the view
instead.

## View.as_view#call:view.__dict__.update {lead}
Copy possible attributes set by decorators, e.g. @csrf_exempt, from
the dispatch method.

## View.setup {doc}
Initialize attributes shared by all view methods.

## View.dispatch#if:request.method.lower() in self.http_method_names {lead}
Try to dispatch to the right method; if a method doesn't exist,
defer to the error handler. Also defer to the error handler if the
request method isn't on the approved list.

## View.options {doc}
Handle responding to requests for the OPTIONS HTTP verb.

## TemplateResponseMixin {doc}
A mixin that can be used to render a template.

## TemplateResponseMixin.render_to_response {doc}

        Return a response, using the `response_class` for this view, with a
        template rendered with the given context.

        Pass response_kwargs to the constructor of the response class.
        

## TemplateResponseMixin.get_template_names {doc}

        Return a list of template names to be used for the request. Must return
        a list. May not be called if render_to_response() is overridden.
        

## TemplateView {doc}

    Render a template. Pass keyword arguments from the URLconf to the context.
    

## RedirectView {doc}
Provide a redirect on any GET request.

## RedirectView.get_redirect_url {doc}

        Return the URL redirect to. Keyword arguments from the URL pattern
        match generating the redirect request are provided as kwargs to this
        method.
        
