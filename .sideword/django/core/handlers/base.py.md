---
style: plain
---

## BaseHandler.load_middleware {doc}

        Populate middleware lists from settings.MIDDLEWARE (or the deprecated
        MIDDLEWARE_CLASSES).

        Must be called after the environment is fixed (see __call__ in subclasses).
        

## BaseHandler.load_middleware#assign:self._middleware_chain {lead}
We only assign to this when initialization is complete as it is used
as a flag for initialization being complete.

## BaseHandler.get_response {doc}
Return an HttpResponse object for the given HttpRequest.

## BaseHandler.get_response#call:set_urlconf {lead}
Setup default url resolver for this thread

## BaseHandler.get_response#try {lead}
This block is only needed for legacy MIDDLEWARE_CLASSES; if
MIDDLEWARE is used, self._response_middleware will be empty.

## BaseHandler.get_response#try/for:middleware_method in self._response_middleware {lead}
Apply response middleware, regardless of the response

## BaseHandler.get_response#try/for:middleware_method in self._response_middleware/if:response is None {lead}
Complain if the response middleware returned None (a common error).

## BaseHandler.get_response#try/except:Exception {trail}
Any exception should be gathered and handled

## BaseHandler.get_response#if:not getattr(response, 'is_rendered', True) and callable(getattr(response, 'render', None)) {lead}
If the exception handler returns a TemplateResponse that has not
been rendered, force it to be rendered.

## BaseHandler._get_response {doc}

        Resolve and call the view, then apply view, exception, and
        template_response middleware. This method is everything that happens
        inside the request/response middleware.
        

## BaseHandler._get_response#for:middleware_method in self._view_middleware {lead}
Apply view middleware

## BaseHandler._get_response#if:response is None~2 {lead}
Complain if the view returned None (a common error).

## BaseHandler._get_response#if:response is None~2/if:isinstance(callback, types.FunctionType) {trail}
FBV

## BaseHandler._get_response#if:response is None~2/if:isinstance(callback, types.FunctionType)/else {trail}
CBV

## BaseHandler._get_response#if:response is None~2/elif:hasattr(response, 'render') and callable(response.render) {lead}
If the response supports deferred rendering, apply template
response middleware and then render the response

## BaseHandler._get_response#if:response is None~2/elif:hasattr(response, 'render') and callable(response.render)/for:middleware_method in self._template_response_middleware/if:response is None {lead}
Complain if the template response middleware returned None (a common error).

## BaseHandler.process_exception_by_middleware {doc}

        Pass the exception to the exception middleware. If no middleware
        return a response for this exception, raise it.
        

## BaseHandler.handle_uncaught_exception {doc}
Allow subclasses to override uncaught exception handling.

## BaseHandler._legacy_get_response {doc}

        Apply process_request() middleware and call the main _get_response(),
        if needed. Used only for legacy MIDDLEWARE_CLASSES.
        

## BaseHandler._legacy_get_response#for:middleware_method in self._request_middleware {lead}
Apply request middleware
