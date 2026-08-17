---
style: sphinx
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## CALLS_RETURNING_CONTEXT_MANAGERS#arg:( "_io.open", "codecs.open", "urllib.request.urlopen", "tempfile.NamedTemporaryFile", "tempfile.SpooledTemporaryFile", "tempfile.TemporaryDirectory", "tempfile.TemporaryFile", "zipfile.ZipFile", "zipfile.PyZipFile", "zipfile.ZipFile.open", "zipfile.PyZipFile.open", "tarfile.TarFile", "tarfile.TarFile.open", "multiprocessing.context.BaseContext.Pool", "subprocess.Popen", )/item:"_io.open" {trail}
regular 'open()' call

## _is_trailing_comma {doc}
Check if the given token is a trailing comma.

    :param tokens: Sequence of modules tokens
    :type tokens: list[tokenize.TokenInfo]
    :param int index: Index of token under check in tokens
    :returns: True if the token is a comma which trails an expression
    :rtype: bool
    

## _is_trailing_comma#assign:left_tokens {lead}
Must have remaining tokens on the same line such as NEWLINE

## _is_trailing_comma#for:remaining_token in left_tokens/if:remaining_token.start[0] == token.start[0]/if:remaining_token.type not in (tokenize.NEWLINE, tokenize.COMMENT) {lead}
If one of the remaining same line tokens is not NEWLINE or COMMENT
the comma is not trailing.

## _is_trailing_comma.get_curline_index_start {doc}
Get the index denoting the start of the current line.

## _is_trailing_comma.get_curline_index_start#for:subindex, token in enumerate(reversed(tokens[:index]))/if:token.type == tokenize.NEWLINE {lead}
See Lib/tokenize.py and Lib/token.py in cpython for more info

## _is_part_of_with_items {doc}
Checks if one of the node's parents is a ``nodes.With`` node and that the node itself is located
    somewhere under its ``items``.
    

## _will_be_released_automatically {doc}
Checks if a call that could be used in a ``with`` statement is used in an alternative
    construct which would ensure that its __exit__ method is called.
    

## _will_be_released_automatically#assign:callables_taking_care_of_exit/arg:( "contextlib._BaseExitStack.enter_context", "contextlib.ExitStack.enter_context", )/item:"contextlib.ExitStack.enter_context" {trail}
necessary for Python 3.6 compatibility

## ConsiderUsingWithStack {doc}
Stack for objects that may potentially trigger a R1732 message
    if they are not used in a ``with`` block later on.
    

## ConsiderUsingWithStack.get_stack_for_frame {doc}
Get the stack corresponding to the scope of the given frame.

## ConsiderUsingWithStack.clear_all {doc}
Convenience method to clear all stacks.

## RefactoringChecker {doc}
Looks for code which can be refactored.

    This checker also mixes the astroid and the token approaches
    in order to create knowledge about whether an "else if" node
    is a true "else if" node, or an "elif" node.
    

## RefactoringChecker.open#assign:self._never_returning_functions {lead}
do this in open since config not fully initialized in __init__

## RefactoringChecker._is_actual_elif {doc}
Check if the given node is an actual elif.

        This is a problem we're having with the builtin ast module,
        which splits `elif` branches into a separate if statement.
        Unfortunately we need to know the exact type in certain
        cases.
        

## RefactoringChecker._is_actual_elif#if:isinstance(node.parent, nodes.If)/if:orelse and orelse == [node] {lead}
current if node must directly follow an "else"

## RefactoringChecker._check_simplifiable_if {doc}
Check if the given if node can be simplified.

        The if statement can be reduced to a boolean expression
        in some cases. For instance, if there are two branches
        and both of them return a boolean value that depends on
        the result of the statement's test, then this can be reduced
        to `bool(test)` without losing any functionality.
        

## RefactoringChecker._check_simplifiable_if#if:self._is_actual_elif(node)/return {lead}
Not interested in if statements with multiple branches.

