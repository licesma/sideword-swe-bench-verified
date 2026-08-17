---
style: plain
---

## BaseReport.longreprtext {doc}

        Read-only property that returns the full string representation
        of ``longrepr``.

        .. versionadded:: 3.0
        

## BaseReport.caplog {doc}
Return captured log lines, if log capturing is enabled

        .. versionadded:: 3.5
        

## BaseReport.capstdout {doc}
Return captured text from stdout, if capturing is enabled

        .. versionadded:: 3.0
        

## BaseReport.capstderr {doc}
Return captured text from stderr, if capturing is enabled

        .. versionadded:: 3.0
        

## BaseReport.count_towards_summary {doc}

        **Experimental**

        Returns True if this report should be counted towards the totals shown at the end of the
        test session: "1 passed, 1 failure, etc".

        .. note::

            This function is considered **experimental**, so beware that it is subject to changes
            even in patch releases.
        

## BaseReport.head_line {doc}

        **Experimental**

        Returns the head line shown with longrepr output for this report, more commonly during
        traceback representation during failures::

            ________ Test.foo ________


        In the example above, the head_line is "Test.foo".

        .. note::

            This function is considered **experimental**, so beware that it is subject to changes
            even in patch releases.
        

## BaseReport._to_json {doc}

        This was originally the serialize_report() function from xdist (ca03269).

        Returns the contents of this report as a dict of builtin entries, suitable for
        serialization.

        Experimental method.
        

## BaseReport._to_json#for:name in d/if:isinstance(d[name], (py.path.local, Path))/elif:name == "result"/assign:d[name] {trail}
for now

## BaseReport._from_json {doc}

        This was originally the serialize_report() function from xdist (ca03269).

        Factory method that returns either a TestReport or CollectReport, depending on the calling
        class. It's the callers responsibility to know which class to pass here.

        Experimental method.
        

## TestReport {doc}
 Basic test report object (also used for setup and teardown calls if
    they fail).
    

## TestReport.nodeid {lead}
: normalized collection node id

## TestReport.location {lead}
: a (filesystempath, lineno, domaininfo) tuple indicating the
: actual location of a test item - it might be different from the
: collected one e.g. if a method is inherited from a different module.

## TestReport.keywords {lead}
: a name -> value dictionary containing all keywords and
: markers associated with a test invocation.

## TestReport.outcome {lead}
: test outcome, always one of "passed", "failed", "skipped".

## TestReport.longrepr {lead}
: None or a failure representation.

## TestReport.when {lead}
: one of 'setup', 'call', 'teardown' to indicate runtest phase.

## TestReport.user_properties {lead}
: user properties is a list of tuples (name, value) that holds user
: defined properties of the test

## TestReport.sections {lead}
: list of pairs ``(str, str)`` of extra information which needs to
: marshallable. Used by pytest to add captured text
: from ``stdout`` and ``stderr``, but may be used by other plugins
: to add arbitrary information to reports.

## TestReport.duration {lead}
: time it took to run just the test

## TestReport.from_item_and_call {doc}

        Factory method to create and fill a TestReport with standard item and call info.
        

## TestReport.from_item_and_call#if:not call.excinfo/else/if:not isinstance(excinfo, ExceptionInfo)/else/if:call.when == "call"/else {trail}
exception in setup or teardown
