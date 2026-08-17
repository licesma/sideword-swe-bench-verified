---
style: plain
---

## <module> {doc}
 basic collect and runtest protocol implementations 

## pytest_addoption {lead}

pytest plugin hooks

## runtestprotocol#if:hasrequest {lead}
after all teardown hooks have been called
want funcargs and request info to go away

## show_test_item {doc}
Show test function, parameters and the fixtures of the test item.

## pytest_runtest_call#try/except:Exception/assign:type, value, tb {lead}
Store trace info to allow postmortem debugging

## pytest_runtest_call#try/except:Exception/assign:tb {trail}
Skip *this* frame

## pytest_runtest_call#try/except:Exception/del:type, value, tb {trail}
Get rid of these in this frame

## _update_current_test_var {doc}

    Update PYTEST_CURRENT_TEST to reflect the current item and stage.

    If ``when`` is None, delete PYTEST_CURRENT_TEST from the environment.
    

## _update_current_test_var#if:when/assign:value~2 {lead}
don't allow null bytes on environment variables (see #2644, #2957)

## pytest_report_teststatus#if:report.when in ("setup", "teardown")/if:report.failed/return {lead}
     category, shortletter, verbose-word

## call_and_report {lead}

Implementation

## CallInfo {doc}
 Result/Exception info a function invocation. 

## CallInfo.excinfo {lead}
Optional[ExceptionInfo]

## CallInfo.from_call#assign:start {lead}
: context of invocation: one of "setup", "call",
: "teardown", "memocollect"

## CallInfo.__repr__#if:self.excinfo is not None/else/assign:value {lead}
TODO: investigate unification

## pytest_make_collect_report#assign:rep.call {trail}
see collect_one_node

## SetupState {doc}
 shared state for setting up/tearing down test items or collectors. 

## SetupState.addfinalizer {doc}
 attach a finalizer to the given colitem.
        if colitem is None, this will add a finalizer that
        is called at the end of teardown_all().
        

## SetupState.addfinalizer#call:self._finalizers.setdefault(colitem, []).append {lead}
assert colitem in self.stack  # some unit tests don't setup stack :/

## SetupState._callfinalizers#while:finalizers/try/except:TEST_OUTCOME/if:exc is None {lead}
XXX Only first exception will be seen by user,
    ideally all should be reported.

## SetupState._teardown_towards#while:self.stack/try/except:TEST_OUTCOME/if:exc is None {lead}
XXX Only first exception will be seen by user,
    ideally all should be reported.

## SetupState.prepare {doc}
 setup objects along the collector chain to the test-method
            and teardown previously setup objects.

## SetupState.prepare#for:col in self.stack {lead}
check if the last collection node has raised an error
