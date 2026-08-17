---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## NotChecker {doc}
Checks for too many not in comparison expressions.

    - "not not" should trigger a warning
    - "not" followed by a comparison should trigger a warning
    

## NotChecker.skipped_nodes {lead}
sets are not ordered, so for example "not set(LEFT_VALS) <= set(RIGHT_VALS)" is
not equivalent to "set(LEFT_VALS) > set(RIGHT_VALS)"

## NotChecker.skipped_classnames {lead}
'builtins' py3, '__builtin__' py2

## NotChecker.visit_unaryop#if:isinstance(operand, nodes.UnaryOp) and operand.op == "not"/elif:isinstance(operand, nodes.Compare)/if:len(operand.ops) > 1 {lead}
ignore multiple comparisons

## NotChecker.visit_unaryop#if:isinstance(operand, nodes.UnaryOp) and operand.op == "not"/elif:isinstance(operand, nodes.Compare)/assign:frame {lead}
Ignore __ne__ as function of __eq__
