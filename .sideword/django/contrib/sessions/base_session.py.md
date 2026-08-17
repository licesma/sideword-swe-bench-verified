---
style: plain
---

## <module> {doc}

This module allows importing AbstractBaseSession even
when django.contrib.sessions is not in INSTALLED_APPS.


## BaseSessionManager.encode {doc}

        Return the given session dictionary serialized and encoded as a string.
        

## BaseSessionManager.save#if:session_dict/else/call:s.delete {trail}
Clear sessions with no data.
