---
style: plain
---

## StepwisePlugin.pytest_collection_modifyitems#for:item in items {lead}
Make a list of all tests that have been run before the last failing one.

## StepwisePlugin.pytest_collection_modifyitems#if:not found {lead}
If the previously failed test was not found among the test items,
do not skip any tests.

## StepwisePlugin.pytest_runtest_logreport#if:not self.active or "xfail" in report.keywords {lead}
Skip this hook if plugin is not active or the test is xfailed.

## StepwisePlugin.pytest_runtest_logreport#if:report.failed/if:self.skip/if:report.nodeid == self.lastfailed {lead}
Remove test from the failed ones (if it exists) and unset the skip option
to make sure the following tests will not be skipped.

## StepwisePlugin.pytest_runtest_logreport#if:report.failed/if:self.skip/else/assign:self.lastfailed {lead}
Mark test as the last failing and interrupt the test session.

## StepwisePlugin.pytest_runtest_logreport#if:report.failed/else/if:report.when == "call" {lead}
If the test was actually run and did pass.

## StepwisePlugin.pytest_runtest_logreport#if:report.failed/else/if:report.when == "call"/if:report.nodeid == self.lastfailed {lead}
Remove test from the failed ones, if exists.

## StepwisePlugin.pytest_sessionfinish#if:self.active/else/call:self.config.cache.set {lead}
Clear the list of failing tests if the plugin is not active.