## RefactoringChecker._check_simplifiable_if#assign:first_branch {lead}
Check if both branches can be reduced.

## RefactoringChecker._check_simplifiable_if#if:isinstance(first_branch, nodes.Return)/elif:isinstance(first_branch, nodes.Assign)/assign:first_branch_targets {lead}
Check if we assign to the same value

## RefactoringChecker._check_simplifiable_if#if:not first_branch.value.value/return {lead}
This is a case that can't be easily simplified and
if it can be simplified, it will usually result in a
code that's harder to understand and comprehend.
Let's take for instance `arg and arg <= 3`. This could theoretically be
reduced to `not arg or arg > 3`, but the net result is that now the
condition is harder to understand, because it requires understanding of
an extra clause:
  * first, there is the negation of truthness with `not arg`
  * the second clause is `arg > 3`, which occurs when arg has a
    a truth value, but it implies that `arg > 3` is equivalent
    with `arg and arg > 3`, which means that the user must
    think about this assumption when evaluating `arg > 3`.
    The original form is easier to grasp.

## RefactoringChecker.process_tokens#for:index, token in enumerate(tokens) {lead}
Process tokens and look for 'if' or 'elif'

## RefactoringChecker.process_tokens#for:index, token in enumerate(tokens)/if:token_string == "elif"/call:self._elifs.extend {lead}
AST exists by the time process_tokens is called, so
it's safe to assume tokens[index+1] exists.
tokens[index+1][2] is the elif's position as
reported by CPython and PyPy,
token[2] is the actual position and also is
reported by IronPython.

## RefactoringChecker.leave_module#call:self._emit_consider_using_with_if_needed {lead}
check for context managers that have been created but not used

## RefactoringChecker._check_redefined_argument_from_local#if:not name_node.lineno/return {lead}
Unknown position, maybe it is a manually built AST?

## RefactoringChecker.visit_with#for:var, names in node.items/if:isinstance(var, nodes.Name)/for:stack in self._consider_using_with_stack/if:var.name in stack {lead}
We don't need to restrict the stacks we search to the current scope and outer scopes,
as e.g. the function_scope stack will be empty when we check a ``with`` on the class level.

## RefactoringChecker._check_superfluous_else#if:not node.orelse/return {lead}
Not interested in if statements without else.

## RefactoringChecker._check_superfluous_else#if:self._is_actual_elif(node)/return {lead}
Not interested in elif nodes; only if

## RefactoringChecker._is_dict_get_block#if:not isinstance(node.test, nodes.Compare) {lead}
"if <compare node>"

## RefactoringChecker._is_dict_get_block#if:len(node.body) != 1 {lead}
Does not have a single statement in the guard's body

## RefactoringChecker._is_dict_get_block#assign:stmt {lead}
Look for a single variable assignment on the LHS and a subscript on RHS

## RefactoringChecker._is_dict_get_block#assign:slice_value {lead}
The subscript's slice needs to be the same as the test variable.

## RefactoringChecker._is_dict_get_block#return {lead}
The object needs to be a dictionary instance

## RefactoringChecker._check_consider_using_min_max_builtin {doc}
Check if the given if node can be refactored as a min/max python builtin.

## RefactoringChecker._check_consider_using_min_max_builtin#if:self._is_actual_elif(node) or node.orelse/return {lead}
Not interested in if statements with multiple branches.

## RefactoringChecker._check_consider_using_min_max_builtin#if:not hasattr(body, "targets") or len(body.targets) != 1 {lead}
Check if condition can be reduced.

## RefactoringChecker._check_consider_using_min_max_builtin#if:hasattr(node.test.left, "name") {lead}
Check that the assignation is on the same variable.

## RefactoringChecker._check_consider_using_min_max_builtin#if:right_statement_value != body_value {lead}
Verify the right part of the statement is the same.

## RefactoringChecker.leave_functiondef#call:self._emit_nested_blocks_message_if_needed {lead}
check left-over nested blocks stack

## RefactoringChecker.leave_functiondef#assign:self._nested_blocks {lead}
new scope = reinitialize the stack of nested blocks

