---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Variables checkers for Python code.

## IGNORED_ARGUMENT_NAMES {lead}
regexp for ignored argument name

## METACLASS_NAME_TRANSFORMS {lead}
In Python 3.7 abc has a Python implementation which is preferred
by astroid. Unfortunately this also messes up our explicit checks
for `abc`

## VariableVisitConsumerAction {doc}
Reported by _check_consumer() and its sub-methods to determine the
    subsequent action to take in _undefined_and_used_before_checker().

    Continue -> continue loop to next consumer
    Return -> return and thereby break the loop
    

## _is_from_future_import {doc}
Check if the name is a future import from another module.

## overridden_method {doc}
Get overridden method if any.

## overridden_method#try~2/except:KeyError/return {lead}
We have found an ancestor defining <name> but it's not in the local
dictionary. This may happen with astroid built from living objects.

## _get_unpacking_extra_info {doc}
Return extra information to add to the message for unpacking-non-sequence
    and unbalanced-tuple-unpacking errors.
    

## _detect_global_scope {doc}
Detect that the given frames share a global scope.

    Two frames share a global scope when neither
    of them are hidden under a function scope, as well
    as any parent scope of them, until the root scope.
    In this case, depending from something defined later on
    will only work if guarded by a nested function definition.

    Example:
        class A:
            # B has the same global scope as `C`, leading to a NameError.
            # Return True to indicate a shared scope.
            class B(C): ...
        class C: ...

    Whereas this does not lead to a NameError:
        class A:
            def guard():
                # Return False to indicate no scope sharing.
                class B(C): ...
        class C: ...
    

## _detect_global_scope#if:isinstance(frame, nodes.ClassDef) and scope is not def_scope and scope is utils.get_node_first_ancestor_of_type(node, nodes.FunctionDef)/return {lead}
If the current node's scope is a class nested under a function,
and the def_scope is something else, then they aren't shared.

