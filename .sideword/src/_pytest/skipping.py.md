---
style: plain
---

## <module> {doc}
Support for skip/xfail functions and markers.

## pytest_configure#if:config.option.runxfail/import:pytest {lead}
yay a hack

## evaluate_condition {doc}
Evaluate a single skipif/xfail condition.

    If an old-style string condition is given, it is eval()'d, otherwise the
    condition is bool()'d. If this fails, an appropriately formatted pytest.fail
    is raised.

    Returns (result, reason). The reason is only relevant if the result is True.
    

## evaluate_condition#if:isinstance(condition, str) {lead}
String condition.

## evaluate_condition#if:isinstance(condition, str)/else {lead}
Boolean condition.

## evaluate_condition#if:reason is None/if:isinstance(condition, str)/else/assign:msg {lead}
XXX better be checked at collection time

## Skip {doc}
The result of evaluate_skip_marks().

## evaluate_skip_marks {doc}
Evaluate skip and skipif marks on item, returning Skip if triggered.

## evaluate_skip_marks#for:mark in item.iter_markers(name="skipif")/if:not conditions {lead}
Unconditional.

## evaluate_skip_marks#for:mark in item.iter_markers(name="skipif")/for:condition in conditions {lead}
If any of the conditions are true.

## Xfail {doc}
The result of evaluate_xfail_marks().

## evaluate_xfail_marks {doc}
Evaluate xfail marks on item, returning Xfail if triggered.

## evaluate_xfail_marks#for:mark in item.iter_markers(name="xfail")/if:not conditions {lead}
Unconditional.

## evaluate_xfail_marks#for:mark in item.iter_markers(name="xfail")/for:condition in conditions {lead}
If any of the conditions are true.

## xfailed_key {lead}
Saves the xfail mark evaluation. Can be refreshed during call if None.

## pytest_runtest_call#assign:xfailed~2 {lead}
The test run may have added an xfail mark dynamically.

## pytest_runtest_makereport#if:item.config.option.runxfail/pass {trail}
don't interfere
