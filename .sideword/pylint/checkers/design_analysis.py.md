---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Check for signs of poor design.

## STDLIB_CLASSES_IGNORE_ANCESTOR {lead}
Set of stdlib classes to ignore when calculating number of ancestors

## _is_exempt_from_public_methods {doc}
Check if a class is exempt from too-few-public-methods.

## _is_exempt_from_public_methods#for:ancestor in node.ancestors() {lead}
If it's a typing.Namedtuple, typing.TypedDict or an Enum

## _is_exempt_from_public_methods#if:not node.decorators {lead}
Or if it's a dataclass

## _count_boolean_expressions {doc}
Counts the number of boolean expressions in BoolOp `bool_op` (recursive).

    example: a and (b or c or (d and e)) ==> 5 boolean expressions
    

## _count_methods_in_class#for:method in node.mymethods() {lead}
Special methods count towards the number of public methods,
but don't count towards there being too many methods.

## _get_parents_iter {doc}
Get parents of ``node``, excluding ancestors of ``ignored_parents``.

    If we have the following inheritance diagram:

             F
            /
        D  E
         \/
          B  C
           \/
            A      # class A(B, C): ...

    And ``ignored_parents`` is ``{"E"}``, then this function will return
    ``{A, B, C, D}`` -- both ``E`` and its ancestors are excluded.
    

## _get_parents_iter#while:to_explore/if:parent not in parents/yield {lead}
This guard might appear to be performing the same function as
adding the resolved parents to a set to eliminate duplicates
(legitimate due to diamond inheritance patterns), but its
additional purpose is to prevent cycles (not normally possible,
but potential due to inference) and thus guarantee termination
of the while-loop

## MisdesignChecker {doc}
Checker of potential misdesigns.

    Checks for sign of poor/misdesign:
    * number of methods, attributes, local variables...
    * size, complexity of functions, methods
    

## MisdesignChecker.name {lead}
configuration section name

## MisdesignChecker.msgs {lead}
messages

## MisdesignChecker.options {lead}
configuration options

## MisdesignChecker.open {doc}
Initialize visit variables.

## MisdesignChecker.visit_classdef {doc}
Check size of inheritance hierarchy and number of instance attributes.

## MisdesignChecker.leave_classdef {doc}
Check number of public methods.

## MisdesignChecker.leave_classdef#if:my_methods > self.linter.config.max_public_methods {lead}
Does the class contain less than n public methods ?
This checks only the methods defined in the current class,
since the user might not have control over the classes
from the ancestors. It avoids some false positives
for classes such as unittest.TestCase, which provides
a lot of assert methods. It doesn't make sense to warn
when the user subclasses TestCase to add his own tests.

## MisdesignChecker.leave_classdef#if:node.type == "class" and self._exclude_too_few_public_methods {lead}
Stop here if the class is excluded via configuration.

## MisdesignChecker.leave_classdef#if:node.type != "class" or _is_exempt_from_public_methods(node) {lead}
Stop here for exception, metaclass, interface classes and other
classes for which we don't need to count the methods.

## MisdesignChecker.leave_classdef#assign:all_methods {lead}
Does the class contain more than n public methods ?
This checks all the methods defined by ancestors and
by the current class.

## MisdesignChecker.visit_functiondef {doc}
Check function name, docstring, arguments, redefinition,
        variable names, max locals.
        

## MisdesignChecker.visit_functiondef#call:self._returns.append {lead}
init branch and returns counters

## MisdesignChecker.visit_functiondef#assign:args {lead}
check number of arguments

## MisdesignChecker.visit_functiondef#assign:locnum {lead}
check number of local variables

## MisdesignChecker.visit_functiondef#if:"_" in node.locals {lead}
decrement number of local variables if '_' is one of them

## MisdesignChecker.visit_functiondef#call:self._stmts.append {lead}
init new statements counter

## MisdesignChecker.leave_functiondef {doc}
Most of the work is done here on close:
        checks for max returns, branch, return in __init__.
        

## MisdesignChecker.leave_functiondef#assign:stmts {lead}
check number of statements

## MisdesignChecker.visit_return {doc}
Count number of returns.

## MisdesignChecker.visit_return#if:not self._returns/return {trail}
return outside function, reported by the base checker

## MisdesignChecker.visit_default {doc}
Default visit method -> increments the statements counter if
        necessary.
        

## MisdesignChecker.visit_tryexcept {doc}
Increments the branches counter.

## MisdesignChecker.visit_tryfinally {doc}
Increments the branches counter.

## MisdesignChecker.visit_if {doc}
Increments the branches counter and checks boolean expressions.

## MisdesignChecker.visit_if#if:node.orelse and ( len(node.orelse) > 1 or not isinstance(node.orelse[0], astroid.If) ) {lead}
don't double count If nodes coming from some 'elif'

## MisdesignChecker._check_boolean_expressions {doc}
Go through "if" node `node` and count its boolean expressions
        if the 'if' node test is a BoolOp node.
        

## MisdesignChecker.visit_while {doc}
Increments the branches counter.

## MisdesignChecker._inc_branch {doc}
Increments the branches counter.
