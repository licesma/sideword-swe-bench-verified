---
style: plain
---

## <module> {doc}
Discover and run std-library "unittest" style tests.

## pytest_pycollect_makeitem#try {lead}
Has unittest been imported and is obj a subclass of its TestCase?

## pytest_pycollect_makeitem#try/if:not issubclass(obj, ut.TestCase) {lead}
Type ignored because `ut` is an opaque module.

## pytest_pycollect_makeitem#assign:item {lead}
Yes, so let's collect it.

## UnitTestCase.nofuncargs {lead}
Marker for fixturemanger.getfixtureinfo()
to declare that our children do not support funcargs.

## UnitTestCase.collect#if:not foundsomething/if:runtest is not None/if:ut is None or runtest != ut.TestCase.runTest {lead}
Type ignored because `ut` is an opaque module.

## UnitTestCase._inject_setup_teardown_fixtures {doc}
Injects a hidden auto-use fixture to invoke setUpClass/setup_method and corresponding
        teardown functions (#517).

## _make_xunit_fixture.cleanup {post}
Use a unique name to speed up lookup.

## _make_xunit_fixture.fixture#if:setup is not None/try/except:Exception {lead}
unittest does not call the cleanup function for every BaseException, so we
follow this here.

## TestCaseFunction._getobj#return {lead}
Unlike a regular Function in a Class, where `item.obj` returns
a *bound* method (attached to an instance), TestCaseFunction's
`obj` returns an *unbound* method (not attached to an instance).
This inconsistency is probably not desirable, but needs some
consideration before changing.

## TestCaseFunction._explicit_tearDown {lead}
A bound method to be called during teardown() if set (see 'runtest()').

## TestCaseFunction._addexcinfo#assign:rawexcinfo {lead}
Unwrap potential exception info (see twisted trial support below).

## TestCaseFunction._addexcinfo#try/expr:excinfo.value {lead}
Invoke the attributes to trigger storing the traceback
trial causes some issue there.

## TestCaseFunction.addUnexpectedSuccess#try {lead}
Preserve unittest behaviour - fail the test. Explicitly not an XPASS.

## TestCaseFunction.runtest#if:is_async_function(self.obj) {lead}
Let the unittest framework handle async functions.

## TestCaseFunction.runtest#if:is_async_function(self.obj)/call:self._testcase {lead}
Type ignored because self acts as the TestResult, but is not actually one.

## TestCaseFunction.runtest#if:is_async_function(self.obj)/else/if:self.config.getoption("usepdb") and not _is_skipped(self.obj) {lead}
When --pdb is given, we want to postpone calling tearDown() otherwise
when entering the pdb prompt, tearDown() would have probably cleaned up
instance variables, which makes it difficult to debug.
Arguably we could always postpone tearDown(), but this changes the moment where the
TestCase instance interacts with the results object, so better to only do it
when absolutely needed.

## TestCaseFunction.runtest#if:is_async_function(self.obj)/else/call:setattr {lead}
We need to update the actual bound method with self.obj, because
wrap_pytest_function_for_tracing replaces self.obj by a wrapper.

## pytest_runtest_makereport#assign:unittest {lead}
Convert unittest.SkipTest to pytest.skip.
This is actually only needed for nose, which reuses unittest.SkipTest for
its own nose.SkipTest. For unittest TestCases, SkipTest is already
handled internally, and doesn't reach here.

## pytest_runtest_protocol#decorator:hookimpl {lead}
Twisted trial support.

## _is_skipped {doc}
Return True if the given object has been marked with @unittest.skip.
