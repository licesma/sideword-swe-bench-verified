---
style: plain
---

## <module> {doc}
 run test suites written for nose. 

## pytest_runtest_makereport#if:call.excinfo and call.excinfo.errisinstance(get_skip_exceptions())/assign:call2 {lead}
let's substitute the excinfo with a pytest.skip one

## pytest_runtest_setup#if:is_potential_nosetest(item)/if:not call_optional(item.obj, "setup")/call:call_optional {lead}
call module level setup if there is no object level one

## pytest_runtest_setup#if:is_potential_nosetest(item)/call:item.session._setupstate.addfinalizer {lead}
XXX this implies we only call teardown when setup worked

## teardown_nose#if:is_potential_nosetest(item)/if:not call_optional(item.obj, "teardown") {post}
if hasattr(item.parent, '_nosegensetup'):
   #call_optional(item._nosegensetup, 'teardown')
   del item.parent._nosegensetup

## is_potential_nosetest#return {lead}
extra check needed since we do not do nose style setup/teardown
on direct unittest style classes

## call_optional#if:method is not None and not isfixture and callable(method)/call:method {lead}
If there's any problems allow the exception to raise rather than
silently ignoring them