## RefactoringChecker.leave_functiondef#call:self._check_consistent_returns {lead}
check consistent return statements

## RefactoringChecker.leave_functiondef#call:self._check_return_at_the_end {lead}
check for single return or return None at the end

## RefactoringChecker.leave_functiondef#call:self._emit_consider_using_with_if_needed {lead}
check for context managers that have been created but not used

## RefactoringChecker.leave_classdef#call:self._emit_consider_using_with_if_needed {lead}
check for context managers that have been created but not used

## RefactoringChecker._check_stop_iteration_inside_generator {doc}
Check if an exception of type StopIteration is raised inside a generator.

## RefactoringChecker._check_exception_inherit_from_stopiteration {doc}
Return True if the exception node in argument inherit from StopIteration.

## RefactoringChecker._check_consider_using_comprehension_constructor#if:isinstance(node.func, nodes.Name) and node.args and isinstance(node.args[0], nodes.ListComp)/if:node.func.name == "dict"/if:isinstance(element, nodes.IfExp) and isinstance(element.body, (nodes.Tuple, nodes.List)) and len(element.body.elts) == 2 and isinstance(element.orelse, (nodes.Tuple, nodes.List)) and len(element.orelse.elts) == 2 {lead}
If we have an `IfExp` here where both the key AND value
are different, then don't raise the issue. See #5588

## RefactoringChecker._check_consider_using_generator#assign:checked_call {lead}
'any' and 'all' definitely should use generator, while 'list' and 'tuple' need to be considered first
See https://github.com/PyCQA/pylint/pull/3309#discussion_r576683109

## RefactoringChecker._check_consider_using_generator#if:isinstance(node, nodes.Call) and node.func and isinstance(node.func, nodes.Name) and node.func.name in checked_call/if:len(node.args) == 1 and isinstance(node.args[0], nodes.ListComp) {lead}
functions in checked_calls take exactly one argument
check whether the argument is list comprehension

## RefactoringChecker._check_consider_using_generator#if:isinstance(node, nodes.Call) and node.func and isinstance(node.func, nodes.Name) and node.func.name in checked_call/if:len(node.args) == 1 and isinstance(node.args[0], nodes.ListComp)/assign:inside_comp {lead}
remove square brackets '[]'

## RefactoringChecker._check_quit_exit_call#if:isinstance(node.func, nodes.Name) and node.func.name in BUILTIN_EXIT_FUNCS/assign:local_scope {lead}
If we have `exit` imported from `sys` in the current or global scope, exempt this instance.

## RefactoringChecker._check_raising_stopiteration_in_generator_next_call {doc}
Check if a StopIteration exception is raised by the call to next function.

        If the next value has a default value, then do not add message.

        :param node: Check to see if this Call node is a next function
        :type node: :class:`nodes.Call`
        

## RefactoringChecker._check_raising_stopiteration_in_generator_next_call#if:isinstance(node.func, nodes.Attribute)/return {lead}
A next() method, which is now what we want.

## RefactoringChecker._check_raising_stopiteration_in_generator_next_call#if:getattr(inferred, "name", "") == "next"/assign:has_sentinel_value {lead}
The next builtin can only have up to two
positional arguments and no keyword arguments

## RefactoringChecker._check_nested_blocks {doc}
Update and check the number of nested blocks.

## RefactoringChecker._check_nested_blocks#if:not isinstance(node.scope(), nodes.FunctionDef) {lead}
only check block levels inside functions or methods

## RefactoringChecker._check_nested_blocks#assign:nested_blocks {lead}
messages are triggered on leaving the nested block. Here we save the
stack in case the current node isn't nested in the previous one

## RefactoringChecker._check_nested_blocks#if:node.parent == node.scope()/else/for:ancestor_node in reversed(self._nested_blocks) {lead}
go through ancestors from the most nested to the less

