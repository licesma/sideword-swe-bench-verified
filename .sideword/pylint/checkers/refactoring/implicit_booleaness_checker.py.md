---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## ImplicitBooleanessChecker {doc}
Checks for incorrect usage of comparisons or len() inside conditions.

    Incorrect usage of len()
    Pep8 states:
    For sequences, (strings, lists, tuples), use the fact that empty sequences are false.

        Yes: if not seq:
             if seq:

        No: if len(seq):
            if not len(seq):

    Problems detected:
    * if len(sequence):
    * if not len(sequence):
    * elif len(sequence):
    * elif not len(sequence):
    * while len(sequence):
    * while not len(sequence):
    * assert len(sequence):
    * assert not len(sequence):
    * bool(len(sequence))

    Incorrect usage of empty literal sequences; (), [], {},

    For empty sequences, (dicts, lists, tuples), use the fact that empty sequences are false.

        Yes: if variable:
             if not variable

        No: if variable == empty_literal:
            if variable != empty_literal:

    Problems detected:
    * comparison such as variable == empty_literal:
    * comparison such as variable != empty_literal:
    

## ImplicitBooleanessChecker.name {lead}
configuration section name

## ImplicitBooleanessChecker.visit_call#if:not utils.is_call_of_name(node, "len") {lead}
a len(S) call is used inside a test condition
could be if, while, assert or if expression statement
e.g. `if len(S):`

## ImplicitBooleanessChecker.visit_call#assign:parent {lead}
the len() call could also be nested together with other
boolean operations, e.g. `if z or len(x):`

## ImplicitBooleanessChecker.visit_call#if:not utils.is_test_condition(node, parent) {lead}
we're finally out of any nested boolean operations so check if
this len() call is part of a test condition

## ImplicitBooleanessChecker.visit_call#if:isinstance(len_arg, generator_or_comprehension)/call:self.add_message {lead}
The node is a generator or comprehension as in len([x for x in ...])

## ImplicitBooleanessChecker.visit_call#try/except:astroid.InferenceError/return {lead}
Probably undefined-variable, abort check

## ImplicitBooleanessChecker.visit_unaryop {doc}
`not len(S)` must become `not S` regardless if the parent block
        is a test condition or something else (boolean expression) e.g. `if not len(S):`.
        

## ImplicitBooleanessChecker._check_use_implicit_booleaness_not_comparison {doc}
Check for left side and right side of the node for empty literals.

## ImplicitBooleanessChecker._check_use_implicit_booleaness_not_comparison#for:operator, comparator in node.ops {lead}
Check both left-hand side and right-hand side for literals

## ImplicitBooleanessChecker._check_use_implicit_booleaness_not_comparison#for:operator, comparator in node.ops/if:is_right_empty_literal ^ is_left_empty_literal {lead}
Using Exclusive OR (XOR) to compare between two side.
If two sides are both literal, it should be different error.

## ImplicitBooleanessChecker._check_use_implicit_booleaness_not_comparison#for:operator, comparator in node.ops/if:is_right_empty_literal ^ is_left_empty_literal/assign:target_node {lead}
set target_node to opposite side of literal

## ImplicitBooleanessChecker._check_use_implicit_booleaness_not_comparison#for:operator, comparator in node.ops/if:is_right_empty_literal ^ is_left_empty_literal/assign:target_instance {lead}
Infer node to check

## ImplicitBooleanessChecker._check_use_implicit_booleaness_not_comparison#for:operator, comparator in node.ops/if:is_right_empty_literal ^ is_left_empty_literal/if:not is_base_comprehension_type and self.instance_has_bool( target_instance ) {lead}
Only time we bypass check is when target_node is not inherited by
collection literals and have its own __bool__ implementation.

## ImplicitBooleanessChecker._check_use_implicit_booleaness_not_comparison#for:operator, comparator in node.ops/if:is_right_empty_literal ^ is_left_empty_literal/if:operator in {"==", "!=", ">=", ">", "<=", "<"} {lead}
No need to check for operator when visiting compare node

## ImplicitBooleanessChecker.base_names_of_instance {doc}
Return all names inherited by a class instance or those returned by a function.

        The inherited names include 'object'.
        
