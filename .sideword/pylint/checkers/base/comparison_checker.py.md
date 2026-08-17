---
style: sphinx
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Comparison checker from the basic checker.

## _is_one_arg_pos_call {doc}
Is this a call with exactly 1 positional argument ?

## ComparisonChecker {doc}
Checks for comparisons.

    - singleton comparison: 'expr == True', 'expr == False' and 'expr == None'
    - yoda condition: 'const "comp" right' where comp can be '==', '!=', '<',
      '<=', '>' or '>=', and right can be a variable, an attribute, a method or
      a function
    

## ComparisonChecker._check_singleton_comparison {doc}
Check if == or != is being used to compare a singleton value.

## ComparisonChecker._check_singleton_comparison#if:singleton in {True, False} {lead}
True/False singletons have a special-cased message in case the user is
mistakenly using == or != to check for truthiness

## ComparisonChecker._check_singleton_comparison#if:singleton in {True, False}/assign:checking_truthiness {lead}
Looks for comparisons like x == True or x != False

## ComparisonChecker._check_literal_comparison {doc}
Check if we compare to a literal, which is usually what we do not want to do.

## ComparisonChecker._check_literal_comparison#if:isinstance(literal, nodes.Const)/if:isinstance(literal.value, bool) or literal.value is None/return {lead}
Not interested in these values.

## ComparisonChecker._check_logical_tautology {doc}
Check if identifier is compared against itself.

        :param node: Compare node
        :Example:
        val = 786
        if val == val:  # [comparison-with-itself]
            pass
        

## ComparisonChecker._check_two_literals_being_compared {doc}
Check if two literals are being compared; this is always a logical tautology.

## ComparisonChecker._check_callable_comparison#assign:number_of_bare_callables {lead}
this message should be emitted only when there is comparison of bare callable
with non bare callable.

## ComparisonChecker._check_callable_comparison#for:operand in left_operand, right_operand/if:isinstance(inferred, bare_callables) and "typing._SpecialForm" not in inferred.decoratornames() and not any(isinstance(x, nodes.Raise) for x in inferred.body) {lead}
Ignore callables that raise, as well as typing constants
implemented as functions (that raise via their decorator)

## ComparisonChecker.visit_compare#if:len(node.ops) != 1 {lead}
NOTE: this checker only works with binary comparisons like 'x == 42'
but not 'x == y == 42'

## ComparisonChecker._check_type_x_is_y {doc}
Check for expressions like type(x) == Y.

## ComparisonChecker._check_type_x_is_y#if:operator in {"is", "is not"} and _is_one_arg_pos_call(right)/if:isinstance(right_func, nodes.ClassDef) and right_func.qname() == TYPE_QNAME/assign:right_arg {lead}
type(x) == type(a)

## ComparisonChecker._check_type_x_is_y#if:operator in {"is", "is not"} and _is_one_arg_pos_call(right)/if:isinstance(right_func, nodes.ClassDef) and right_func.qname() == TYPE_QNAME/if:not isinstance(right_arg, LITERAL_NODE_TYPES)/return {lead}
not e.g. type(x) == type([])
