---
style: plain
---

## <module> {doc}

A set of request processors that return dictionaries to be merged into a
template context. Each function takes the request object as its only parameter
and returns a dictionary to add to the context.

These are referenced from the 'context_processors' option of the configuration
of a DjangoTemplates backend and used by RequestContext.


## csrf {doc}

    Context processor that provides a CSRF token, or the string 'NOTPROVIDED' if
    it has not been provided by either a view decorator or the middleware
    

## csrf._get_val#if:token is None/return {lead}
In order to be able to provide debugging info in the
case of misconfiguration, we use a sentinel value
instead of returning an empty dict.

## debug {doc}

    Returns context variables helpful for debugging.
    

## debug#if:settings.DEBUG and request.META.get('REMOTE_ADDR') in settings.INTERNAL_IPS/assign:context_extras['sql_queries'] {lead}
Return a lazy reference that computes connection.queries on access,
to ensure it contains queries triggered after this function runs.

## static {doc}

    Adds static-related context variables to the context.
    

## media {doc}

    Adds media-related context variables to the context.
    
