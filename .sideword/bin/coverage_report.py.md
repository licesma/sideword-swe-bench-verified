---
style: plain
---

## <module> {doc}

Script to generate test coverage reports.

Usage:

$ bin/coverage_report.py

This will create a directory covhtml with the coverage reports. To
restrict the analysis to a directory, you just need to pass its name as
argument. For example:


$ bin/coverage_report.py sympy/logic

runs only the tests in sympy/logic/ and reports only on the modules in
sympy/logic/. To also run slow tests use --slow option. You can also get a
report on the parts of the whole sympy code covered by the tests in
sympy/logic/ by following up the previous command with


$ bin/coverage_report.py -c



## make_report#assign:bin_dir {lead}
code adapted from /bin/test

## make_report#assign:bin_dir/arg:os.path.dirname(__file__)/arg:__file__ {trail}
bin/

## make_report#assign:sympy_top/arg:bin_dir {trail}
../

## make_report#assign:sympy_dir/arg:sympy_top {trail}
../sympy/

## make_report#call:cov.exclude~2/arg:"def canonize" {trail}
this should be "@decorated"

## make_report#if:use_cache/else/call:cov.stop {lead}
sympy.doctest()  # coverage doesn't play well with doctests