## RefactoringChecker._check_nested_blocks#if:node.parent == node.scope()/else/if:isinstance(node, nodes.If) and self._is_actual_elif(node) {lead}
if the node is an elif, this should not be another nesting level

## RefactoringChecker._check_nested_blocks#if:len(nested_blocks) > len(self._nested_blocks) {lead}
send message only once per group of nested blocks

## RefactoringChecker._duplicated_isinstance_types {doc}
Get the duplicated types from the underlying isinstance calls.

        :param nodes.BoolOp node: Node which should contain a bunch of isinstance calls.
        :returns: Dictionary of the comparison objects from the isinstance calls,
                  to duplicate values from consecutive calls.
        :rtype: dict
        

## RefactoringChecker._duplicated_isinstance_types#return {lead}
Remove all keys which not duplicated

## RefactoringChecker._check_consider_merging_isinstance {doc}
Check isinstance calls which can be merged together.

## RefactoringChecker._check_consider_using_in#assign:variables, values {lead}
Gather variables and values from comparisons

## RefactoringChecker._check_consider_using_in#assign:common_variables {lead}
Look for (common-)variables that occur in all comparisons

## RefactoringChecker._check_consider_using_in#assign:common_variable {lead}
Gather information for the suggestion

## RefactoringChecker._check_chained_comparison {doc}
Check if there is any chained comparison in the expression.

        Add a refactoring message if a boolOp contains comparison like a < b and b < c,
        which can be chained as a < b < c.

        Care is taken to avoid simplifying a < b < c and b < d.
        

## RefactoringChecker._apply_boolean_simplification_rules {doc}
Removes irrelevant values or returns short-circuiting values.

        This function applies the following two rules:
        1) an OR expression with True in it will always be true, and the
           reverse for AND

        2) False values in OR expressions are only relevant if all values are
           false, and the reverse for AND
        

## RefactoringChecker._simplify_boolean_operation {doc}
Attempts to simplify a boolean operation.

        Recursively applies simplification on the operator terms,
        and keeps track of whether reductions have been made.
        

## RefactoringChecker._check_simplifiable_condition {doc}
Check if a boolean condition can be simplified.

        Variables will not be simplified, even if the value can be inferred,
        and expressions like '3 + 4' will remain expanded.
        

## RefactoringChecker.visit_assign#call:self.visit_return/arg:node {trail}
remaining checks are identical as for return nodes

## RefactoringChecker._append_context_managers_to_stack#if:_is_inside_context_manager(node)/return {lead}
if we are inside a context manager itself, we assume that it will handle the resource management itself.

## RefactoringChecker._append_context_managers_to_stack#if:isinstance(node.targets[0], (nodes.Tuple, nodes.List, nodes.Set))/if:value is None or not hasattr(value, "elts")/return {lead}
We cannot deduce what values are assigned, so we have to skip this

## RefactoringChecker._append_context_managers_to_stack#for:assignee, value in zip(assignees, values)/if:varname in stack/if:astroid.are_exclusive(node, existing_node)/assign:stack[varname] {lead}
only one of the two assignments can be executed at runtime, thus it is fine

## RefactoringChecker._append_context_managers_to_stack#for:assignee, value in zip(assignees, values)/if:varname in stack/call:self.add_message {lead}
variable was redefined before it was used in a ``with`` block

## RefactoringChecker._check_consider_using_with#if:_is_inside_context_manager(node) or _is_a_return_statement(node)/return {lead}
If we are inside a context manager itself, we assume that it will handle the resource management itself.
If the node is a child of a return, we assume that the caller knows he is getting a context manager
he should use properly (i.e. in a ``with``).

## RefactoringChecker._check_consider_using_with#if:node in self._consider_using_with_stack.get_stack_for_frame( node.frame(future=True) ).values()/return {lead}
the result of this call was already assigned to a variable and will be checked when leaving the scope.

## RefactoringChecker._check_consider_using_with#assign:could_be_used_in_with {lead~1}
things like ``lock.acquire()``

