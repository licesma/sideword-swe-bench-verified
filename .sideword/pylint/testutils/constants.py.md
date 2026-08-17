---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## _MESSAGE {lead}
Common sub-expressions.

## _EXPECTED_RE {lead}
Matches a #,
 - followed by a comparison operator and a Python version (optional),
 - followed by a line number with a +/- (optional),
 - followed by a list of bracketed message symbols.
Used to extract expected messages from testdata files.
