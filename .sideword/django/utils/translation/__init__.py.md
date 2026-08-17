---
style: plain
---

## <module> {doc}

Internationalization support.


## Trans {lead}
Here be dragons, so a short explanation of the logic won't hurt:
We are trying to solve two problems: (1) access settings, in particular
settings.USE_I18N, as late as possible, so that modules can be imported
without having to first configure Django, and (2) if some other code creates
a reference to one of these functions, don't break that reference when we
replace the functions with their real counterparts (once we do access the
settings).

## Trans {doc}

    The purpose of this class is to store the actual translation function upon
    receiving the first call to that function. After this is done, changes to
    USE_I18N will have no effect to which function is served upon request. If
    your tests rely on changing USE_I18N, you can delete all the functions
    from _trans.__dict__.

    Note that storing the function with setattr will have a noticeable
    performance effect, as access to the function goes the normal path,
    instead of using __getattr__.
    

## <module>#del:Trans {lead}
The Trans class is no more needed, so remove it from the namespace.

## lazy_number.NumberAwareString.__nonzero__ {trail}
Python 2 compatibility

## lazy_number.NumberAwareString.__mod__#try/except:TypeError/pass {lead}
String doesn't contain a placeholder for the number

## _string_concat {doc}

    Lazy variant of string concatenation, needed for translations that are
    constructed from multiple parts.
    
