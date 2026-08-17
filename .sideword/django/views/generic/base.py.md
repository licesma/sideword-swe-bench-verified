---
style: plain
---

## ContextMixin {doc}

    A default context mixin that passes the keyword arguments received by
    get_context_data as the template context.
    

## View {doc}

    Intentionally simple parent class for all views. Only implements
    dispatch-by-method and simple sanity checking.
    

## View.__init__ {doc}

        Constructor. Called in the URLconf; can contain helpful extra
        keyword arguments, and other things.
        

## View.__init__#for:key, value in six.iteritems(kwargs) {lead}
Go through keyword arguments, and either save their values to our
instance, or raise an error.

## View.as_view {doc}

        Main entry point for a request-response process.
        

## View.as_view#call:update_wrapper~1 {lead}
take name and docstring from class

## View.as_view#call:update_wrapper~2 {lead}
and possible attributes set by decorators
like csrf_exempt from dispatch

## View.dispatch#if:request.method.lower() in self.http_method_names {lead}
Try to dispatch to the right method; if a method doesn't exist,
defer to the error handler. Also defer to the error handler if the
request method isn't on the approved list.

## View.options {doc}

        Handles responding to requests for the OPTIONS HTTP verb.
        

## TemplateResponseMixin {doc}

    A mixin that can be used to render a template.
    

## TemplateResponseMixin.render_to_response {doc}

        Returns a response, using the `response_class` for this
        view, with a template rendered with the given context.

        If any keyword arguments are provided, they will be
        passed to the constructor of the response class.
        

## TemplateResponseMixin.get_template_names {doc}

        Returns a list of template names to be used for the request. Must return
        a list. May not be called if render_to_response is overridden.
        

## TemplateView {doc}

    A view that renders a template.  This view will also pass into the context
    any keyword arguments passed by the URLconf.
    

## RedirectView {doc}

    A view that provides a redirect on any GET request.
    

## RedirectView.get_redirect_url {doc}

        Return the URL redirect to. Keyword arguments from the
        URL pattern match generating the redirect request
        are provided as kwargs to this method.
        