## _detect_global_scope#if:isinstance(frame, nodes.FunctionDef)/if:not isinstance(node.parent, (nodes.FunctionDef, nodes.Arguments)) {lead}
If the parent of the current node is a
function, then it can be under its scope
(defined in, which doesn't concern us) or
the `->` part of annotations. The same goes
for annotations of function arguments, they'll have
their parent the Arguments node.

## _detect_global_scope#if:isinstance(frame, nodes.FunctionDef)/elif:any( not isinstance(f, (nodes.ClassDef, nodes.Module)) for f in (frame, defframe) )/return {lead}
Not interested in other frames, since they are already
not in a global scope.

## _detect_global_scope#for:current_scope in (scope, def_scope)/assign:parent_scope {lead}
Look for parent scopes. If there is anything different
than a module or a class scope, then they frames don't
share a global scope.

## _detect_global_scope#if:break_scopes and len(set(break_scopes)) != 1/return {lead}
Store different scopes than expected.
If the stored scopes are, in fact, the very same, then it means
that the two frames (frame and defframe) share the same scope,
and we could apply our lineno analysis over them.
For instance, this works when they are inside a function, the node
that uses a definition and the definition itself.

## _detect_global_scope#return {lead}
At this point, we are certain that frame and defframe share a scope
and the definition of the first depends on the second.

## _fix_dot_imports {doc}
Try to fix imports with multiple dots, by returning a dictionary
    with the import names expanded.

    The function unflattens root imports,
    like 'xml' (when we have both 'xml.etree' and 'xml.sax'), to 'xml.etree'
    and 'xml.sax' respectively.
    

## _fix_dot_imports#for:name, stmts in not_consumed.items()/for:stmt in stmts/for:imports in stmt.names/if:import_module_name == "*"/assign:second_name {lead}
In case of wildcard imports,
pick the name from inside the imported module.

## _fix_dot_imports#for:name, stmts in not_consumed.items()/for:stmt in stmts/for:imports in stmt.names/if:import_module_name == "*"/else/if:name_matches_dotted_import or name in imports/assign:second_name {lead}
Most likely something like 'xml.etree',
which will appear in the .locals as 'xml'.
Only pick the name if it wasn't consumed.

## _find_frame_imports {doc}
Detect imports in the frame, with the required *name*.

    Such imports can be considered assignments.
    Returns True if an import for the given name was found.
    

## _find_frame_imports#for:import_node in imports/for:import_name, import_alias in import_node.names/if:import_alias {lead}
If the import uses an alias, check only that.
Otherwise, check only the import name.

## _import_name_is_global#for:import_name, import_alias in stmt.names/if:import_alias {lead}
If the import uses an alias, check only that.
Otherwise, check only the import name.

## _assigned_locally {doc}
Checks if name_node has corresponding assign statement in same scope.

## MSGS#key:W0603/item:"Using the global statement" {trail}
W0121

## MSGS#key:W0604/item:"Using the global statement at the module level" {trail}
W0103

## ScopeConsumer {doc}
Store nodes and their consumption states.

## NamesConsumer {doc}
A simple class to handle consumed, to consume and scope type info of node locals.

## NamesConsumer.consumed_uncertain {doc}
Retrieves nodes filtered out by get_next_to_consume() that may not
        have executed.

        These include nodes such as statements in except blocks, or statements
        in try blocks (when evaluating their corresponding except and finally
        blocks). Checkers that want to treat the statements as executed
        (e.g. for unused-variable) may need to add them back.
        

## NamesConsumer.mark_as_consumed {doc}
Mark the given nodes as consumed for the name.

        If all of the nodes for the name were consumed, delete the name from
        the to_consume dictionary
        

## NamesConsumer.get_next_to_consume {doc}
Return a list of the nodes that define `node` from this scope.

        If it is uncertain whether a node will be consumed, such as for statements in
        except blocks, add it to self.consumed_uncertain instead of returning it.
        Return None to indicate a special case that needs to be handled by the caller.
        

## NamesConsumer.get_next_to_consume#if:found_nodes and isinstance(parent_node, nodes.Assign) and parent_node == found_nodes[0].parent/if:lhs.name == name {trail}
this name is defined in this very statement

## NamesConsumer.get_next_to_consume#if:any( isinstance(child, nodes.Nonlocal) and node.name in child.names for child in node.frame(future=True).get_children() ) {lead}
Before filtering, check that this node's name is not a nonlocal

## NamesConsumer.get_next_to_consume#if:VariablesChecker._comprehension_between_frame_and_node(node) {lead}
And no comprehension is under the node's frame

## NamesConsumer.get_next_to_consume#if:found_nodes~1 {lead}
Filter out assignments in ExceptHandlers that node is not contained in

## NamesConsumer.get_next_to_consume#if:found_nodes~2 {lead}
Filter out assignments in an Except clause that the node is not
contained in, assuming they may fail

## NamesConsumer.get_next_to_consume#if:found_nodes~3 {lead}
If this node is in a Finally block of a Try/Finally,
filter out assignments in the try portion, assuming they may fail

## NamesConsumer.get_next_to_consume#if:found_nodes~4 {lead}
If this node is in an ExceptHandler,
filter out assignments in the try portion, assuming they may fail

## NamesConsumer._uncertain_nodes_in_except_blocks {doc}
Return any nodes in ``found_nodes`` that should be treated as uncertain
        because they are in an except block.
        

## NamesConsumer._uncertain_nodes_in_except_blocks#for:other_node in found_nodes/assign:closest_except_handler {lead}
Only testing for statements in the except block of TryExcept

## NamesConsumer._uncertain_nodes_in_except_blocks#for:other_node in found_nodes/if:closest_except_handler.parent_of(node) {lead}
If the other node is in the same scope as this node, assume it executes

## NamesConsumer._uncertain_nodes_in_except_blocks#for:other_node in found_nodes/if:try_block_returns {lead}
If the try block returns, assume the except blocks execute.

## NamesConsumer._uncertain_nodes_in_except_blocks#for:other_node in found_nodes/if:try_block_returns/if:isinstance(node_statement.parent, nodes.TryFinally) and node_statement in node_statement.parent.finalbody and closest_try_except.parent.parent_of(node_statement) {lead}
Exception: if this node is in the final block of the other_node_statement,
it will execute before returning. Assume the except statements are uncertain.

## NamesConsumer._uncertain_nodes_in_except_blocks#for:other_node in found_nodes/if:try_block_returns/if:isinstance(node_statement.parent, nodes.TryFinally) and node_statement in node_statement.parent.finalbody and closest_try_except.parent.parent_of(node_statement)/elif:all( NamesConsumer._defines_name_raises_or_returns(node.name, handler) for handler in closest_try_except.handlers ) {lead}
Assume the except blocks execute, so long as each handler
defines the name, raises, or returns.

## NamesConsumer._uncertain_nodes_in_except_blocks#for:other_node in found_nodes/call:uncertain_nodes.append {lead}
Passed all tests for uncertain execution

## NamesConsumer._defines_name_raises_or_returns {doc}
Return True if some child of `handler` defines the name `name`,
        raises, or returns.
        

## NamesConsumer._defines_name_raises_or_returns._define_raise_or_return#if:isinstance(stmt, nodes.If)/if:isinstance(stmt.test, nodes.NamedExpr) and stmt.test.target.name == name {lead}
Check for assignments inside the test

## NamesConsumer._check_loop_finishes_via_except {doc}
Check for a case described in https://github.com/PyCQA/pylint/issues/5683.

        It consists of a specific control flow scenario where the only
        non-break exit from a loop consists of the very except handler we are
        examining, such that code in the `else` branch of the loop can depend on it
        being assigned.

        Example:

        for _ in range(3):
            try:
                do_something()
            except:
                name = 1  <-- only non-break exit from loop
            else:
                break
        else:
            print(name)
        

## NamesConsumer._check_loop_finishes_via_except#if:not any( else_statement is node or else_statement.parent_of(node) for else_statement in closest_loop.orelse )/return {lead}
`node` not guarded by `else`

## NamesConsumer._check_loop_finishes_via_except#for:inner_else_statement in other_node_try_except.orelse/else/return {lead}
No break statement

## NamesConsumer._check_loop_finishes_via_except._try_in_loop_body {doc}
Return True if `other_node_try_except` is a descendant of `loop`.

## NamesConsumer._check_loop_finishes_via_except#if:not _try_in_loop_body(other_node_try_except, closest_loop)/for:ancestor in closest_loop.node_ancestors()/else/return {lead}
`other_node_try_except` didn't have a shared ancestor loop

## NamesConsumer._check_loop_finishes_via_except#for:loop_stmt in closest_loop.body/else/return {lead}
No continue found, so we arrived at our special case!

## NamesConsumer._recursive_search_for_continue_before_break {doc}
Return True if any Continue node can be found in descendants of `stmt`
        before encountering `break_stmt`, ignoring any nested loops.
        

## NamesConsumer._uncertain_nodes_in_try_blocks_when_evaluating_except_blocks {doc}
Return any nodes in ``found_nodes`` that should be treated as uncertain because they
        are in a try block and the ``node_statement`` being evaluated is in one of its except handlers.
        

## NamesConsumer._uncertain_nodes_in_try_blocks_when_evaluating_except_blocks#for:other_node in found_nodes/if:other_node_statement is closest_except_handler {lead}
If the other statement is the except handler guarding `node`, it executes

## NamesConsumer._uncertain_nodes_in_try_blocks_when_evaluating_except_blocks#for:other_node in found_nodes/assign:( other_node_try_ancestor, other_node_try_ancestor_visited_child, ) {lead}
Ensure other_node is in a try block

## NamesConsumer._uncertain_nodes_in_try_blocks_when_evaluating_except_blocks#for:other_node in found_nodes/if:not any( closest_except_handler in other_node_try_ancestor.handlers or other_node_try_ancestor_except_handler in closest_except_handler.node_ancestors() for other_node_try_ancestor_except_handler in other_node_try_ancestor.handlers ) {lead}
Make sure nesting is correct -- there should be at least one
except handler that is a sibling attached to the try ancestor,
or is an ancestor of the try ancestor.

## NamesConsumer._uncertain_nodes_in_try_blocks_when_evaluating_except_blocks#for:other_node in found_nodes/call:uncertain_nodes.append {lead}
Passed all tests for uncertain execution

## NamesConsumer._uncertain_nodes_in_try_blocks_when_evaluating_finally_blocks#for:other_node in found_nodes/if:child_of_other_node_try_finally_ancestor not in other_node_try_finally_ancestor.body {lead}
other_node needs to descend from the try of a try/finally.

## NamesConsumer._uncertain_nodes_in_try_blocks_when_evaluating_finally_blocks#for:other_node in found_nodes/if:other_node_try_finally_ancestor is not closest_try_finally_ancestor and not any( other_node_final_statement is closest_try_finally_ancestor or other_node_final_statement.parent_of( closest_try_finally_ancestor ) for other_node_final_statement in other_node_try_finally_ancestor.finalbody ) {lead}
If the two try/finally ancestors are not the same, then
node_statement's closest try/finally ancestor needs to be in
the final body of other_node's try/finally ancestor, or
descend from one of the statements in that final body.

## NamesConsumer._uncertain_nodes_in_try_blocks_when_evaluating_finally_blocks#for:other_node in found_nodes/call:uncertain_nodes.append {lead}
Passed all tests for uncertain execution

## VariablesChecker {doc}
BaseChecker for variables.

    Checks for
    * unused variables / imports
    * undefined variables
    * redefinition of variable from builtins or from an outer scope or except handler
    * use of variable before assignment
    * __all__ consistency
    * self/cls assignment
    

## VariablesChecker.open {doc}
Called when loading the checker.

## VariablesChecker.visit_module {doc}
Visit module : update consumption analysis variable
        checks globals doesn't overrides builtins.
        

## VariablesChecker.leave_module {doc}
Leave module: check globals.

## VariablesChecker.leave_module#if:"__all__" in node.locals {lead}
attempt to check for __all__ if defined

## VariablesChecker.leave_module#call:self._check_globals {lead}
check for unused globals

## VariablesChecker.leave_module#if:not self.linter.config.init_import and node.package {lead}
don't check unused imports in __init__ files

## VariablesChecker.visit_classdef {doc}
Visit class: update consumption analysis variable.

## VariablesChecker.leave_classdef {doc}
Leave class: update consumption analysis variable.

## VariablesChecker.leave_classdef#call:self._to_consume.pop {lead}
do not check for not used locals here (no sense)

## VariablesChecker.visit_lambda {doc}
Visit lambda: update consumption analysis variable.

## VariablesChecker.leave_lambda {doc}
Leave lambda: update consumption analysis variable.

## VariablesChecker.leave_lambda#call:self._to_consume.pop {lead}
do not check for not used locals here

## VariablesChecker.visit_generatorexp {doc}
Visit genexpr: update consumption analysis variable.

## VariablesChecker.leave_generatorexp {doc}
Leave genexpr: update consumption analysis variable.

## VariablesChecker.leave_generatorexp#call:self._to_consume.pop {lead}
do not check for not used locals here

## VariablesChecker.visit_dictcomp {doc}
Visit dictcomp: update consumption analysis variable.

## VariablesChecker.leave_dictcomp {doc}
Leave dictcomp: update consumption analysis variable.

## VariablesChecker.leave_dictcomp#call:self._to_consume.pop {lead}
do not check for not used locals here

## VariablesChecker.visit_setcomp {doc}
Visit setcomp: update consumption analysis variable.

## VariablesChecker.leave_setcomp {doc}
Leave setcomp: update consumption analysis variable.

## VariablesChecker.leave_setcomp#call:self._to_consume.pop {lead}
do not check for not used locals here

## VariablesChecker.visit_functiondef {doc}
Visit function: update consumption analysis variable and check locals.

## VariablesChecker.visit_functiondef#for:name, stmt in node.items()/if:name in globs and not isinstance(stmt, nodes.Global)/if:isinstance(definition, nodes.ImportFrom) and definition.modname == FUTURE/continue {lead}
It is a __future__ directive, not a symbol.

## VariablesChecker.visit_functiondef#for:name, stmt in node.items()/if:name in globs and not isinstance(stmt, nodes.Global)/if:any( isinstance(definition.parent, nodes.If) and definition.parent.test.as_string() in TYPING_TYPE_CHECKS_GUARDS for definition in globs[name] ) {lead}
Do not take in account redefined names for the purpose
of type checking.:

## VariablesChecker.visit_functiondef#for:name, stmt in node.items()/if:name in globs and not isinstance(stmt, nodes.Global)/elif:utils.is_builtin(name) and not self._allowed_redefined_builtin(name) and not self._should_ignore_redefined_builtin(stmt)/call:self.add_message {lead}
do not print Redefining builtin for additional builtins

## VariablesChecker.leave_functiondef {doc}
Leave function: check function's locals are consumed.

## VariablesChecker.leave_functiondef#if:utils.is_error(node) {lead}
Don't check arguments of function which are only raising an exception.

## VariablesChecker.leave_functiondef#assign:is_method {lead}
Don't check arguments of abstract methods or within an interface.

## VariablesChecker.visit_global {doc}
Check names imported exists in the global scope.

## VariablesChecker.visit_global#for:name in node.names/try/except:astroid.NotFoundError/assign:assign_nodes {lead}
unassigned global, skip

## VariablesChecker.visit_global#for:name in node.names/for:anode in assign_nodes/if:anode.frame(future=True) is module/break {lead}
module level assignment

## VariablesChecker.visit_global#for:name in node.names/for:anode in assign_nodes/if:isinstance(anode, (nodes.ClassDef, nodes.FunctionDef)) and anode.parent is module/break {lead}
module level function assignment

## VariablesChecker.visit_global#for:name in node.names/for:anode in assign_nodes/else/if:not_defined_locally_by_import/call:self.add_message {lead}
global undefined at the module scope

## VariablesChecker.visit_name {doc}
Don't add the 'utils.only_required_for_messages' decorator here!

        It's important that all 'Name' nodes are visited, otherwise the
        'NamesConsumers' won't be correct.
        

## VariablesChecker.visit_name#if:stmt.fromlineno is None/assert:not stmt.root().file.endswith(".py") {lead}
name node from an astroid built from live code, skip

## VariablesChecker._undefined_and_used_before_checker#assign:base_scope_type {lead}
iterates through parent scopes, from the inner to the outer

## VariablesChecker._undefined_and_used_before_checker#for:i in range(start_index, -1, -1)/if:self._should_node_be_skipped(node, current_consumer, i == start_index) {lead}
Certain nodes shouldn't be checked as they get checked another time

## VariablesChecker._undefined_and_used_before_checker#for:i in range(start_index, -1, -1)/if:nodes_to_consume/assign:nodes_to_consume {lead}
Any nodes added to consumed_uncertain by get_next_to_consume()
should be added back so that they are marked as used.
They will have already had a chance to emit used-before-assignment.
We check here instead of before every single return in _check_consumer()

## VariablesChecker._undefined_and_used_before_checker#if:self._is_undefined_variable_enabled and not ( node.name in nodes.Module.scope_attrs or utils.is_builtin(node.name) or node.name in self.linter.config.additional_builtins or ( node.name == "__class__" and isinstance(frame, nodes.FunctionDef) and frame.is_method() ) ) and not utils.node_ignores_exception(node, NameError) {lead}
we have not found the name, if it isn't a builtin, that's an
undefined name !

## VariablesChecker._should_node_be_skipped {doc}
Tests a consumer and node for various conditions in which the node
        shouldn't be checked for the undefined-variable and used-before-assignment checks.
        

## VariablesChecker._should_node_be_skipped#if:consumer.scope_type == "class"/if:utils.is_ancestor_name(consumer.node, node) or ( not is_start_index and self._ignore_class_scope(node) ) {lead}
The list of base classes in the class definition is not part
of the class body.
If the current scope is a class scope but it's not the inner
scope, ignore it. This prevents to access this scope instead of
the globals one in function members when there are some common
names.

## VariablesChecker._should_node_be_skipped#if:consumer.scope_type == "class"/if:isinstance(node.parent, nodes.Keyword) and isinstance( node.parent.parent, nodes.ClassDef ) {lead}
Ignore inner class scope for keywords in class definition

## VariablesChecker._should_node_be_skipped#if:consumer.scope_type == "class"/elif:consumer.scope_type == "function" and self._defined_in_function_definition( node, consumer.node )/return {lead}
If the name node is used as a function default argument's value or as
a decorator, then start from the parent frame of the function instead
of the function frame - and thus open an inner class scope

## VariablesChecker._find_assigned_names_recursive {doc}
Update `target_names` in place with the names of assignment
        targets, recursively (to account for nested assignments).
        

## VariablesChecker._check_consumer {doc}
Checks a consumer for conditions that should trigger messages.

## VariablesChecker._check_consumer#if:node.name in current_consumer.consumed {lead}
If the name has already been consumed, only check it's not a loop
variable used outside the loop.

## VariablesChecker._check_consumer#if:node.name in current_consumer.consumed/if:utils.is_func_decorator(current_consumer.node) or not isinstance( node, nodes.ComprehensionScope ) {lead}
Avoid the case where there are homonyms inside function scope and
comprehension current scope (avoid bug #1731)

## VariablesChecker._check_consumer#if:not found_nodes/return {lead}
Mark for consumption any nodes added to consumed_uncertain by
get_next_to_consume() because they might not have executed.

## VariablesChecker._check_consumer#assign:is_recursive_klass {lead}
The class reuses itself in the class scope.

## VariablesChecker._check_consumer#if:is_recursive_klass and utils.get_node_first_ancestor_of_type(node, nodes.Lambda) and ( not utils.is_default_argument(node) or node.scope().parent.scope() is not defframe )/return {lead~1}
Self-referential class references are fine in lambda's --
As long as they are not part of the default argument directly
under the scope of the parent self-referring class.
Example of valid default argument:
class MyName3:
    myattr = 1
    mylambda3 = lambda: lambda a=MyName3: a
Example of invalid default argument:
class MyName4:
    myattr = 1
    mylambda4 = lambda a=MyName4: lambda: a

## VariablesChecker._check_consumer#if:is_recursive_klass and utils.get_node_first_ancestor_of_type(node, nodes.Lambda) and ( not utils.is_default_argument(node) or node.scope().parent.scope() is not defframe )/return {lead~2}
If the above conditional is True,
there is no possibility of undefined-variable
Also do not consume class name
(since consuming blocks subsequent checks)
-- quit

## VariablesChecker._check_consumer#if:maybe_before_assign and not utils.is_defined_before(node) and not astroid.are_exclusive(stmt, defstmt, ("NameError",))/assign:defined_by_stmt {lead}
Used and defined in the same place, e.g `x += 1` and `del x`

## VariablesChecker._check_consumer#if:maybe_before_assign and not utils.is_defined_before(node) and not astroid.are_exclusive(stmt, defstmt, ("NameError",))/if:is_recursive_klass or defined_by_stmt or annotation_return or isinstance(defstmt, nodes.Delete)/if:not utils.node_ignores_exception(node, NameError)/if:not ( self._postponed_evaluation_enabled and isinstance( stmt, ( nodes.AnnAssign, nodes.FunctionDef, nodes.Arguments, ), ) and node.name in node.root().locals ) {lead}
Handle postponed evaluation of annotations

## VariablesChecker._check_consumer#if:maybe_before_assign and not utils.is_defined_before(node) and not astroid.are_exclusive(stmt, defstmt, ("NameError",))/if:is_recursive_klass or defined_by_stmt or annotation_return or isinstance(defstmt, nodes.Delete)/elif:base_scope_type != "lambda"/if:not ( self._postponed_evaluation_enabled and isinstance(stmt, (nodes.AnnAssign, nodes.FunctionDef)) ) {lead~1}
E0601 may *not* occurs in lambda scope.

## VariablesChecker._check_consumer#if:maybe_before_assign and not utils.is_defined_before(node) and not astroid.are_exclusive(stmt, defstmt, ("NameError",))/if:is_recursive_klass or defined_by_stmt or annotation_return or isinstance(defstmt, nodes.Delete)/elif:base_scope_type != "lambda"/if:not ( self._postponed_evaluation_enabled and isinstance(stmt, (nodes.AnnAssign, nodes.FunctionDef)) ) {lead~2}
Handle postponed evaluation of annotations

## VariablesChecker._check_consumer#if:maybe_before_assign and not utils.is_defined_before(node) and not astroid.are_exclusive(stmt, defstmt, ("NameError",))/if:is_recursive_klass or defined_by_stmt or annotation_return or isinstance(defstmt, nodes.Delete)/elif:base_scope_type == "lambda"/if:isinstance(frame, nodes.ClassDef) and node.name in frame.locals and stmt.fromlineno <= defstmt.fromlineno {lead}
E0601 can occur in class-level scope in lambdas, as in
the following example:
  class A:
     x = lambda attr: f + attr
     f = 42
We check lineno because doing the following is fine:
  class A:
     x = 42
     y = lambda attr: x + attr

## VariablesChecker.visit_import {doc}
Check modules attribute accesses.

## VariablesChecker.visit_import#if:not self._analyse_fallback_blocks and utils.is_from_fallback_block(node)/return {lead}
No need to verify this, since ImportError is already
handled by the client code.

## VariablesChecker.visit_import#if:utils.is_node_in_guarded_import_block(node) is True/return {lead}
Don't verify import if part of guarded import block
I.e. `sys.version_info` or `typing.TYPE_CHECKING`

## VariablesChecker.visit_importfrom {doc}
Check modules attribute accesses.

## VariablesChecker.visit_importfrom#if:not self._analyse_fallback_blocks and utils.is_from_fallback_block(node)/return {lead}
No need to verify this, since ImportError is already
handled by the client code.

## VariablesChecker.visit_importfrom#if:utils.is_node_in_guarded_import_block(node) is True/return {lead}
Don't verify import if part of guarded import block
I.e. `sys.version_info` or `typing.TYPE_CHECKING`

## VariablesChecker.visit_assign {doc}
Check unbalanced tuple unpacking for assignments and unpacking
        non-sequences as well as in case self/cls get assigned.
        

## VariablesChecker.visit_listcomp {lead}
listcomp have now also their scope

## VariablesChecker.visit_listcomp {doc}
Visit listcomp: update consumption analysis variable.

## VariablesChecker.leave_listcomp {doc}
Leave listcomp: update consumption analysis variable.

## VariablesChecker.leave_listcomp#call:self._to_consume.pop {lead}
do not check for not used locals here

## VariablesChecker._analyse_fallback_blocks#decorator:cached_property {lead}
Relying on other checker's options, which might not have been initialized yet.

## VariablesChecker._in_lambda_or_comprehension_body {doc}
Return True if node within a lambda/comprehension body (or similar) and thus should not have access to class attributes in frame.

## VariablesChecker._in_lambda_or_comprehension_body#while:parent is not None/if:isinstance(parent, nodes.Lambda) and child is not parent.args/return {lead}
Body of lambda should not have access to class attributes.

## VariablesChecker._in_lambda_or_comprehension_body#while:parent is not None/if:isinstance(parent, nodes.Comprehension) and child is not parent.iter/return {lead}
Only iter of list/set/dict/generator comprehension should have access.

## VariablesChecker._in_lambda_or_comprehension_body#while:parent is not None/if:isinstance(parent, nodes.ComprehensionScope) and not ( parent.generators and child is parent.generators[0] )/return {lead}
Body of list/set/dict/generator comprehension should not have access to class attributes.
Furthermore, only the first generator (if multiple) in comprehension should have access.

## VariablesChecker._is_variable_violation#param:frame {trail}
scope of statement of node

## VariablesChecker._is_variable_violation#if:frame is not defframe/elif:defframe.parent is None/if:node.name in defframe.scope_attrs or astroid.builtin_lookup(node.name)[1] {lead}
we are at the module level, check the name is not
defined in builtins

## VariablesChecker._is_variable_violation#if:frame is not defframe/else/assign:forbid_lookup {lead}
we are in a local scope, check the name is not
defined in global or builtin scope
skip this lookup if name is assigned later in function scope/lambda
Note: the node.frame() is not the same as the `frame` argument which is
equivalent to frame.statement().scope()

## VariablesChecker._is_variable_violation#if:frame is not defframe/else/if:not forbid_lookup and defframe.root().lookup(node.name)[1]/elif:node.name in defframe.locals {lead}
check if we have a nonlocal

## VariablesChecker._is_variable_violation#if:base_scope_type == "lambda" and isinstance(frame, nodes.ClassDef) and node.name in frame.locals/assign:maybe_before_assign {lead}
This rule verifies that if the definition node of the
checked name is an Arguments node and if the name
is used a default value in the arguments defaults
and the actual definition of the variable label
is happening before the Arguments definition.

bar = None
foo = lambda bar=bar: bar

In this case, maybe_before_assign should be False, otherwise
it should be True.

## VariablesChecker._is_variable_violation#if:base_scope_type == "lambda" and isinstance(frame, nodes.ClassDef) and node.name in frame.locals/elif:isinstance(defframe, nodes.ClassDef) and isinstance( frame, nodes.FunctionDef )/if:node is frame.returns and defframe.parent_of(frame.returns) {lead}
Special rule for function return annotations,
using a name defined earlier in the class containing the function.

## VariablesChecker._is_variable_violation#if:base_scope_type == "lambda" and isinstance(frame, nodes.ClassDef) and node.name in frame.locals/elif:isinstance(defframe, nodes.ClassDef) and isinstance( frame, nodes.FunctionDef )/if:node is frame.returns and defframe.parent_of(frame.returns)/if:frame.returns.name in defframe.locals and defframe.locals[node.name][0].lineno < frame.lineno/assign:maybe_before_assign {lead}
Detect class assignments with a name defined earlier in the
class. In this case, no warning should be raised.

## VariablesChecker._is_variable_violation#if:base_scope_type == "lambda" and isinstance(frame, nodes.ClassDef) and node.name in frame.locals/else/if:maybe_before_assign and stmt.fromlineno == defstmt.fromlineno/if:isinstance(defframe, nodes.FunctionDef) and frame is defframe and defframe.parent_of(node) and stmt is not defstmt/assign:maybe_before_assign {lead}
Single statement function, with the statement on the
same line as the function definition

## VariablesChecker._is_variable_violation#if:base_scope_type == "lambda" and isinstance(frame, nodes.ClassDef) and node.name in frame.locals/else/if:maybe_before_assign and stmt.fromlineno == defstmt.fromlineno/if:isinstance(defframe, nodes.FunctionDef) and frame is defframe and defframe.parent_of(node) and stmt is not defstmt/elif:isinstance( defstmt, ( nodes.Assign, nodes.AnnAssign, nodes.AugAssign, nodes.Expr, nodes.Return, ), ) and VariablesChecker._maybe_used_and_assigned_at_once(defstmt) and frame is defframe and defframe.parent_of(node) and stmt is defstmt/assign:maybe_before_assign {lead}
Single statement if, with assignment expression on same
line as assignment
x = b if (b := True) else False

## VariablesChecker._is_variable_violation#if:base_scope_type == "lambda" and isinstance(frame, nodes.ClassDef) and node.name in frame.locals/else/if:maybe_before_assign and stmt.fromlineno == defstmt.fromlineno/if:isinstance(defframe, nodes.FunctionDef) and frame is defframe and defframe.parent_of(node) and stmt is not defstmt/elif:isinstance( defstmt, ( nodes.Assign, nodes.AnnAssign, nodes.AugAssign, nodes.Expr, nodes.Return, ), ) and VariablesChecker._maybe_used_and_assigned_at_once(defstmt) and frame is defframe and defframe.parent_of(node) and stmt is defstmt/assign:maybe_before_assign {post}
Issue in the `ast` module until py39
Nodes in a multiline string have the same lineno
Could be false-positive without check

## VariablesChecker._is_variable_violation#if:base_scope_type == "lambda" and isinstance(frame, nodes.ClassDef) and node.name in frame.locals/else/if:maybe_before_assign and stmt.fromlineno == defstmt.fromlineno/if:isinstance(defframe, nodes.FunctionDef) and frame is defframe and defframe.parent_of(node) and stmt is not defstmt/elif:isinstance( defnode, nodes.NamedExpr ) and frame is defframe and defframe.parent_of(stmt) and stmt is defstmt and ( ( defnode.lineno == node.lineno and defnode.col_offset < node.col_offset ) or (defnode.lineno < node.lineno) or ( not PY39_PLUS and defnode.lineno == node.lineno and isinstance( defstmt, ( nodes.Assign, nodes.AnnAssign, nodes.AugAssign, nodes.Return, ), ) and isinstance(defstmt.value, nodes.JoinedStr) ) )/assign:maybe_before_assign {lead}
Expressions, with assignment expressions
Use only after assignment
b = (c := 2) and c

## VariablesChecker._is_variable_violation#if:base_scope_type == "lambda" and isinstance(frame, nodes.ClassDef) and node.name in frame.locals/else/if:isinstance(defstmt, (nodes.Import, nodes.ImportFrom)) {lead}
Look for type checking definitions inside a type checking guard.

## VariablesChecker._is_variable_violation#if:base_scope_type == "lambda" and isinstance(frame, nodes.ClassDef) and node.name in frame.locals/else/if:isinstance(defstmt, (nodes.Import, nodes.ImportFrom))/if:isinstance(defstmt_parent, nodes.If) and defstmt_parent.test.as_string() in TYPING_TYPE_CHECKS_GUARDS/assign:used_in_branch {lead}
Exempt those definitions that are used inside the type checking
guard or that are defined in both type checking guard branches.

## VariablesChecker._maybe_used_and_assigned_at_once {doc}
Check if `defstmt` has the potential to use and assign a name in the
        same statement.
        

## VariablesChecker._maybe_used_and_assigned_at_once#if:isinstance(defstmt.value, nodes.BaseContainer) and defstmt.value.elts/assign:value {lead}
The assignment must happen as part of the first element
e.g. "assert (x:= True), x"
NOT "assert x, (x:= True)"

## VariablesChecker._is_only_type_assignment {doc}
Check if variable only gets assigned a type and never a value.

## VariablesChecker._is_only_type_assignment#while:parent is not defstmt_frame.parent/for:inner_func in parent_scope.nodes_of_class(nodes.FunctionDef) {lead}
Find out if any nonlocals receive values in nested functions

## VariablesChecker._is_only_type_assignment#while:parent is not defstmt_frame.parent/for:ref_node in local_refs/if:defstmt_frame == node_frame and ref_node.lineno > node.lineno {lead}
If local ref is in the same frame as our node, but on a later lineno
we don't actually care about this local ref.
Local refs are ordered, so we break.
    print(var)
    var = 1  # <- irrelevant

## VariablesChecker._is_only_type_assignment#while:parent is not defstmt_frame.parent/for:ref_node in local_refs/if:not isinstance(ref_node.parent, nodes.AnnAssign) or ref_node.parent.value {lead}
If the parent of the local reference is anything but an AnnAssign
Or if the AnnAssign adds a value the variable will now have a value
    var = 1  # OR
    var: int = 1

## VariablesChecker._is_first_level_self_reference {doc}
Check if a first level method's annotation or default values
        refers to its own class, and return a consumer action.
        

## VariablesChecker._is_first_level_self_reference#if:node.frame(future=True).parent == defstmt and node.statement( future=True ) == node.frame(future=True)/if:utils.is_node_in_type_annotation_context(node) {lead}
Check if used as type annotation
Break if postponed evaluation is enabled

## VariablesChecker._is_first_level_self_reference#if:node.frame(future=True).parent == defstmt and node.statement( future=True ) == node.frame(future=True)/if:isinstance(node.parent, nodes.Call) and isinstance( node.parent.parent, nodes.Arguments ) {lead}
Check if used as default value by calling the class

## VariablesChecker._is_never_evaluated {doc}
Check if a NamedExpr is inside a side of if ... else that never
        gets evaluated.
        

## VariablesChecker._ignore_class_scope {doc}
Return True if the node is in a local class scope, as an assignment.

        Detect if we are in a local class scope, as an assignment.
        For example, the following is fair game.

        class A:
           b = 1
           c = lambda b=b: b * b

        class B:
           tp = 1
           def func(self, arg: tp):
               ...
        class C:
           tp = 2
           def func(self, arg=tp):
               ...
        class C:
           class Tp:
               pass
           class D(Tp):
               ...
        

## VariablesChecker._loopvar_name#assign:astmts~1 {lead}
filter variables according to node's scope

## VariablesChecker._loopvar_name#assign:scope {lead}
If this variable usage exists inside a function definition
that exists in the same loop,
the usage is safe because the function will not be defined either if
the variable is not defined.

## VariablesChecker._loopvar_name#if:isinstance(scope, nodes.Lambda) and any( asmt.scope().parent_of(scope) for asmt in astmts ) {lead}
FunctionDef subclasses Lambda due to a curious ontology. Check both.
See https://github.com/PyCQA/astroid/issues/291
TODO: Revisit when astroid 3.0 includes the change

## VariablesChecker._loopvar_name#if:not astmts or ( astmts[0].parent == astmts[0].root() and astmts[0].parent.parent_of(node) ) or ( astmts[0].is_statement or not isinstance(astmts[0].parent, nodes.Module) and astmts[0].statement(future=True).parent_of(node) ) {lead}
Filter variables according to their respective scope. Test parent
and statement to avoid #74747. This is not a total fix, which would
introduce a mechanism similar to special attribute lookup in
modules. Also, in order to get correct inference in this case, the
scope lookup rules would need to be changed to return the initial
assignment (which does not exist in code per se) as well as any later
modifications.

## VariablesChecker._loopvar_name#try {lead}
For functions we can do more by inferring the length of the itered object

## VariablesChecker._loopvar_name#try/else/if:isinstance(inferred, astroid.Instance) and inferred.qname() == BUILTIN_RANGE/return {lead}
Consider range() objects safe, even if they might not yield any results.

## VariablesChecker._loopvar_name#try/else/assign:sequences {lead}
Consider sequences.

## VariablesChecker._check_is_unused#if:self._is_name_ignored(stmt, name) {lead}
Ignore some special names specified by user configuration.

## VariablesChecker._check_is_unused#if:isinstance(node, nodes.FunctionDef) and name == "__class__" and len(node.locals["__class__"]) == 1 and isinstance(node.locals["__class__"][0], nodes.ClassDef) {lead}
Ignore names that were added dynamically to the Function scope

## VariablesChecker._check_is_unused#if:isinstance(stmt, (nodes.Global, nodes.Import, nodes.ImportFrom)) {lead}
Ignore names imported by the global statement.

## VariablesChecker._check_is_unused#if:isinstance(stmt, (nodes.Global, nodes.Import, nodes.ImportFrom))/if:global_names and _import_name_is_global(stmt, global_names) {lead}
Detect imports, assigned to global statements.

## VariablesChecker._check_is_unused#if:name in comprehension_target_names {lead}
Ignore names in comprehension targets

## VariablesChecker._check_is_unused#if:name in argnames {lead}
Care about functions with unknown argument (builtins)

## VariablesChecker._check_is_unused#if:name in argnames/else/if:isinstance(stmt, (nodes.Import, nodes.ImportFrom))/if:len(stmt.names) > 1 {lead}
Need the complete name, which we don't have in .locals.

## VariablesChecker._check_is_unused#if:name in argnames/else/if:utils.is_overload_stub(node) {lead}
Don't check function stubs created only for type information

## VariablesChecker._check_is_unused#if:name in argnames/else/if:isinstance(stmt.parent, nodes.ExceptHandler) and any( n.name == name for n in stmt.parent.nodes_of_class(nodes.Name) ) {lead}
Special case for exception variable

## VariablesChecker._check_unused_arguments#if:is_method/if:node.type != "staticmethod" and name == argnames[0] {lead}
Don't warn for the first argument of a (non static) method

## VariablesChecker._check_unused_arguments#if:is_method/assign:overridden {lead}
Don't warn for argument of an overridden method

## VariablesChecker._check_unused_arguments#if:any( node.name.startswith(cb) or node.name.endswith(cb) for cb in self.linter.config.callbacks ) {lead}
Don't check callback arguments

## VariablesChecker._check_unused_arguments#if:utils.is_registered_in_singledispatch_function(node) {lead}
Don't check arguments of singledispatch.register function.

## VariablesChecker._check_unused_arguments#if:utils.is_overload_stub(node) {lead}
Don't check function stubs created only for type information

## VariablesChecker._check_unused_arguments#if:utils.is_protocol_class(klass) {lead}
Don't check protocol classes

## VariablesChecker._check_late_binding_closure {doc}
Check whether node is a cell var that is assigned within a containing loop.

        Special cases where we don't care about the error:
        1. When the node's function is immediately called, e.g. (lambda: i)()
        2. When the node's function is returned from within the loop, e.g. return lambda: i
        

## VariablesChecker._check_late_binding_closure#if:utils.is_default_argument(node, node_scope) {lead}
If node appears in a default argument expression,
look at the next enclosing frame instead

## VariablesChecker._check_late_binding_closure#if:not isinstance(node_scope, (nodes.Lambda, nodes.FunctionDef)) or node.name in node_scope.locals {lead}
Check if node is a cell var

## VariablesChecker._check_late_binding_closure#if:utils.is_comprehension(assign_scope)/else/assign:assignment_node {lead}
Look for an enclosing For loop.
Currently, we only consider the first assignment

## VariablesChecker._comprehension_between_frame_and_node {doc}
Return True if a ComprehensionScope intervenes between `node` and its frame.

## VariablesChecker._store_type_annotation_node {doc}
Given a type annotation, store all the name nodes it refers to.

## VariablesChecker._check_self_cls_assign {doc}
Check that self/cls don't get assigned.

## VariablesChecker._check_unpacking {doc}
Check for unbalanced tuple unpacking
        and unpacking non sequences.
        

## VariablesChecker._check_unpacking#if:isinstance(inferred.parent, nodes.Arguments) and isinstance(node.value, nodes.Name) and node.value.name == inferred.parent.vararg/return {lead}
Variable-length argument, we can't determine the length.

## VariablesChecker._check_unpacking#assign:values {lead}
Attempt to check unpacking is properly balanced

## VariablesChecker._check_unpacking#if:values is not None/if:len(targets) != len(values)/if:any(isinstance(target, nodes.Starred) for target in targets) {lead}
Check if we have starred nodes.

## VariablesChecker._check_unpacking#if:values is not None/elif:not utils.is_iterable(inferred) {lead}
attempt to check unpacking may be possible (i.e. RHS is iterable)

## VariablesChecker._nodes_to_unpack {doc}
Return the list of values of the `Assign` node.

## VariablesChecker._check_module_attrs {doc}
Check that module_names (list of string) are accessible through the
        given module, if the latest access name corresponds to a module, return it.
        

## VariablesChecker._check_all#for:elt in getattr(assigned, "elts", ())/if:elt_name in not_consumed {lead}
If elt is in not_consumed, remove it from not_consumed

## VariablesChecker._check_all#for:elt in getattr(assigned, "elts", ())/if:elt_name not in node.locals/if:not node.package/else/if:os.path.basename(basename) == "__init__"/try/except:SyntaxError/pass {lead}
don't yield a syntax-error warning,
because it will be later yielded
when the file will be checked

## VariablesChecker._check_imports#for:name, stmt in local_names/for:imports in stmt.names/if:isinstance(stmt, nodes.Import) or ( isinstance(stmt, nodes.ImportFrom) and not stmt.modname )/if:isinstance(stmt, nodes.ImportFrom) and SPECIAL_OBJ.search( imported_name )/continue {lead}
Filter special objects (__doc__, __all__) etc.,
because they can be imported for exporting.

## VariablesChecker._check_imports#for:name, stmt in local_names/for:imports in stmt.names/if:isinstance(stmt, nodes.Import) or ( isinstance(stmt, nodes.ImportFrom) and not stmt.modname )/if:is_type_annotation_import/continue {lead}
Most likely a typing import if it wasn't used so far.

## VariablesChecker._check_imports#for:name, stmt in local_names/for:imports in stmt.names/if:isinstance(stmt, nodes.Import) or ( isinstance(stmt, nodes.ImportFrom) and not stmt.modname )/elif:isinstance(stmt, nodes.ImportFrom) and stmt.modname != FUTURE/if:SPECIAL_OBJ.search(imported_name)/continue {lead}
Filter special objects (__doc__, __all__) etc.,
because they can be imported for exporting.

## VariablesChecker._check_imports#for:name, stmt in local_names/for:imports in stmt.names/if:isinstance(stmt, nodes.Import) or ( isinstance(stmt, nodes.ImportFrom) and not stmt.modname )/elif:isinstance(stmt, nodes.ImportFrom) and stmt.modname != FUTURE/if:_is_from_future_import(stmt, name)/continue {lead}
Check if the name is in fact loaded from a
__future__ import in another module.

## VariablesChecker._check_imports#for:name, stmt in local_names/for:imports in stmt.names/if:isinstance(stmt, nodes.Import) or ( isinstance(stmt, nodes.ImportFrom) and not stmt.modname )/elif:isinstance(stmt, nodes.ImportFrom) and stmt.modname != FUTURE/if:is_type_annotation_import/continue {lead}
Most likely a typing import if it wasn't used so far.

## VariablesChecker._check_imports#for:module, unused_list in unused_wildcard_imports.items() {lead}
Construct string for unused-wildcard-import message

## VariablesChecker._check_metaclasses {doc}
Update consumption analysis for metaclasses.

## VariablesChecker._check_metaclasses#assign:consumed {trail}
[(scope_locals, consumed_key)]

## VariablesChecker._check_metaclasses#for:scope_locals, name in consumed {lead}
Pop the consumed items, in order to avoid having
unused-import and unused-variable false positives

## VariablesChecker._check_classdef_metaclasses#if:not klass._metaclass/return {lead}
Skip if this class doesn't use explicitly a metaclass, but inherits it from ancestors

## VariablesChecker._check_classdef_metaclasses#assign:consumed {trail}
[(scope_locals, consumed_key)]

## VariablesChecker._check_classdef_metaclasses#if:name/for:scope_locals, _, _, _ in self._to_consume[::-1] {lead}
check enclosing scopes starting from most local

## VariablesChecker._check_classdef_metaclasses#if:name/assign:nodes_in_parent_scope {lead}
Check parent scope

## VariablesChecker._check_potential_index_error {doc}
Check for the potential-index-error message.

## VariablesChecker._check_potential_index_error#if:not isinstance(inferred_slice, nodes.Const) or not isinstance( inferred_slice.value, int ) {lead}
Currently we only check simple slices of a single integer

## VariablesChecker._check_potential_index_error#if:isinstance(node.value, (nodes.Tuple, nodes.List)) {lead}
If the node.value is a Tuple or List without inference it is defined in place

## VariablesChecker._check_potential_index_error#if:isinstance(node.value, (nodes.Tuple, nodes.List))/if:len(node.value.elts) < inferred_slice.value + 1 {lead}
Add 1 because iterables are 0-indexed
