---
style: sphinx
---

## UnexpectedUnicodeError {doc}
Raised in places where we want some better error reporting for
    unexpected unicode or binary data.
    

## DebugFilesKeyError {doc}
Raised from request.files during debugging.  The idea is that it can
    provide a better error message than just a generic KeyError/BadRequest.
    

## FormDataRoutingRedirect {doc}
This exception is raised in debug mode if a routing redirect
    would cause the browser to drop the method or body. This happens
    when method is not GET, HEAD or OPTIONS and the status code is not
    307 or 308.
    

## attach_enctype_error_multidict {doc}
Patch ``request.files.__getitem__`` to raise a descriptive error
    about ``enctype=multipart/form-data``.

    :param request: The request to patch.
    :meta private:
    

## explain_template_loading_attempts {doc}
This should help developers understand what failed
