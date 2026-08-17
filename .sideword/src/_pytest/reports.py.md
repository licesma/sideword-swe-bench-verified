---
style: plain
---

## BaseReport.__getattr__ {lead}
Can have arbitrary fields given to __init__().

## BaseReport.longreprtext {doc}
Read-only property that returns the full string representation of
        ``longrepr``.

        .. versionadded:: 3.0
        

## BaseReport.caplog {doc}
Return captured log lines, if log capturing is enabled.

        .. versionadded:: 3.5
        

## BaseReport.capstdout {doc}
Return captured text from stdout, if capturing is enabled.

        .. versionadded:: 3.0
        

## BaseReport.capstderr {doc}
Return captured text from stderr, if capturing is enabled.

        .. versionadded:: 3.0
        

## BaseReport.passed {doc}
Whether the outcome is passed.

## BaseReport.failed {doc}
Whether the outcome is failed.

## BaseReport.skipped {doc}
Whether the outcome is skipped.

## BaseReport.fspath {doc}
The path portion of the reported node, as a string.

## BaseReport.count_towards_summary {doc}
**Experimental** Whether this report should be counted towards the
        totals shown at the end of the test session: "1 passed, 1 failure, etc".

        .. note::

            This function is considered **experimental**, so beware that it is subject to changes
            even in patch releases.
        

## BaseReport.head_line {doc}
**Experimental** The head line shown with longrepr output for this
        report, more commonly during traceback representation during
        failures::

            ________ Test.foo ________


        In the example above, the head_line is "Test.foo".

        .. note::

            This function is considered **experimental**, so beware that it is subject to changes
            even in patch releases.
        

## BaseReport._to_json {doc}
Return the contents of this report as a dict of builtin entries,
        suitable for serialization.

        This was originally the serialize_report() function from xdist (ca03269).

        Experimental method.
        

## BaseReport._from_json {doc}
Create either a TestReport or CollectReport, depending on the calling class.

        It is the callers responsibility to know which class to pass here.

        This was originally the serialize_report() function from xdist (ca03269).

        Experimental method.
        

## TestReport {doc}
Basic test report object (also used for setup and teardown calls if
    they fail).

    Reports can contain arbitrary extra attributes.
    

## TestReport.nodeid {lead}
: Normalized collection nodeid.

## TestReport.location {lead}
: A (filesystempath, lineno, domaininfo) tuple indicating the
: actual location of a test item - it might be different from the
: collected one e.g. if a method is inherited from a different module.

## TestReport.keywords {lead}
: A name -> value dictionary containing all keywords and
: markers associated with a test invocation.

## TestReport.outcome {lead}
: Test outcome, always one of "passed", "failed", "skipped".

## TestReport.longrepr {lead}
: None or a failure representation.

## TestReport.when {lead}
: One of 'setup', 'call', 'teardown' to indicate runtest phase.

## TestReport.user_properties {lead}
: User properties is a list of tuples (name, value) that holds user
: defined properties of the test.

## TestReport.sections {lead}
: Tuples of str ``(heading, content)`` with extra information
: for the test report. Used by pytest to add text captured
: from ``stdout``, ``stderr``, and intercepted logging events. May
: be used by other plugins to add arbitrary information to reports.

## TestReport.duration {lead}
: Time it took to run just the test.

## TestReport.from_item_and_call {doc}
Create and fill a TestReport with standard item and call info.

## TestReport.from_item_and_call#assert:when != "collect" {lead}
Remove "collect" from the Literal type -- only for collection calls.

## TestReport.from_item_and_call#if:not call.excinfo/else/if:not isinstance(excinfo, ExceptionInfo)/else/if:call.when == "call"/else {trail}
exception in setup or teardown

## CollectReport {doc}
Collection report object.

    Reports can contain arbitrary extra attributes.
    

## CollectReport.nodeid {lead}
: Normalized collection nodeid.

## CollectReport.outcome {lead}
: Test outcome, always one of "passed", "failed", "skipped".

## CollectReport.longrepr {lead}
: None or a failure representation.

## CollectReport.result {lead}
: The collected items and collection nodes.

## CollectReport.sections {lead}
: Tuples of str ``(heading, content)`` with extra information
: for the test report. Used by pytest to add text captured
: from ``stdout``, ``stderr``, and intercepted logging events. May
: be used by other plugins to add arbitrary information to reports.

## pytest_report_to_serializable#return {lead}
TODO: Check if this is actually reachable.

## _report_to_json {doc}
Return the contents of this report as a dict of builtin entries,
    suitable for serialization.

    This was originally the serialize_report() function from xdist (ca03269).
    

## _report_to_json.serialize_exception_longrepr#assign:longrepr {lead}
TODO: Investigate whether the duck typing is really necessary here.

## _report_to_json#for:name in d/if:isinstance(d[name], os.PathLike)/elif:name == "result"/assign:d[name] {trail}
for now

## _report_kwargs_from_json {doc}
Return **kwargs that can be used to construct a TestReport or
    CollectReport instance.

    This was originally the serialize_report() function from xdist (ca03269).
    