## RefactoringChecker._check_consider_using_with#assign:could_be_used_in_with {lead~2}
things like ``open("foo")`` which are not already inside a ``with`` statement

## RefactoringChecker._check_use_list_or_dict_literal {doc}
Check if empty list or dict is created by using the literal [] or {}.

## RefactoringChecker._check_consider_using_join {doc}
We start with the augmented assignment and work our way upwards.

        Names of variables for nodes if match successful:
        result = ''  # assign
        for number in ['1', '2', '3']  # for_loop
            result += number  # aug_assign
        

## RefactoringChecker._is_and_or_ternary {doc}
Returns true if node is 'condition and true_value or false_value' form.

        All of: condition, true_value and false_value should not be a complex boolean expression
        

## RefactoringChecker._check_consistent_returns {doc}
Check that all return statements inside a function are consistent.

        Return statements are consistent if:
            - all returns are explicit and if there is no implicit return;
            - all returns are empty and if there is, possibly, an implicit return.

        Args:
            node (nodes.FunctionDef): the function holding the return statements.

        

## RefactoringChecker._check_consistent_returns#assign:explicit_returns {lead}
explicit return statements are those with a not None value

## RefactoringChecker._is_if_node_return_ended {doc}
Check if the If node ends with an explicit return statement.

        Args:
            node (nodes.If): If node to be checked.

        Returns:
            bool: True if the node ends with an explicit statement, False otherwise.
        

## RefactoringChecker._is_if_node_return_ended#assign:is_if_returning {lead}
Do not check if inner function definition are return ended.

## RefactoringChecker._is_if_node_return_ended#if:not node.orelse/if:not self._has_return_in_siblings(node) {lead}
If there is not orelse part then the if statement is returning if :
- there is at least one return statement in its siblings;
- the if body is itself returning.

## RefactoringChecker._is_if_node_return_ended#assign:is_orelse_returning {lead}
If there is an orelse part then both if body and orelse part should return.

## RefactoringChecker._is_raise_node_return_ended {doc}
Check if the Raise node ends with an explicit return statement.

        Args:
            node (nodes.Raise): Raise node to be checked.

        Returns:
            bool: True if the node ends with an explicit statement, False otherwise.
        

## RefactoringChecker._is_raise_node_return_ended#if:not node.exc {lead}
a Raise statement doesn't need to end with a return statement
but if the exception raised is handled, then the handler has to
ends with a return statement

## RefactoringChecker._is_raise_node_return_ended#if:not node.exc/return {lead}
Ignore bare raises

## RefactoringChecker._is_raise_node_return_ended#if:not utils.is_node_inside_try_except(node)/return {lead}
If the raise statement is not inside a try/except statement
then the exception is raised and cannot be caught. No need
to infer it.

## RefactoringChecker._is_raise_node_return_ended#if:handlers/return {lead}
among all the handlers handling the exception at least one
must end with a return statement

## RefactoringChecker._is_raise_node_return_ended#return {lead}
if no handlers handle the exception then it's ok

## RefactoringChecker._is_node_return_ended {doc}
Check if the node ends with an explicit return statement.

        Args:
            node (nodes.NodeNG): node to be checked.

        Returns:
            bool: True if the node ends with an explicit statement, False otherwise.

        

## RefactoringChecker._is_node_return_ended#if:isinstance(node, nodes.Return) {lead}
Recursion base case

## RefactoringChecker._is_node_return_ended#if:isinstance(node, nodes.While) {lead}
Avoid the check inside while loop as we don't know
if they will be completed

## RefactoringChecker._is_node_return_ended#if:isinstance(node, nodes.Assert) and isinstance(node.test, nodes.Const) and not node.test.value/return {lead}
consider assert False as a return node

## RefactoringChecker._is_node_return_ended#return {lead}
recurses on the children of the node

## RefactoringChecker._has_return_in_siblings {doc}
Returns True if there is at least one return in the node's siblings.

## RefactoringChecker._is_function_def_never_returning {doc}
Return True if the function never returns, False otherwise.

        Args:
            node (nodes.FunctionDef): function definition node to be analyzed.

        Returns:
            bool: True if the function never returns, False otherwise.
        

