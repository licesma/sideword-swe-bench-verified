---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Exception classes raised by various operations within pylint.

## InvalidMessageError {doc}
Raised when a message creation, registration or addition is rejected.

## UnknownMessageError {doc}
Raised when an unregistered message id is encountered.

## EmptyReportError {doc}
Raised when a report is empty and so should not be displayed.

## InvalidReporterError {doc}
Raised when selected reporter is invalid (e.g. not found).

## InvalidArgsError {doc}
Raised when passed arguments are invalid, e.g., have the wrong length.

## NoLineSuppliedError {doc}
Raised when trying to disable a message on a next line without supplying a line number.
