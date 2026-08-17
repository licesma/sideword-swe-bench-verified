---
style: plain
---

## pytest_configure#if:config.option.stepwise_skip/assign:config.option.stepwise {lead}
allow --stepwise-skip to work on it's own merits.

## pytest_sessionfinish#if:not session.config.getoption("stepwise")/call:session.config.cache.set {lead}
Clear the list of failing tests if the plugin is not active.

## StepwisePlugin.pytest_collection_modifyitems#assign:failed_index {lead}
check all item nodes until we find a match on last failed

## StepwisePlugin.pytest_collection_modifyitems#if:failed_index is None {lead}
If the previously failed test was not found among the test items,
do not skip any tests.

## StepwisePlugin.pytest_runtest_logreport#if:report.failed/if:self.skip/if:report.nodeid == self.lastfailed {lead}
Remove test from the failed ones (if it exists) and unset the skip option
to make sure the following tests will not be skipped.

## StepwisePlugin.pytest_runtest_logreport#if:report.failed/if:self.skip/else/assign:self.lastfailed {lead}
Mark test as the last failing and interrupt the test session.

## StepwisePlugin.pytest_runtest_logreport#if:report.failed/else/if:report.when == "call" {lead}
If the test was actually run and did pass.

## StepwisePlugin.pytest_runtest_logreport#if:report.failed/else/if:report.when == "call"/if:report.nodeid == self.lastfailed {lead}
Remove test from the failed ones, if exists.
