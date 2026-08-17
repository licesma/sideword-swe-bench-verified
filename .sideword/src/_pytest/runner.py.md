---
style: sphinx
---

## <module> {doc}
Basic collect and runtest protocol implementations.

## pytest_addoption {lead}

pytest plugin hooks.

## runtestprotocol#if:hasrequest and not item._request/call:item._initrequest {lead}
This only happens if the item is re-run, as is done by
pytest-rerunfailures.

## runtestprotocol#if:hasrequest {lead}
After all teardown hooks have been called
want funcargs and request info to go away.

## show_test_item {doc}
Show test function, parameters and the fixtures of the test item.

## pytest_runtest_call#try~2/except:Exception/assign:sys.last_type {lead}
Store trace info to allow postmortem debugging

## pytest_runtest_call#try~2/except:Exception/assign:sys.last_traceback {lead}
Skip *this* frame

## _update_current_test_var {doc}
Update :envvar:`PYTEST_CURRENT_TEST` to reflect the current item and stage.

    If ``when`` is None, delete ``PYTEST_CURRENT_TEST`` from the environment.
    

## _update_current_test_var#if:when/assign:value~2 {lead}
don't allow null bytes on environment variables (see #2644, #2957)

## pytest_report_teststatus#if:report.when in ("setup", "teardown")/if:report.failed/return {lead}
     category, shortletter, verbose-word

## call_and_report {lead}

Implementation

## check_interactive_exception {doc}
Check whether the call raised an exception that should be reported as
    interactive.

## check_interactive_exception#if:call.excinfo is None/return {lead}
Didn't raise.

## check_interactive_exception#if:hasattr(report, "wasxfail")/return {lead}
Exception was expected.

## check_interactive_exception#if:isinstance(call.excinfo.value, (Skipped, bdb.BdbQuit))/return {lead}
Special control flow exception.

## CallInfo {doc}
Result/Exception info of a function invocation.

## CallInfo.excinfo {lead}
: The captured exception of the call, if it raised.

## CallInfo.start {lead}
: The system time when the call started, in seconds since the epoch.

## CallInfo.stop {lead}
: The system time when the call ended, in seconds since the epoch.

## CallInfo.duration {lead}
: The call duration, in seconds.

## CallInfo.when {lead}
: The context of invocation: "collect", "setup", "call" or "teardown".

## CallInfo.result {doc}
The return value of the call, if it didn't raise.

        Can only be accessed if excinfo is None.
        

## CallInfo.result#return {lead}
The cast is safe because an exception wasn't raised, hence
_result has the expected function return type (which may be
 None, that's why a cast and not an assert).

## CallInfo.from_call {doc}
Call func, wrapping the result in a CallInfo.

        :param func:
            The function to call. Called without arguments.
        :param when:
            The phase in which the function is called.
        :param reraise:
            Exception or exceptions that shall propagate if raised by the
            function, instead of being wrapped in the CallInfo.
        

## CallInfo.from_call#assign:precise_stop {lead}
use the perf counter

## pytest_make_collect_report#if:not call.excinfo/else/if:unittest is not None/call:skip_exceptions.append {lead}
Type ignored because unittest is loaded dynamically.

## SetupState {doc}
Shared state for setting up/tearing down test items or collectors
    in a session.

    Suppose we have a collection tree as follows:

    <Session session>
        <Module mod1>
            <Function item1>
        <Module mod2>
            <Function item2>

    The SetupState maintains a stack. The stack starts out empty:

        []

    During the setup phase of item1, setup(item1) is called. What it does
    is:

        push session to stack, run session.setup()
        push mod1 to stack, run mod1.setup()
        push item1 to stack, run item1.setup()

    The stack is:

        [session, mod1, item1]

    While the stack is in this shape, it is allowed to add finalizers to
    each of session, mod1, item1 using addfinalizer().

    During the teardown phase of item1, teardown_exact(item2) is called,
    where item2 is the next item to item1. What it does is:

        pop item1 from stack, run its teardowns
        pop mod1 from stack, run its teardowns

    mod1 was popped because it ended its purpose with item1. The stack is:

        [session]

    During the setup phase of item2, setup(item2) is called. What it does
    is:

        push mod2 to stack, run mod2.setup()
        push item2 to stack, run item2.setup()

    Stack:

        [session, mod2, item2]

    During the teardown phase of item2, teardown_exact(None) is called,
    because item2 is the last item. What it does is:

        pop item2 from stack, run its teardowns
        pop mod2 from stack, run its teardowns
        pop session from stack, run its teardowns

    Stack:

        []

    The end!
    

## SetupState.stack {lead~1}
The stack is in the dict insertion order.

## SetupState.stack {lead~2}
Node's finalizers.

## SetupState.stack {lead~3}
Node's exception, if its setup raised.

## SetupState.setup {doc}
Setup objects along the collector chain to the item.

## SetupState.setup#for:col, (finalizers, exc) in self.stack.items() {lead}
If a collector fails its setup, fail its entire subtree of items.
The setup is not retried for each item - the same exception is used.

## SetupState.setup#for:col in needed_collectors[len(self.stack) :]/assign:self.stack[col] {lead}
Push onto the stack.

## SetupState.addfinalizer {doc}
Attach a finalizer to the given node.

        The node must be currently active in the stack.
        

## SetupState.teardown_exact {doc}
Teardown the current stack up until reaching nodes that nextitem
        also descends from.

        When nextitem is None (meaning we're at the last item), the entire
        stack is torn down.
        

## SetupState.teardown_exact#while:self.stack/while:finalizers/try/except:TEST_OUTCOME/if:exc is None {lead}
XXX Only first exception will be seen by user,
    ideally all should be reported.
