---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## DocStringStyleChecker {doc}
Checks format of docstrings based on PEP 0257.

## DocStringStyleChecker._check_docstring#if:docstring {lead}
Use "linecache", instead of node.as_string(), because the latter
looses the original form of the docstrings.
