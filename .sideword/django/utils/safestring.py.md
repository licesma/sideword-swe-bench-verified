---
style: plain
---

## <module> {doc}

Functions for working with "safe strings": strings that can be displayed safely
without further escaping in HTML. Marking something as a "safe string" means
that the producer of the string has already turned characters that should not
be interpreted by the HTML engine (e.g. '<') into the appropriate entities.


## SafeData.__html__ {doc}

        Return the html representation of a string for interoperability.

        This allows other template engines to understand Django's SafeData.
        

## SafeString {doc}

    A str subclass that has been specifically marked as "safe" for HTML output
    purposes.
    

## SafeString.__add__ {doc}

        Concatenating a safe string with another safe bytestring or
        safe string is safe. Otherwise, the result is no longer safe.
        

## SafeText {trail}
For backwards compatibility since Django 2.0.

## mark_safe {doc}

    Explicitly mark a string as safe for (HTML) output purposes. The returned
    object can be used everywhere a string is appropriate.

    If used on a method as a decorator, mark the returned data as safe.

    Can be called multiple times on a single string.
    
