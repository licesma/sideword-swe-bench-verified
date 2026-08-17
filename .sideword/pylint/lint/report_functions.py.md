---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## report_total_messages_stats {doc}
Make total errors / warnings report.

## report_messages_stats {doc}
Make messages type report.

## report_messages_by_module_stats {doc}
Make errors / warnings by modules report.

## report_messages_by_module_stats#if:len(module_stats) == 1/raise:exceptions.EmptyReportError {lead}
don't print this report when we are analysing a single module

## report_messages_by_module_stats#for:line in sorted_result/if:all(entry == 0 for entry in line[:-1]) {lead}
Don't report clean modules.
