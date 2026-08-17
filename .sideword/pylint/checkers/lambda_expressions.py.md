---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## LambdaExpressionChecker {doc}
Check for unnecessary usage of lambda expressions.

## LambdaExpressionChecker.visit_assign {doc}
Check if lambda expression is assigned to a variable.

## LambdaExpressionChecker.visit_assign#if:isinstance(node.targets[0], nodes.AssignName) and isinstance( node.value, nodes.Lambda )/elif:isinstance(node.targets[0], nodes.Tuple) and isinstance( node.value, (nodes.Tuple, nodes.List) )/for:lhs_elem, rhs_elem in zip_longest( node.targets[0].elts, node.value.elts ) {lead}
Iterate over tuple unpacking assignment elements and
see if any lambdas are assigned to a variable.
N.B. We may encounter W0632 (unbalanced-tuple-unpacking)
and still need to flag the lambdas that are being assigned.

## LambdaExpressionChecker.visit_assign#if:isinstance(node.targets[0], nodes.AssignName) and isinstance( node.value, nodes.Lambda )/elif:isinstance(node.targets[0], nodes.Tuple) and isinstance( node.value, (nodes.Tuple, nodes.List) )/for:lhs_elem, rhs_elem in zip_longest( node.targets[0].elts, node.value.elts )/if:lhs_elem is None or rhs_elem is None/break {lead}
unbalanced tuple unpacking. stop checking.

## LambdaExpressionChecker.visit_call {doc}
Check if lambda expression is called directly.
