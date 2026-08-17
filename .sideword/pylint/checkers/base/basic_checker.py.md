---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Basic checker for Python code.

## _BasicChecker {doc}
Permits separating multiple checks with the same checker name into classes/file.

## DEFAULT_ARGUMENT_SYMBOLS {lead}
A mapping from qname -> symbol, to be used when generating messages
about dangerous default values as arguments

## report_by_type_stats {doc}
Make a report of.

    * percentage of different types documented
    * percentage of different types with a bad name
    

## report_by_type_stats#assign:nice_stats {lead}
percentage of different types documented and/or with a bad name

## BasicChecker {doc}
Basic checker.

    Checks for :
    * doc strings
    * number of arguments, local variables, branches, returns and statements in
    functions, methods
    * required module attributes
    * dangerous default values as arguments
    * redefinition of function / method / class
    * uses of the global statement
    

## BasicChecker.open {doc}
Initialize visit variables and statistics.

## BasicChecker._check_using_constant_test#assign:except_nodes {lead}
These nodes are excepted, since they are not constant
values, requiring a computation to happen.

## BasicChecker._check_using_constant_test#if:emit/elif:isinstance(inferred, const_nodes)/assign:call_inferred {lead}
If the constant node is a FunctionDef or Lambda then
it may be an illicit function call due to missing parentheses

## BasicChecker.visit_module {doc}
Check module name, docstring and required arguments.

## BasicChecker.visit_classdef {doc}
Check module name, docstring and redefinition
        increment branch counter.
        

## BasicChecker.visit_expr {doc}
Check for various kind of statements without effect.

## BasicChecker.visit_expr#if:isinstance(expr, nodes.Const) and isinstance(expr.value, str)/assign:scope {lead}
treat string statement in a separated message
Handle PEP-257 attribute docstrings.
An attribute docstring is defined as being a string right after
an assignment at the module level, class level or __init__ level.

## BasicChecker.visit_expr#if:isinstance(expr, (nodes.Yield, nodes.Await, nodes.Call)) or (isinstance(node.parent, nodes.TryExcept) and node.parent.body == [node]) or (isinstance(expr, nodes.Const) and expr.value is Ellipsis) {lead}
Ignore if this is :
* a direct function call
* the unique child of a try/except body
* a yield statement
* an ellipsis (which can be used on Python 3 instead of pass)
warn W0106 if we have any underlying function call (we can't predict
side effects), else pointless-statement

## BasicChecker._filter_vararg#for:arg in call_args {lead}
Return the arguments for the given call which are
not passed as vararg.

## BasicChecker.visit_lambda {doc}
Check whether the lambda is suspicious.

## BasicChecker.visit_lambda#if:node.args.defaults {lead}
if the body of the lambda is a call expression with the same
argument list as the lambda itself, then the lambda is
possibly unnecessary and at least suspicious.

## BasicChecker.visit_lambda#if:node.args.defaults/return {lead}
If the arguments of the lambda include defaults, then a
judgment cannot be made because there is no way to check
that the defaults defined by the lambda are the same as
the defaults defined by the function called in the body
of the lambda.

## BasicChecker.visit_lambda#if:not isinstance(call, nodes.Call)/return {lead}
The body of the lambda must be a function call expression
for the lambda to be unnecessary.

## BasicChecker.visit_lambda#if:isinstance(node.body.func, nodes.Attribute) and isinstance( node.body.func.expr, nodes.Call )/return {lead}
Chained call, the intermediate call might
return something else (but we don't check that, yet).

## BasicChecker.visit_lambda#if:call.keywords/assign:lambda_kwargs {lead}
Look for additional keyword arguments that are not part
of the lambda's signature

## BasicChecker.visit_lambda#if:call.keywords/if:len(lambda_kwargs) != len(call_site.keyword_arguments)/return {lead}
Different lengths, so probably not identical

## BasicChecker.visit_lambda#if:len(ordinary_args) != len(new_call_args) {lead}
The "ordinary" arguments must be in a correspondence such that:
ordinary_args[i].name == call.args[i].name.

## BasicChecker.visit_functiondef {doc}
Check function name, docstring, arguments, redefinition,
        variable names, max locals.
        

## BasicChecker._check_dangerous_default {doc}
Check for dangerous default values as arguments.

## BasicChecker._check_dangerous_default#for:default in defaults/if:isinstance(value, astroid.Instance) and value.qname() in DEFAULT_ARGUMENT_SYMBOLS/if:value is default/elif:isinstance(value, astroid.Instance) or is_iterable(value)/if:is_iterable(default) {lead}
We are here in the following situation(s):
  * a dict/set/list/tuple call which wasn't inferred
    to a syntax node ({}, () etc.). This can happen
    when the arguments are invalid or unknown to
    the inference.
  * a variable from somewhere else, which turns out to be a list
    or a dict.

## BasicChecker._check_dangerous_default#for:default in defaults/if:isinstance(value, astroid.Instance) and value.qname() in DEFAULT_ARGUMENT_SYMBOLS/if:value is default/else/assign:msg {lead}
this argument is a name

## BasicChecker.visit_return {doc}
Return node visitor.

        1 - check if the node has a right sibling (if so, that's some
        unreachable code)
        2 - check if the node is inside the 'finally' clause of a 'try...finally'
        block
        

## BasicChecker.visit_return#call:self._check_not_in_finally {lead}
Is it inside final body of a try...finally block ?

## BasicChecker.visit_continue {doc}
Check is the node has a right sibling (if so, that's some unreachable
        code).
        

## BasicChecker.visit_break {doc}
Break node visitor.

        1 - check if the node has a right sibling (if so, that's some
        unreachable code)
        2 - check if the node is inside the 'finally' clause of a 'try...finally'
        block
        

## BasicChecker.visit_break#call:self._check_unreachable {lead}
1 - Is it right sibling ?

## BasicChecker.visit_break#call:self._check_not_in_finally {lead}
2 - Is it inside final body of a try...finally block ?

## BasicChecker.visit_raise {doc}
Check if the node has a right sibling (if so, that's some unreachable
        code).
        

## BasicChecker._check_misplaced_format_function#if:not expr/assign:call_expr {lead}
we are doubtful on inferred type of node, so here just check if format
was called on print()

## BasicChecker.visit_call {doc}
Visit a Call node -> check if this is not a disallowed builtin
        call and check for * or ** use.
        

## BasicChecker.visit_call#if:isinstance(node.func, nodes.Name)/if:not (name in node.frame(future=True) or name in node.root()) {lead}
ignore the name if it's not a builtin (i.e. not defined in the
locals nor globals scope)

