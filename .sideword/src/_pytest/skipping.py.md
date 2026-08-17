---
style: plain
---

## <module> {doc}
 support for skip/xfail functions and markers. 

## pytest_configure#if:config.option.runxfail/import:pytest {lead}
yay a hack

## pytest_runtest_setup#assign:item._skipped_by_mark {lead}
Check if skip or skipif are specified as pytest marks

## check_xfail_no_run {doc}
check xfail(run=False)

## check_strict_xfail {doc}
check xfail(strict=True) for the given PASSING test

## pytest_runtest_makereport#if:hasattr(item, "_unexpectedsuccess") and rep.when == "call" {lead}
unitttest special case, see setting of _unexpectedsuccess

## pytest_runtest_makereport#if:hasattr(item, "_unexpectedsuccess") and rep.when == "call"/elif:item.config.option.runxfail/pass {trail}
don't interefere

## pytest_runtest_makereport#if:hasattr(item, "_unexpectedsuccess") and rep.when == "call"/elif:getattr(item, "_skipped_by_mark", False) and rep.skipped and type(rep.longrepr) is tuple/assign:filename, line, reason {lead}
skipped by mark.skipif; change the location of the failure
to point to the item definition, otherwise it will display
the location of where the skip exception was raised within pytest

## pytest_report_teststatus {lead}
called by terminalreporter progress reporting
