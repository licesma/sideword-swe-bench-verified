---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## OutputLine.from_msg {doc}
Create an OutputLine from a Pylint Message.

## OutputLine._get_column {doc}
Handle column numbers except for python < 3.8.

        The ast parser in those versions doesn't return them.
        

## OutputLine._get_column#if:not PY38_PLUS/return {lead}
We check the column only for the new better ast parser introduced in python 3.8

## OutputLine._get_py38_none_value {doc}
Used to make end_line and end_column None as indicated by our version compared to
        `min_pyver_end_position`.
        

## OutputLine.from_csv {doc}
Create an OutputLine from a comma separated list (the functional tests expected
        output .txt files).
        

## OutputLine.to_csv {doc}
Convert an OutputLine to a tuple of string to be written by a
        csv-writer.
        

## OutputLine._value_to_optional_int {doc}
Checks if a (stringified) value should be None or a Python integer.