## BasicChecker.visit_assert {doc}
Check whether assert is used on a tuple or string literal.

## BasicChecker.visit_dict {doc}
Check duplicate key in dictionary.

## BasicChecker.visit_set {doc}
Check duplicate value in set.

## BasicChecker.visit_tryfinally {doc}
Update try...finally flag.

## BasicChecker.leave_tryfinally {doc}
Update try...finally flag.

## BasicChecker._check_unreachable {doc}
Check unreachable code.

## BasicChecker._check_unreachable#if:unreach_stmt is not None/if:isinstance(node, nodes.Return) and isinstance(unreach_stmt, nodes.Expr) and isinstance(unreach_stmt.value, nodes.Yield)/assign:unreach_stmt {lead}
Don't add 'unreachable' for empty generators.
Only add warning if 'yield' is followed by another node.

## BasicChecker._check_not_in_finally {doc}
Check that a node is not inside a 'finally' clause of a
        'try...finally' statement.

        If we find a parent which type is in breaker_classes before
        a 'try...finally' block we skip the whole check.
        

## BasicChecker._check_not_in_finally#if:not self._tryfinallys {lead}
if self._tryfinallys is empty, we're not an in try...finally block

## BasicChecker._check_not_in_finally#assign:_parent {lead}
the node could be a grand-grand...-child of the 'try...finally'

## BasicChecker._check_reversed {doc}
Check that the argument to `reversed` is a sequence.

## BasicChecker._check_reversed#try/else/if:argument is None/if:isinstance(node.args[0], nodes.Call) {lead}
Nothing was inferred.
Try to see if we have iter().

## BasicChecker._check_reversed#try/else/if:not self._py38_plus and isinstance(argument, astroid.Instance) {lead}
dicts are reversible, but only from Python 3.8 onward. Prior to
that, any class based on dict must explicitly provide a
__reversed__ method

## BasicChecker._check_reversed#try/else/if:hasattr(argument, "getattr")/for:methods in REVERSED_METHODS {lead}
everything else is not a proper sequence for reversed()

## BasicChecker.visit_with#assign:pairs {lead}
a "with" statement with multiple managers corresponds
to one AST "With" node with multiple items

## BasicChecker.visit_with#if:pairs/for:prev_pair, pair in zip(pairs, pairs[1:])/if:isinstance(prev_pair[1], nodes.AssignName) and ( pair[1] is None and not isinstance(pair[0], nodes.Call) )/call:self.add_message {lead}
Don't emit a message if the second is a function call
there's no way that can be mistaken for a name assignment.
If the line number doesn't match
we assume it's a nested "with".

## BasicChecker._check_self_assigning_variable#param:self {post}
Detect assigning to the same variable.

## BasicChecker._check_self_assigning_variable#if:isinstance(targets[0], nodes.Tuple)/if:len(targets) != 1/return {lead}
A complex assignment, so bail out early.

## BasicChecker._check_self_assigning_variable#if:isinstance(targets[0], nodes.Tuple)/if:len(targets) == 1/return {lead}
Unpacking a variable into the same name.

## BasicChecker._check_self_assigning_variable#for:target, lhs_name in zip(targets, rhs_names)/if:isinstance(scope, nodes.ClassDef) and target.name in scope_locals {lead}
Check that the scope is different from a class level, which is usually
a pattern to expose module level attributes as class level ones.
