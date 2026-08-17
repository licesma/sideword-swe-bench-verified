---
style: plain
---

## BaseHandler.load_middleware {doc}

        Populate middleware lists from settings.MIDDLEWARE.

        Must be called after the environment is fixed (see __call__ in subclasses).
        

## BaseHandler.load_middleware#for:middleware_path in reversed(settings.MIDDLEWARE)/try/assign:adapted_handler {lead}
Adapt handler, if needed.

## BaseHandler.load_middleware#for:middleware_path in reversed(settings.MIDDLEWARE)/if:hasattr(mw_instance, 'process_exception')/call:self._exception_middleware.append {lead}
The exception-handling stack is still always synchronous for
now, so adapt that way.

## BaseHandler.load_middleware#assign:handler~2 {lead}
Adapt the top of the stack, if needed.

## BaseHandler.load_middleware#assign:self._middleware_chain {lead}
We only assign to this when initialization is complete as it is used
as a flag for initialization being complete.

## BaseHandler.adapt_method_mode {doc}

        Adapt a method to be in the correct "mode":
        - If is_async is False:
          - Synchronous methods are left alone
          - Asynchronous methods are wrapped with async_to_sync
        - If is_async is True:
          - Synchronous methods are wrapped with sync_to_async()
          - Asynchronous methods are left alone
        

## BaseHandler.get_response {doc}
Return an HttpResponse object for the given HttpRequest.

## BaseHandler.get_response#call:set_urlconf {lead}
Setup default url resolver for this thread

## BaseHandler.get_response_async {doc}

        Asynchronous version of get_response.

        Funneling everything, including WSGI, into a single async
        get_response() is too slow. Avoid the context switch by using
        a separate async response path.
        

## BaseHandler.get_response_async#call:set_urlconf {lead}
Setup default url resolver for this thread.

## BaseHandler._get_response {doc}

        Resolve and call the view, then apply view, exception, and
        template_response middleware. This method is everything that happens
        inside the request/response middleware.
        

## BaseHandler._get_response#for:middleware_method in self._view_middleware {lead}
Apply view middleware

## BaseHandler._get_response#if:response is None/if:asyncio.iscoroutinefunction(wrapped_callback) {lead}
If it is an asynchronous view, run it in a subthread.

## BaseHandler._get_response#call:self.check_response {lead}
Complain if the view returned None (a common error).

## BaseHandler._get_response#if:hasattr(response, 'render') and callable(response.render) {lead}
If the response supports deferred rendering, apply template
response middleware and then render the response

## BaseHandler._get_response#if:hasattr(response, 'render') and callable(response.render)/for:middleware_method in self._template_response_middleware/call:self.check_response {lead}
Complain if the template response middleware returned None (a common error).

## BaseHandler._get_response_async {doc}

        Resolve and call the view, then apply view, exception, and
        template_response middleware. This method is everything that happens
        inside the request/response middleware.
        

## BaseHandler._get_response_async#for:middleware_method in self._view_middleware {lead}
Apply view middleware.

## BaseHandler._get_response_async#if:response is None/if:not asyncio.iscoroutinefunction(wrapped_callback) {lead}
If it is a synchronous view, run it in a subthread

## BaseHandler._get_response_async#call:self.check_response {lead}
Complain if the view returned None or an uncalled coroutine.

## BaseHandler._get_response_async#if:hasattr(response, 'render') and callable(response.render) {lead}
If the response supports deferred rendering, apply template
response middleware and then render the response

## BaseHandler._get_response_async#if:hasattr(response, 'render') and callable(response.render)/for:middleware_method in self._template_response_middleware/call:self.check_response {lead}
Complain if the template response middleware returned None or
an uncalled coroutine.

## BaseHandler._get_response_async#if:asyncio.iscoroutine(response) {lead}
Make sure the response is not a coroutine

## BaseHandler.resolve_request {doc}

        Retrieve/set the urlconf for the request. Return the view resolved,
        with its args and kwargs.
        

## BaseHandler.resolve_request#if:hasattr(request, 'urlconf') {lead}
Work out the resolver.

## BaseHandler.resolve_request#assign:resolver_match {lead}
Resolve the view, and assign the match object back to the request.

## BaseHandler.check_response {doc}

        Raise an error if the view returned None or an uncalled coroutine.
        

## BaseHandler.check_response#if:not name/if:isinstance(callback, types.FunctionType) {trail}
FBV

## BaseHandler.check_response#if:not name/if:isinstance(callback, types.FunctionType)/else {trail}
CBV

## BaseHandler.make_view_atomic {lead}
Other utility methods.

## BaseHandler.process_exception_by_middleware {doc}

        Pass the exception to the exception middleware. If no middleware
        return a response for this exception, return None.
        

## reset_urlconf {doc}
Reset the URLconf after each request is finished.
