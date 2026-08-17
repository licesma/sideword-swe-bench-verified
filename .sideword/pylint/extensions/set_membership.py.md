---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## SetMembershipChecker.__init__ {doc}
Initialize checker instance.

## SetMembershipChecker._check_in_comparison {doc}
Checks for membership comparisons with in-place container objects.

## SetMembershipChecker._check_in_comparison#if:all(isinstance(item, nodes.Const) for item in comparator.elts) {lead}
Heuristic - We need to be sure all items in set are hashable
