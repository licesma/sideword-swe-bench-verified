---
style: plain
---

## <module> {doc}

Global Django exception and warning classes.


## FieldDoesNotExist {doc}
The requested model field does not exist

## AppRegistryNotReady {doc}
The django.apps registry is not populated yet

## ObjectDoesNotExist {doc}
The requested object does not exist

## MultipleObjectsReturned {doc}
The query returned multiple objects when only one was expected.

## SuspiciousOperation {doc}
The user did something suspicious

## SuspiciousMultipartForm {doc}
Suspect MIME request in multipart form data

## SuspiciousFileOperation {doc}
A Suspicious filesystem operation was attempted

## DisallowedHost {doc}
HTTP_HOST header contains invalid value

## DisallowedRedirect {doc}
Redirect to scheme not in allowed list

## TooManyFieldsSent {doc}

    The number of fields in a GET or POST request exceeded
    settings.DATA_UPLOAD_MAX_NUMBER_FIELDS.
    

## RequestDataTooBig {doc}

    The size of the request (excluding any file uploads) exceeded
    settings.DATA_UPLOAD_MAX_MEMORY_SIZE.
    

## PermissionDenied {doc}
The user did not have permission to do that

## ViewDoesNotExist {doc}
The requested view does not exist

## MiddlewareNotUsed {doc}
This middleware is not used in this server configuration

## ImproperlyConfigured {doc}
Django is somehow improperly configured

## FieldError {doc}
Some kind of problem with a model field.

## ValidationError {doc}
An error while validating data.

## ValidationError.__init__ {doc}

        The `message` argument can be a single error, a list of errors, or a
        dictionary that maps field names to lists of errors. What we define as
        an "error" can be either a simple string or an instance of
        ValidationError with its message attribute set, and what we define as
        list or dictionary can be an actual `list` or `dict` or an instance
        of ValidationError with its `error_list` or `error_dict` attribute set.
        

## ValidationError.__init__#call:super(ValidationError, self).__init__ {lead}
PY2 can't pickle naive exception: http://bugs.python.org/issue1692335.

## ValidationError.__init__#if:isinstance(message, ValidationError)/if:hasattr(message, 'error_dict')/elif:not hasattr(message, 'message' if six.PY3 else 'code') {lead}
PY2 has a `message` property which is always there so we can't
duck-type on it. It was introduced in Python 2.5 and already
deprecated in Python 2.6.

## ValidationError.__init__#if:isinstance(message, dict)/elif:isinstance(message, list)/for:message in message/if:not isinstance(message, ValidationError) {lead}
Normalize plain strings to instances of ValidationError.

## ValidationError.message_dict#call:getattr {lead}
Trigger an AttributeError if this ValidationError
doesn't have an error_dict.

## EmptyResultSet {doc}
A database query predicate is impossible.