## RefactoringChecker._check_return_at_the_end {doc}
Check for presence of a *single* return statement at the end of a
        function.

        "return" or "return None" are useless because None is the
        default return type if they are missing.

        NOTE: produces a message only if there is a single return statement
        in the function body. Otherwise _check_consistent_returns() is called!
        Per its implementation and PEP8 we can have a "return None" at the end
        of the function body if there are other return statements before that!
        

## RefactoringChecker._check_return_at_the_end#if:isinstance(last, nodes.Return)/if:last.value is None {lead}
e.g. "return"

## RefactoringChecker._check_return_at_the_end#if:isinstance(last, nodes.Return)/if:last.value is None/elif:isinstance(last.value, nodes.Const) and (last.value.value is None) {lead}
return None"

## RefactoringChecker._check_unnecessary_dict_index_lookup {doc}
Add message when accessing dict values by index lookup.

## RefactoringChecker._check_unnecessary_dict_index_lookup#if:isinstance(node.iter, nodes.Call) and isinstance(node.iter.func, nodes.Attribute) and node.iter.func.attrname == "items" {lead}
Verify that we have an .items() call and
that the object which is iterated is used as a subscript in the
body of the for.
Is it a proper items call?

## RefactoringChecker._check_unnecessary_dict_index_lookup#if:isinstance(node.iter, nodes.Call) and isinstance(node.iter.func, nodes.Attribute) and node.iter.func.attrname == "items"/assign:children {lead}
Verify that the body of the for loop uses a subscript
with the object that was iterated. This uses some heuristics
in order to make sure that the same object is used in the
for body.

## RefactoringChecker._check_unnecessary_dict_index_lookup#if:isinstance(node.iter, nodes.Call) and isinstance(node.iter.func, nodes.Attribute) and node.iter.func.attrname == "items"/for:child in children/for:subscript in child.nodes_of_class(nodes.Subscript)/if:isinstance(node, nodes.For) and ( isinstance(subscript.parent, nodes.Assign) and subscript in subscript.parent.targets or isinstance(subscript.parent, nodes.AugAssign) and subscript == subscript.parent.target )/return {lead}
Ignore this subscript if it is the target of an assignment
Early termination; after reassignment dict index lookup will be necessary

## RefactoringChecker._check_unnecessary_dict_index_lookup#if:isinstance(node.iter, nodes.Call) and isinstance(node.iter.func, nodes.Attribute) and node.iter.func.attrname == "items"/for:child in children/for:subscript in child.nodes_of_class(nodes.Subscript)/if:isinstance(subscript.parent, nodes.Delete)/return {lead}
Ignore this subscript if it's used with the delete keyword

## RefactoringChecker._check_unnecessary_dict_index_lookup#if:isinstance(node.iter, nodes.Call) and isinstance(node.iter.func, nodes.Attribute) and node.iter.func.attrname == "items"/for:child in children/for:subscript in child.nodes_of_class(nodes.Subscript)/if:isinstance(value, nodes.Name) {lead}
Case where .items is assigned to k,v (i.e., for k, v in d.items())

## RefactoringChecker._check_unnecessary_dict_index_lookup#if:isinstance(node.iter, nodes.Call) and isinstance(node.iter.func, nodes.Attribute) and node.iter.func.attrname == "items"/for:child in children/for:subscript in child.nodes_of_class(nodes.Subscript)/if:isinstance(value, nodes.Name)/if:not isinstance(node.target, nodes.Tuple) or len(node.target.elts) < 2 or value.name != node.target.elts[0].name or iterating_object_name != subscript.value.as_string()/continue {lead}
Ignore 1-tuples: for k, in d.items()

