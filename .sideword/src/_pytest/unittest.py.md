---
style: plain
---

## <module> {doc}
 discovery and running of std-library "unittest" style tests. 

## pytest_pycollect_makeitem#try {lead}
has unittest been imported and is obj a subclass of its TestCase?

## pytest_pycollect_makeitem#return {lead}
yes, so let's collect it

## UnitTestCase.nofuncargs {lead}
marker for fixturemanger.getfixtureinfo()
to declare that our children do not support funcargs

## UnitTestCase._inject_setup_teardown_fixtures {doc}
Injects a hidden auto-use fixture to invoke setUpClass/setup_method and corresponding
        teardown functions (#517)

## TestCaseFunction._fix_unittest_skip_decorator {doc}

        The @unittest.skip decorator calls functools.wraps(self._testcase)
        The call to functools.wraps() fails unless self._testcase
        has a __name__ attribute. This is usually automatically supplied
        if the test is a function or method, but we need to add manually
        here.

        See issue #1169
        

## TestCaseFunction._addexcinfo#assign:rawexcinfo {lead}
unwrap potential exception info (see twisted trial support below)

## TestCaseFunction._addexcinfo#try/expr:excinfo.value {lead}
invoke the attributes to trigger storing the traceback
trial causes some issue there

## TestCaseFunction._handle_skip#assign:testMethod {lead}
implements the skipping machinery (see #2137)
analog to pythons Lib/unittest/case.py:run

## TestCaseFunction._handle_skip#if:getattr(self._testcase.__class__, "__unittest_skip__", False) or getattr( testMethod, "__unittest_skip__", False )/assign:skip_why {lead}
If the class or method was skipped.

## TestCaseFunction._handle_skip#if:getattr(self._testcase.__class__, "__unittest_skip__", False) or getattr( testMethod, "__unittest_skip__", False )/try {trail}
PY3, unittest2 on PY2

## TestCaseFunction._handle_skip#if:getattr(self._testcase.__class__, "__unittest_skip__", False) or getattr( testMethod, "__unittest_skip__", False )/try/except:TypeError {trail}
PY2

## TestCaseFunction.runtest#if:self.config.pluginmanager.get_plugin("pdbinvoke") is None/else/if:self._handle_skip() {lead}
disables tearDown and cleanups for post mortem debugging (see #1890)

## pytest_runtest_protocol#decorator:hookimpl {lead}
twisted trial support
