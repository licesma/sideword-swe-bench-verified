---
style: plain
---

## <module> {doc}
Run testsuites written for nose.

## pytest_runtest_setup#if:isinstance(item, TestCaseFunction) {lead}
Don't do nose style setup/teardown on direct unittest style classes.

## pytest_runtest_setup#assign:func {lead}
Capture the narrowed type of item for the teardown closure,
see https://github.com/python/mypy/issues/2608

## pytest_runtest_setup#call:func.addfinalizer/arg:lambda: call_optional(func.obj, "teardown") {post}
NOTE: Module- and class-level fixtures are handled in python.py
with `pluginmanager.has_plugin("nose")` checks.
It would have been nicer to implement them outside of core, but
it's not straightforward.

## call_optional#call:method {lead}
If there are any problems allow the exception to raise rather than
silently ignoring it.
