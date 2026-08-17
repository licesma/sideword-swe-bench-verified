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
    

## response_for_exception#if:isinstance(exc, Http404)/elif:isinstance(exc, SuspiciousOperation)/if:isinstance(exc, (RequestDataTooBig, TooManyFieldsSent))/call:request._mark_post_parse_error {lead}
POST data can't be accessed again, otherwise the original
exception would be raised.

## response_for_exception#if:isinstance(exc, Http404)/elif:isinstance(exc, SuspiciousOperation)/assign:security_logger {lead}
The request logger receives events for any problematic request
The security logger receives events for all SuspiciousOperations

## response_for_exception#if:not getattr(response, 'is_rendered', True) and callable(getattr(response, 'render', None)) {lead}
Force a TemplateResponse to be rendered.

## handle_uncaught_exception {doc}

    Processing for any otherwise uncaught exceptions (those that will
    generate HTTP 500 responses).
    

## handle_uncaught_exception#assign:callback {lead}
Return an HttpResponse that displays a friendly error message.
