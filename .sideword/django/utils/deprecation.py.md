---
style: plain
---

## RenameMethodsBase {doc}

    Handles the deprecation paths when renaming a method.

    It does the following:
        1) Define the new method if missing and complain about it.
        2) Define the old method if missing.
        3) Complain whenever an old method is called.

    See #15363 for more details.
    

## RenameMethodsBase.__new__#for:base in inspect.getmro(new_class)/for:renamed_method in cls.renamed_methods/if:not new_method and old_method {lead}
Define the new method if missing and complain about it

## RenameMethodsBase.__new__#for:base in inspect.getmro(new_class)/for:renamed_method in cls.renamed_methods/if:not old_method and new_method {lead}
Define the old method as a wrapped call to the new method.

## MiddlewareMixin._async_check {doc}

        If get_response is a coroutine function, turns us into async mode so
        a thread is not consumed during a whole request.
        

## MiddlewareMixin._is_coroutine {lead}
Mark the class as async-capable, but do the actual switch
inside __call__ to avoid swapping out dunder methods

## MiddlewareMixin.__call__#if:asyncio.iscoroutinefunction(self.get_response) {lead}
Exit out to async mode, if needed

## MiddlewareMixin.__acall__ {doc}

        Async version of __call__ that is swapped in when an async request
        is running.
        
