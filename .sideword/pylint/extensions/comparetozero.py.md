---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Looks for comparisons to zero.

## CompareToZeroChecker {doc}
Checks for comparisons to zero.

    Most of the time you should use the fact that integers with a value of 0 are false.
    An exception to this rule is when 0 is allowed in the program and has a
    different meaning than None!
    

## CompareToZeroChecker.name {lead}
configuration section name

## CompareToZeroChecker.visit_compare#assign:ops~1 {lead}
note: astroid.Compare has the left most operand in node.left
while the rest are a list of tuples in node.ops
the format of the tuple is ('compare operator sign', node)
here we squash everything into `ops` to make it easier for processing later

## CompareToZeroChecker.visit_compare#for:ops_idx in range(len(ops) - 2)/if:_is_constant_zero(op_1) and op_2 in _operators {lead}
0 ?? X

## CompareToZeroChecker.visit_compare#for:ops_idx in range(len(ops) - 2)/if:_is_constant_zero(op_1) and op_2 in _operators/elif:op_2 in _operators and _is_constant_zero(op_3) {lead}
X ?? 0
