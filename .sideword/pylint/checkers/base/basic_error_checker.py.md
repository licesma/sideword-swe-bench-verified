---
style: google
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Basic Error checker from the basic checker.

## ABC_METACLASSES#item:"_py_abc.ABCMeta" {trail}
Python 3.7+,

## REDEFINABLE_METHODS {lead}
List of methods which can be redefined

## _get_break_loop_node {doc}
Returns the loop node that holds the break node in arguments.

    Args:
        break_node (astroid.Break): the break node of interest.

    Returns:
        astroid.For or astroid.While: the loop node holding the break node.
    

## _loop_exits_early {doc}
Returns true if a loop may end with a break statement.

    Args:
        loop (astroid.For, astroid.While): the loop node inspected.

    Returns:
        bool: True if the loop may end with a break statement, False otherwise.
    

## _has_abstract_methods {doc}
Determine if the given `node` has abstract methods.

    The methods should be made abstract by decorating them
    with `abc` decorators.
    

## redefined_by_decorator {doc}
Return True if the object is a method redefined via decorator.

    For example:
        @property
        def x(self): return self._x
        @x.setter
        def x(self, value): self._x = value
    

## BasicErrorChecker.visit_assign#assign:assign_target {lead}
Check *a, *b = ...

## BasicErrorChecker.visit_assign#if:isinstance(node.targets[0], nodes.Starred) {lead}
Check *a = b

## BasicErrorChecker.visit_starred {doc}
Check that a Starred expression is used in an assignment target.

## BasicErrorChecker.visit_starred#if:isinstance(node.parent, nodes.Call)/return {lead}
f(*args) is converted to Call(args=[Starred]), so ignore
them for this check.

## BasicErrorChecker.visit_starred#if:isinstance(node.parent, (nodes.List, nodes.Tuple, nodes.Set, nodes.Dict))/return {lead}
PEP 448 unpacking.

## BasicErrorChecker.visit_functiondef#assign:returns {lead}
checks for max returns, branch, return in __init__

## BasicErrorChecker.visit_functiondef#if:node.is_method() and node.name == "__init__"/if:node.is_generator()/else/if:any(v for v in values if not utils.is_none(v)) {lead}
Are we returning anything but None from constructors

## BasicErrorChecker.visit_functiondef#assign:arg_clusters {lead}
Check for duplicate names by clustering args with same name for detailed report

## BasicErrorChecker._check_nonlocal_and_global {doc}
Check that a name is both nonlocal and global.

## BasicErrorChecker.visit_unaryop {doc}
Check use of the non-existent ++ and -- operators.

## BasicErrorChecker._check_nonlocal_without_binding#while:True/return {lead}
Okay, found it.

## BasicErrorChecker.visit_call {doc}
Check instantiating abstract class with
        abc.ABCMeta as metaclass.
        

## BasicErrorChecker._check_inferred_class_is_abstract#if:klass is inferred/return {lead}
Don't emit the warning if the class is instantiated
in its own body or if the call is not an instance
creation. If the class is instantiated into its own
body, we're expecting that it knows what it is doing.

## BasicErrorChecker._check_inferred_class_is_abstract#assign:abstract_methods {lead}
__init__ was called

## BasicErrorChecker._check_inferred_class_is_abstract#if:metaclass is None/for:ancestor in inferred.ancestors() {lead}
Python 3.4 has `abc.ABC`, which won't be detected
by ClassNode.metaclass()

## BasicErrorChecker._check_else_on_loop {doc}
Check that any loop with an else clause has a break statement.

## BasicErrorChecker._check_else_on_loop#if:node.orelse and not _loop_exits_early(node)/call:self.add_message/arg:line {lead}
This is not optimal, but the line previous
to the first statement in the else clause
will usually be the one that contains the else:.

## BasicErrorChecker._check_in_loop {doc}
Check that a node is inside a for or while loop.

## BasicErrorChecker._check_redefinition {doc}
Check for redefinition of a function / method / class name.

## BasicErrorChecker._check_redefinition#assign:redefinitions {lead}
Ignore function stubs created for type information

## BasicErrorChecker._check_redefinition#if:defined_self is not node and not astroid.are_exclusive(node, defined_self)/if:isinstance(parent_frame, nodes.ClassDef) and node.name in REDEFINABLE_METHODS {lead}
Additional checks for methods which are not considered
redefined, since they are already part of the base API.

## BasicErrorChecker._check_redefinition#if:defined_self is not node and not astroid.are_exclusive(node, defined_self)/if:utils.is_overload_stub(node) {lead}
Skip typing.overload() functions.

## BasicErrorChecker._check_redefinition#if:defined_self is not node and not astroid.are_exclusive(node, defined_self)/if:isinstance(node.parent, nodes.If) {lead}
Exempt functions redefined on a condition.

## BasicErrorChecker._check_redefinition#if:defined_self is not node and not astroid.are_exclusive(node, defined_self)/if:isinstance(node.parent, nodes.If)/if:isinstance(node.parent.test, nodes.UnaryOp) and node.parent.test.op == "not" and isinstance(node.parent.test.operand, nodes.Name) and node.parent.test.operand.name == node.name {lead}
Exempt "if not <func>" cases

## BasicErrorChecker._check_redefinition#if:defined_self is not node and not astroid.are_exclusive(node, defined_self)/if:isinstance(node.parent, nodes.If)/if:isinstance(node.parent.test, nodes.Compare) and isinstance(node.parent.test.left, nodes.Name) and node.parent.test.left.name == node.name and node.parent.test.ops[0][0] == "is" and isinstance(node.parent.test.ops[0][1], nodes.Const) and node.parent.test.ops[0][1].value is None {lead}
Exempt "if <func> is not None" cases

## BasicErrorChecker._check_redefinition#if:defined_self is not node and not astroid.are_exclusive(node, defined_self)/try {lead}
Check if we have forward references for this node.
