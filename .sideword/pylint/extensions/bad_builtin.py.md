---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Checker for deprecated builtins.

## BUILTIN_HINTS {lead}
Some hints regarding the use of bad builtins.

## BadBuiltinChecker.visit_call#if:isinstance(node.func, nodes.Name)/if:not (name in node.frame(future=True) or name in node.root()) {lead}
ignore the name if it's not a builtin (i.e. not defined in the
locals nor globals scope)