## RefactoringChecker._check_unnecessary_dict_index_lookup#if:isinstance(node.iter, nodes.Call) and isinstance(node.iter.func, nodes.Attribute) and node.iter.func.attrname == "items"/for:child in children/for:subscript in child.nodes_of_class(nodes.Subscript)/if:isinstance(value, nodes.Name)/if:isinstance(node, nodes.For) and value.lookup(value.name)[1][-1].lineno > node.lineno/continue {lead}
Ignore this subscript if it has been redefined after
the for loop. This checks for the line number using .lookup()
to get the line number where the iterating object was last
defined and compare that to the for loop's line number

## RefactoringChecker._check_unnecessary_dict_index_lookup#if:isinstance(node.iter, nodes.Call) and isinstance(node.iter.func, nodes.Attribute) and node.iter.func.attrname == "items"/for:child in children/for:subscript in child.nodes_of_class(nodes.Subscript)/if:isinstance(value, nodes.Name)/elif:isinstance(value, nodes.Subscript) {lead}
Case where .items is assigned to single var (i.e., for item in d.items())

## RefactoringChecker._check_unnecessary_dict_index_lookup#if:isinstance(node.iter, nodes.Call) and isinstance(node.iter.func, nodes.Attribute) and node.iter.func.attrname == "items"/for:child in children/for:subscript in child.nodes_of_class(nodes.Subscript)/if:isinstance(value, nodes.Name)/elif:isinstance(value, nodes.Subscript)/if:isinstance(node, nodes.For) and value.value.lookup(value.value.name)[1][-1].lineno > node.lineno/continue {lead}
Ignore this subscript if it has been redefined after
the for loop. This checks for the line number using .lookup()
to get the line number where the iterating object was last
defined and compare that to the for loop's line number

## RefactoringChecker._check_unnecessary_dict_index_lookup#if:isinstance(node.iter, nodes.Call) and isinstance(node.iter.func, nodes.Attribute) and node.iter.func.attrname == "items"/for:child in children/for:subscript in child.nodes_of_class(nodes.Subscript)/if:isinstance(value, nodes.Name)/elif:isinstance(value, nodes.Subscript)/assign:inferred {lead}
check if subscripted by 0 (key)

## RefactoringChecker._check_unnecessary_list_index_lookup#if:not isinstance(node.target, nodes.Tuple) or len(node.target.elts) < 2/return {lead}
enumerate() result is being assigned without destructuring

## RefactoringChecker._check_unnecessary_list_index_lookup#if:not isinstance(node.target.elts[1], nodes.AssignName)/return {lead}
The value is not being assigned to a single variable, e.g. being
destructured, so we can't necessarily use it.

## RefactoringChecker._check_unnecessary_list_index_lookup#for:child in children/for:subscript in child.nodes_of_class(nodes.Subscript)/if:isinstance(node, nodes.For) and ( isinstance(subscript.parent, nodes.Assign) and subscript in subscript.parent.targets or isinstance(subscript.parent, nodes.AugAssign) and subscript == subscript.parent.target )/return {lead}
Ignore this subscript if it is the target of an assignment
Early termination; after reassignment index lookup will be necessary

## RefactoringChecker._check_unnecessary_list_index_lookup#for:child in children/for:subscript in child.nodes_of_class(nodes.Subscript)/if:isinstance(subscript.parent, nodes.Delete)/return {lead}
Ignore this subscript if it's used with the delete keyword

## RefactoringChecker._check_unnecessary_list_index_lookup#for:child in children/for:subscript in child.nodes_of_class(nodes.Subscript)/if:isinstance(index, nodes.Name)/if:isinstance(node, nodes.For) and index.lookup(index.name)[1][-1].lineno > node.lineno/continue {lead}
Ignore this subscript if it has been redefined after
the for loop.

## RefactoringChecker._check_unnecessary_list_index_lookup#for:child in children/for:subscript in child.nodes_of_class(nodes.Subscript)/if:isinstance(index, nodes.Name)/if:isinstance(node, nodes.For) and index.lookup(value_variable.name)[1][-1].lineno > node.lineno/continue {lead}
The variable holding the value from iteration has been
reassigned on a later line, so it can't be used.
