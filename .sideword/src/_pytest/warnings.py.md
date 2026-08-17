---
style: sphinx
---

## _setoption {doc}

    Copy of the warning._setoption function but does not escape arguments.
    

## catch_warnings_for_item {doc}

    Context manager that catches warnings generated in the contained execution block.

    ``item`` can be None if we are not in the context of an item execution.

    Each warning captured triggers the ``pytest_warning_captured`` hook.
    

## catch_warnings_for_item#with:warnings.catch_warnings(record=True)/if:not sys.warnoptions/call:warnings.filterwarnings~1 {lead}
if user is not explicitly configuring warning filters, show deprecation warnings by default (#2908)

## catch_warnings_for_item#with:warnings.catch_warnings(record=True)/for:arg in inifilters {lead}
filters should have this precedence: mark, cmdline options, ini
filters should be applied in the inverse order of precedence

## warning_record_to_str {doc}
Convert a warnings.WarningMessage to a string.

    This takes lot of unicode shenaningans into account for Python 2.
    When Python 2 support is dropped this function can be greatly simplified.
    

## _issue_warning_captured {doc}

    This function should be used instead of calling ``warnings.warn`` directly when we are in the "configure" stage:
    at this point the actual options might not have been set, so we manually trigger the pytest_warning_captured
    hook so we can display this warnings in the terminal. This is a hack until we can sort out #2891.

    :param warning: the warning instance.
    :param hook: the hook caller
    :param stacklevel: stacklevel forwarded to warnings.warn
    
