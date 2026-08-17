---
style: plain
---

## convert_exception_to_response {doc}

    Wrap the given get_response callable in exception-to-response conversion.

    All exceptions will be converted. All known 4xx exceptions (Http404,
    PermissionDenied, MultiPartParserError, SuspiciousOperation) will be
    converted to the appropriate response, and all other exceptions will be
    converted to 500 responses.

    This decorator is automatically applied to all middleware to ensure that
    no middleware leaks an exception and that the next middleware in the stack
    can rely on getting a response instead of an exception.
    

## response_for_exception#if:isinstance(exc, Http404)/elif:isinstance(exc, SuspiciousOperation)/assign:security_logger {lead}
The request logger receives events for any problematic request
The security logger receives events for all SuspiciousOperations

## response_for_exception#if:isinstance(exc, Http404)/elif:isinstance(exc, SystemExit)/raise {lead}
Allow sys.exit() to actually exit. See tickets #1023 and #4701

## response_for_exception#if:not getattr(response, 'is_rendered', True) and callable(getattr(response, 'render', None)) {lead}
Force a TemplateResponse to be rendered.

## get_exception_response#try/try {lead}
Unfortunately, inspect.getargspec result is not trustable enough
depending on the callback wrapping in decorators (frequent for handlers).
Falling back on try/except:

## handle_uncaught_exception {doc}

    Processing for any otherwise uncaught exceptions (those that will
    generate HTTP 500 responses).
    

## handle_uncaught_exception#assign:callback, param_dict {lead}
Return an HttpResponse that displays a friendly error message.
