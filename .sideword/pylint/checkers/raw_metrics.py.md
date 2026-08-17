---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## report_raw_stats {doc}
Calculate percentage of code / doc / comment / empty.

## RawMetricsChecker {doc}
Checker that provides raw metrics instead of checking anything.

    Provides:
    * total number of lines
    * total number of code lines
    * total number of docstring lines
    * total number of comments lines
    * total number of empty lines
    

## RawMetricsChecker.name {lead}
configuration section name

## RawMetricsChecker.options {lead}
configuration options

## RawMetricsChecker.msgs {lead}
messages

## RawMetricsChecker.reports {lead}
reports

## RawMetricsChecker.open {doc}
Init statistics.

## RawMetricsChecker.process_tokens {doc}
Update stats.

## get_type {doc}
Return the line type : docstring, comment, code, empty.

## get_type#return {lead}
Mypy fails to infer the literal of line_type
