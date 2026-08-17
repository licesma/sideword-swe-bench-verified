---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Checks for yoda comparisons (variable before constant)
See https://en.wikipedia.org/wiki/Yoda_conditions.


## MisplacedComparisonConstantChecker {doc}
Checks the placement of constants in comparisons.

## MisplacedComparisonConstantChecker.name {lead}
configuration section name

## MisplacedComparisonConstantChecker.visit_compare#if:len(node.ops) != 1 {lead}
NOTE: this checker only works with binary comparisons like 'x == 42'
but not 'x == y == 42'
