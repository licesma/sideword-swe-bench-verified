---
style: plain
---

## <module> {doc}
py.test hacks to support XFAIL/XPASS

## SKIP~1 {doc}
Similar to :func:`skip`, but this is a decorator. 

## warns#with:warnings.catch_warnings(record=True) {lead}
Absorbs all warnings in warnrec

## warns#with:warnings.catch_warnings(record=True)/call:warnings.simplefilter {lead}
Hide all warnings but make sure that our warning is emitted

## warns#with:warnings.catch_warnings(record=True)/yield {lead}
Now run the test

## warns#if:not any(issubclass(w.category, warningcls) for w in warnrec) {lead}
Raise if expected warning not found

## ignore_warnings#with:warnings.catch_warnings(record=True) {lead}
Absorbs all warnings in warnrec

## ignore_warnings#with:warnings.catch_warnings(record=True)/call:warnings.simplefilter {lead}
Make sure our warning doesn't get filtered

## ignore_warnings#with:warnings.catch_warnings(record=True)/yield {lead}
Now run the test

## ignore_warnings#for:w in warnrec {lead}
Reissue any warnings that we aren't testing for
