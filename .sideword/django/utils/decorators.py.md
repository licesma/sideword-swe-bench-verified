---
style: plain
---

## <module> {doc}
Functions that help with dynamically creating decorators for views.

## method_decorator {doc}

    Converts a function decorator into a method decorator
    

## method_decorator._dec {lead}
'obj' can be a class or a function. If 'obj' is a function at the time it
is passed to _dec,  it will eventually be a method of the class it is
defined on. If 'obj' is a class, the 'name' is required to be the name
of the method that will be decorated.

## method_decorator._dec.decorate {doc}

            Apply a list/tuple of decorators if decorator is one. Decorator
            functions are applied so that the call order is the same as the
            order in which they appear in the iterable.
            

## method_decorator._dec._wrapper#return {lead}
bound_func has the signature that 'decorator' expects i.e.  no
'self' argument, but it is a closure over self so it can call
'func' correctly.

## method_decorator._dec._wrapper {post}
In case 'decorator' adds attributes to the function it decorates, we
want to copy those. We don't have access to bound_func in this scope,
but we can cheat by using it on a dummy function.

## method_decorator._dec#call:update_wrapper~2 {lead}
Need to preserve any existing attributes of 'func', including the name.

## method_decorator#if:not hasattr(decorator, '__iter__') {lead}
Don't worry about making _dec look similar to a list/tuple as it's rather
meaningless.

## method_decorator#if:hasattr(decorator, '__name__') {lead}
Change the name to aid debugging.

## decorator_from_middleware_with_args {doc}

    Like decorator_from_middleware, but returns a function
    that accepts the arguments to be passed to the middleware_class.
    Use like::

         cache_page = decorator_from_middleware_with_args(CacheMiddleware)
         # ...

         @cache_page(3600)
         def my_view(request):
             # ...
    

## decorator_from_middleware {doc}

    Given a middleware class (not an instance), returns a view decorator. This
    lets you use middleware functionality on a per-view basis. The middleware
    is created with no params passed.
    

## available_attrs {doc}

    Return the list of functools-wrappable attributes on a callable.
    This is required as a workaround for http://bugs.python.org/issue3445
    under Python 2.
    

## make_middleware_decorator._make_decorator._decorator._wrapped_view#if:hasattr(response, 'render') and callable(response.render)/if:hasattr(middleware, 'process_response') {lead}
Defer running of process_response until after the template
has been rendered:

## ContextDecorator {lead}
ContextDecorator was introduced in Python 3.2
See https://docs.python.org/3/library/contextlib.html#contextlib.ContextDecorator

## ContextDecorator {doc}

        A base class that enables a context manager to also be used as a decorator.
        
