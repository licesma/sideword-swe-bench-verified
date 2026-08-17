---
style: plain
---

## catch_warnings_for_item {doc}
Context manager that catches warnings generated in the contained execution block.

    ``item`` can be None if we are not in the context of an item execution.

    Each warning captured triggers the ``pytest_warning_recorded`` hook.
    

## catch_warnings_for_item#with:warnings.catch_warnings(record=True)/assert:log is not None {lead}
mypy can't infer that record=True means log is not None; help it.

## catch_warnings_for_item#with:warnings.catch_warnings(record=True)/if:not sys.warnoptions/call:warnings.filterwarnings~1 {lead}
If user is not explicitly configuring warning filters, show deprecation warnings by default (#2908).

## catch_warnings_for_item#with:warnings.catch_warnings(record=True)/assign:nodeid {lead}
apply filters from "filterwarnings" marks

## warning_record_to_str {doc}
Convert a warnings.WarningMessage to a string.

## warning_record_to_str#if:warning_message.source is not None/try/else/if:tb is not None/assign:msg {lead}
Use a leading new line to better separate the (large) output
from the traceback to the previous warning text.

## warning_record_to_str#if:warning_message.source is not None/try/else/if:tb is not None/else/assign:url {lead}
No need for a leading new line.
