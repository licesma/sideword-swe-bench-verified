---
style: plain
---

## <module> {doc}

Functions for working with "safe strings": strings that can be displayed safely
without further escaping in HTML. Marking something as a "safe string" means
that the producer of the string has already turned characters that should not
be interpreted by the HTML engine (e.g. '<') into the appropriate entities.


## EscapeBytes {doc}

    A byte string that should be HTML-escaped when output.
    

## EscapeText {doc}

    A unicode string object that should be HTML-escaped when output.
    

## EscapeUnicode {lead}
backwards compatibility for Python 2

## SafeData.__html__ {doc}

        Returns the html representation of a string for interoperability.

        This allows other template engines to understand Django's SafeData.
        

## SafeBytes {doc}

    A bytes subclass that has been specifically marked as "safe" (requires no
    further escaping) for HTML output purposes.
    

## SafeBytes.__add__ {doc}

        Concatenating a safe byte string with another safe byte string or safe
        unicode string is safe. Otherwise, the result is no longer safe.
        

## SafeBytes._proxy_method {doc}

        Wrap a call to a normal unicode method up so that we return safe
        results. The method that is being wrapped is passed in the 'method'
        argument.
        

## SafeText {doc}

    A unicode (Python 2) / str (Python 3) subclass that has been specifically
    marked as "safe" for HTML output purposes.
    

## SafeText.__add__ {doc}

        Concatenating a safe unicode string with another safe byte string or
        safe unicode string is safe. Otherwise, the result is no longer safe.
        

## SafeText._proxy_method {doc}

        Wrap a call to a normal unicode method up so that we return safe
        results. The method that is being wrapped is passed in the 'method'
        argument.
        

## SafeUnicode {lead}
backwards compatibility for Python 2

## mark_safe {doc}

    Explicitly mark a string as safe for (HTML) output purposes. The returned
    object can be used everywhere a string or unicode object is appropriate.

    If used on a method as a decorator, mark the returned data as safe.

    Can be called multiple times on a single string.
    

## mark_for_escaping {doc}

    Explicitly mark a string as requiring HTML escaping upon output. Has no
    effect on SafeData subclasses.

    Can be called multiple times on a single string (the resulting escaping is
    only applied once).
    
