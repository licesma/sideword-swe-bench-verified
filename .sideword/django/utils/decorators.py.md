---
style: plain
---

## <module> {doc}
Functions that help with dynamically creating decorators for views.

## _update_method_wrapper.dummy#decorator:decorator {lead}
_multi_decorate()'s bound_method isn't available in this scope. Cheat by
using it on a dummy function.

## _multi_decorate {doc}

    Decorate `method` with one or more function decorators. `decorators` can be
    a single decorator or an iterable of decorators.
    

## _multi_decorate#if:hasattr(decorators, '__iter__')/assign:decorators {lead}
Apply a list/tuple of decorators if 'decorators' is one. Decorator
functions are applied so that the call order is the same as the
order in which they appear in the iterable.

## _multi_decorate._wrapper#assign:bound_method {lead}
bound_method has the signature that 'decorator' expects i.e. no
'self' argument, but it's a closure over self so it can call
'func'. Also, wrap method.__get__() in a function because new
attributes can't be set on bound method objects, only on functions.

## _multi_decorate#for:dec in decorators {lead}
Copy any attributes that a decorator adds to the function it decorates.

## _multi_decorate#call:update_wrapper {lead}
Preserve any existing attributes of 'method', including the name.

## method_decorator {doc}

    Convert a function decorator into a method decorator
    

## method_decorator._dec {lead}
'obj' can be a class or a function. If 'obj' is a function at the time it
is passed to _dec,  it will eventually be a method of the class it is
defined on. If 'obj' is a class, the 'name' is required to be the name
of the method that will be decorated.

## method_decorator#if:not hasattr(decorator, '__iter__') {lead}
Don't worry about making _dec look similar to a list/tuple as it's rather
meaningless.

## method_decorator#assign:obj {lead}
Change the name to aid debugging.

## decorator_from_middleware_with_args {doc}

    Like decorator_from_middleware, but return a function
    that accepts the arguments to be passed to the middleware_class.
    Use like::

         cache_page = decorator_from_middleware_with_args(CacheMiddleware)
         # ...

         @cache_page(3600)
         def my_view(request):
             # ...
    

## decorator_from_middleware {doc}

    Given a middleware class (not an instance), return a view decorator. This
    lets you use middleware functionality on a per-view basis. The middleware
    is created with no params passed.
    

## make_middleware_decorator._make_decorator._decorator._wrapped_view#if:hasattr(response, 'render') and callable(response.render)/if:hasattr(middleware, 'process_response') {lead}
Defer running of process_response until after the template
has been rendered:

## sync_and_async_middleware {doc}

    Mark a middleware factory as returning a hybrid middleware supporting both
    types of request.
    

## sync_only_middleware {doc}

    Mark a middleware factory as returning a sync middleware.
    This is the default.
    

## async_only_middleware {doc}
Mark a middleware factory as returning an async middleware.
