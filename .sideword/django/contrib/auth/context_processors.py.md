---
style: plain
---

## <module> {lead}
PermWrapper and PermLookupDict proxy the permissions system into objects that
the template system can understand.

## PermLookupDict.__iter__#raise:TypeError {lead}
To fix 'item in perms.someapp' and __getitem__ interaction we need to
define __iter__. See #18979 for details.

## PermLookupDict.__nonzero__ {trail}
Python 2 compatibility

## PermWrapper.__iter__#raise:TypeError {lead}
I am large, I contain multitudes.

## PermWrapper.__contains__ {doc}

        Lookup by "someapp" or "someapp.someperm" in perms.
        

## PermWrapper.__contains__#if:'.' not in perm_name/return {lead}
The name refers to module.

## auth {doc}

    Returns context variables required by apps that use Django's authentication
    system.

    If there is no 'user' attribute in the request, uses AnonymousUser (from
    django.contrib.auth).
    
