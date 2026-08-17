---
style: plain
---

## <module> {doc}

urllib3 - Thread-safe connection pooling and re-using.


## <module>#import:logging {lead}
Set default logging handler to avoid "No handler found" warnings.

## <module>#try {trail}
Python 2.7+

## add_stderr_logger {doc}

    Helper for quickly adding a StreamHandler to the logger. Useful for
    debugging.

    Returns the handler after adding it.
    

## add_stderr_logger#assign:logger {lead}
This method needs to be in this __init__.py to get the __name__ correct
even if urllib3 is vendored within another package.

## <module>#del:NullHandler {lead}
... Clean up.

## <module>#call:warnings.simplefilter~1 {lead}
SecurityWarning's always go off by default.

## <module>#call:warnings.simplefilter~2 {lead}
SubjectAltNameWarning's should go off once per host

## <module>#call:warnings.simplefilter~3 {lead}
InsecurePlatformWarning's don't vary between requests, so we keep it default.

## <module>#call:warnings.simplefilter~4 {lead}
SNIMissingWarnings should go off only once.

## disable_warnings {doc}

    Helper for quickly disabling all urllib3 warnings.
    
