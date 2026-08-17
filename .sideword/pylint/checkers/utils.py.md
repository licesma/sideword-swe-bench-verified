---
style: sphinx
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Some functions that may be useful for various checkers.

## _SPECIAL_METHODS_PARAMS {lead}
Dictionary which maps the number of expected parameters a
special method can have to a set of special methods.
The following keys are used to denote the parameters restrictions:

* None: variable number of parameters
* number: exactly that number of parameters
* tuple: these are the odd ones. Basically it means that the function
         can work with any number of arguments from that tuple,
         although it's best to implement it in order to accept
         all of them.

## is_inside_lambda {doc}
Return whether the given node is inside a lambda.

## get_all_elements {doc}
Recursively returns all atoms in nested lists and tuples.

## is_super {doc}
Return True if the node is referencing the "super" builtin function.

## is_error {doc}
Return true if the given function node only raises an exception.

## SPECIAL_BUILTINS#item:"__builtins__" {trail}
'__path__', '__file__')

## is_builtin_object {doc}
Returns True if the given node is an object from the __builtin__ module.

## is_builtin {doc}
Return true if <name> could be considered as a builtin defined by python.

## is_defined_in_scope#if:isinstance(scope, nodes.If)/elif:isinstance(scope, (nodes.Lambda, nodes.FunctionDef))/if:scope.args.is_argument(varname)/if:scope.args.parent_of(var_node) {lead}
If the name is found inside a default value
of a function, then let the search continue
in the parent's tree.

## is_defined_before {doc}
Check if the given variable node is defined before.

    Verify that the variable node is defined by a parent node
    (list, set, dict, or generator comprehension, lambda)
    or in a previous sibling node on the same line
    (statement_defining ; statement_using).
    

## is_defined_before#assign:stmt {lead}
possibly multiple statements on the same line using semicolon separator

## is_default_argument {doc}
Return true if the given Name node is used in function or lambda
    default argument's value.
    

## is_func_decorator {doc}
Return true if the name is used in function decorator.

## is_ancestor_name {doc}
Return whether `frame` is an astroid.Class node with `node` in the
    subtree of its bases attribute.
    

## is_being_called {doc}
Return True if node is the function being called in a Call node.

## assign_parent {doc}
Return the higher parent which is not an AssignName, Tuple or List node.

## overrides_a_method {doc}
Return True if <name> is a method overridden from an ancestor
    which is not the base object class.
    

## only_required_for_messages {doc}
Decorator to store messages that are handled by a checker method as an
    attribute of the function object.

    This information is used by ``ASTWalker`` to decide whether to call the decorated
    method or not. If none of the messages is enabled, the method will be skipped.
    Therefore, the list of messages must be well maintained at all times!
    This decorator only has an effect on ``visit_*`` and ``leave_*`` methods
    of a class inheriting from ``BaseChecker``.
    

## check_messages {doc}
Kept for backwards compatibility, deprecated.

    Use only_required_for_messages instead, which conveys the intent of the decorator much clearer.
    

## IncompleteFormatString {doc}
A format string ended in the middle of a format specifier.

## UnsupportedFormatCharacter {doc}
A format character in a format string is not one of the supported
    format characters.
    

## parse_format_string {doc}
Parses a format string, returning a tuple (keys, num_args).

    Where 'keys' is the set of mapping keys in the format string, and 'num_args' is the number
    of arguments required by the format string. Raises IncompleteFormatString or
    UnsupportedFormatCharacter if a parse error occurs.
    

## parse_format_string#while:i < len(format_string)/if:char == "%"/assign:key {lead}
Parse the mapping key (optional).

## parse_format_string#while:i < len(format_string)/if:char == "%"/while:char in "#0- +" {lead}
Parse the conversion flags (optional).

## parse_format_string#while:i < len(format_string)/if:char == "%"/if:char == "*" {lead}
Parse the minimum field width (optional).

## parse_format_string#while:i < len(format_string)/if:char == "%"/if:char == "." {lead}
Parse the precision (optional).

## parse_format_string#while:i < len(format_string)/if:char == "%"/if:char in "hlL" {lead}
Parse the length modifier (optional).

## parse_format_string#while:i < len(format_string)/if:char == "%"/assign:flags {lead}
Parse the conversion type (mandatory).

## collect_string_fields {doc}
Given a format string, return an iterator
    of all the valid format fields.

    It handles nested fields as well.
    

## collect_string_fields#try/for:result in parseiterator/if:all(item is None for item in result[1:])/continue {lead}
not a replacement format

## collect_string_fields#try/except:ValueError/if:exc.args[0].startswith("cannot switch from manual") {lead}
Probably the format string is invalid.

## collect_string_fields#try/except:ValueError/if:exc.args[0].startswith("cannot switch from manual")/yield~1 {lead}
On Jython, parsing a string with both manual
and automatic positions will fail with a ValueError,
while on CPython it will simply return the fields,
the validation being done in the interpreter (?).
We're just returning two mixed fields in order
to trigger the format-combined-specification check.

## parse_format_method_string {doc}
Parses a PEP 3101 format string, returning a tuple of
    (keyword_arguments, implicit_pos_args_cnt, explicit_pos_args).

    keyword_arguments is the set of mapping keys in the format string, implicit_pos_args_cnt
    is the number of arguments required by the format string and
    explicit_pos_args is the number of arguments passed with the position.
    

## is_attr_protected {doc}
Return True if attribute name is protected (start with _ and some other
    details), False otherwise.
    

## node_frame_class {doc}
Return the class that is wrapping the given node.

    The function returns a class for a method node (or a staticmethod or a
    classmethod), otherwise it returns `None`.
    

## get_outer_class {doc}
Return the class that is the outer class of given (nested) class_node.

## is_attr_private {doc}
Check that attribute name is private (at least two leading underscores,
    at most one trailing underscore).
    

## get_argument_from_call {doc}
Returns the specified argument from a function call.

    :param nodes.Call call_node: Node representing a function call to check.
    :param int position: position of the argument.
    :param str keyword: the keyword of the argument.

    :returns: The node representing the argument, None if the argument is not found.
    :rtype: nodes.Name
    :raises ValueError: if both position and keyword are None.
    :raises NoSuchArgumentError: if no argument at the provided position or with
    the provided keyword.
    

## inherit_from_std_ex {doc}
Return whether the given class node is subclass of
    exceptions.Exception.
    

## error_of_type {doc}
Check if the given exception handler catches
    the given error_type.

    The *handler* parameter is a node, representing an ExceptHandler node.
    The *error_type* can be an exception, such as AttributeError,
    the name of an exception, or it can be a tuple of errors.
    The function will return True if the handler catches any of the
    given errors.
    

## decorated_with_property {doc}
Detect if the given function node is decorated with a property.

## is_property_setter {doc}
Check if the given node is a property setter.

## is_property_deleter {doc}
Check if the given node is a property deleter.

## is_property_setter_or_deleter {doc}
Check if the given node is either a property setter or a deleter.

## _is_property_decorator#for:inferred in decorator.infer()/if:isinstance(inferred, nodes.ClassDef)/elif:isinstance(inferred, nodes.FunctionDef)/assign:returns {lead}
If decorator is function, check if it has exactly one return
and the return is itself a function decorated with property

## decorated_with {doc}
Determine if the `func` node has a decorator with the qualified name `qname`.

## decorated_with#for:decorator_node in decorators/if:isinstance(decorator_node, nodes.Call)/assign:decorator_node {lead}
We only want to infer the function name

## uninferable_final_decorators {doc}
Return a list of uninferable `typing.final` decorators in `node`.

    This function is used to determine if the `typing.final` decorator is used
    with an unsupported Python version; the decorator cannot be inferred when
    using a Python version lower than 3.8.
    

## uninferable_final_decorators#for:decorator in getattr(node, "nodes", [])/if:isinstance(decorator, nodes.Attribute) {lead}
Get the `Import` node. The decorator is of the form: @module.name

## uninferable_final_decorators#for:decorator in getattr(node, "nodes", [])/if:isinstance(decorator, nodes.Attribute)/elif:isinstance(decorator, nodes.Name) {lead}
Get the `ImportFrom` node. The decorator is of the form: @name

## uninferable_final_decorators#for:decorator in getattr(node, "nodes", [])/if:not import_nodes {lead}
The `final` decorator is expected to be found in the
import_nodes. Continue if we don't find any `Import` or `ImportFrom`
nodes for this decorator.

## uninferable_final_decorators#for:decorator in getattr(node, "nodes", [])/assign:is_from_import {lead}
Check if the import is of the form: `from typing import final`

## uninferable_final_decorators#for:decorator in getattr(node, "nodes", [])/assign:is_import {lead}
Check if the import is of the form: `import typing`

## unimplemented_abstract_methods {doc}
Get the unimplemented abstract methods for the given *node*.

    A method can be considered abstract if the callback *is_abstract_cb*
    returns a ``True`` value. The check defaults to verifying that
    a method is decorated with abstract methods.
    The function will work only for new-style classes. For old-style
    classes, it will simply return an empty dictionary.
    For the rest of them, it will return a dictionary of abstract method
    names and their inferred objects.
    

## unimplemented_abstract_methods#try/except:NotImplementedError/return {lead}
Old style class, it will not have a mro.

## unimplemented_abstract_methods#try/except:astroid.ResolveError/return {lead}
Probably inconsistent hierarchy, don't try to figure this out here.

## unimplemented_abstract_methods#for:ancestor in mro/for:obj in ancestor.values()/if:isinstance(obj, nodes.AssignName)/if:not inferred/if:obj.name in visited {lead}
Might be an abstract function,
but since we don't have enough information
in order to take this decision, we're taking
the *safe* decision instead.

## unimplemented_abstract_methods#for:ancestor in mro/for:obj in ancestor.values()/if:isinstance(inferred, nodes.FunctionDef)/assign:abstract {lead}
It's critical to use the original name,
since after inferring, an object can be something
else than expected, as in the case of the
following assignment.

class A:
    def keys(self): pass
    __iter__ = keys

## find_try_except_wrapper_node {doc}
Return the ExceptHandler or the TryExcept node in which the node is.

## find_except_wrapper_node_in_scope {doc}
Return the ExceptHandler in which the node is, without going out of scope.

## find_except_wrapper_node_in_scope#for:current in node.node_ancestors()/if:isinstance(current, astroid.scoped_nodes.LocalsDictNodeNG)/return {lead}
If we're inside a function/class definition, we don't want to keep checking
higher ancestors for `except` clauses, because if these exist, it means our
function/class was defined in an `except` clause, rather than the current code
actually running in an `except` clause.

## is_from_fallback_block {doc}
Check if the given node is from a fallback import block.

## get_exception_handlers {doc}
Return the collections of handlers handling the exception in arguments.

    Args:
        node (nodes.NodeNG): A node that is potentially wrapped in a try except.
        exception (builtin.Exception or str): exception or name of the exception.

    Returns:
        list: the collection of handlers that are handling the exception or None.

    

## is_node_inside_try_except {doc}
Check if the node is directly under a Try/Except statement
    (but not under an ExceptHandler!).

    Args:
        node (nodes.Raise): the node raising the exception.

    Returns:
        bool: True if the node is inside a try/except statement, False otherwise.
    

## node_ignores_exception {doc}
Check if the node is in a TryExcept which handles the given exception.

    If the exception is not given, the function is going to look for bare
    excepts.
    

## class_is_abstract {doc}
Return true if the given class node should be considered as an abstract
    class.
    

## class_is_abstract#assign:meta {lead}
Only check for explicit metaclass=ABCMeta on this specific class

## class_is_abstract#for:ancestor in node.ancestors()/if:ancestor.name == "ABC" and ancestor.root().name in ABC_MODULES/return {lead}
abc.ABC inheritance

## _supports_protocol_method#if:isinstance(first, nodes.AssignName) {lead}
Return False if a constant is assigned

## _supports_protocol_method#if:isinstance(first, nodes.AssignName)/if:this_assign_parent is None/return {lead}
Cannot imagine this being None, but return True to avoid false positives

## _supports_protocol#if:isinstance(value, nodes.ClassDef)/assign:meta {lead}
classobj can only be iterable if it has an iterable metaclass

## _supports_protocol#if:isinstance(value, nodes.ComprehensionScope) {lead}
TODO: 2.14: Should be covered by https://github.com/PyCQA/astroid/pull/1475

## safe_infer {doc}
Return the inferred value for the given node.

    Return None if inference failed or if there is some ambiguity (more than
    one node has been inferred of different types).
    

## safe_infer#try~2/for:inferred in infer_gen/if:inferred_type not in inferred_types/return {trail}
If there is ambiguity on the inferred node.

## safe_infer#try~2/for:inferred in infer_gen/if:isinstance(inferred, nodes.FunctionDef) and inferred.args.args is not None and isinstance(value, nodes.FunctionDef) and value.args.args is not None and len(inferred.args.args) != len(value.args.args)/return {trail}
Different number of arguments indicates ambiguity

## safe_infer#try~2/except:astroid.InferenceError/return {trail}
There is some kind of ambiguity

## has_known_bases {doc}
Return true if all base classes of a class could be inferred.

## node_type {doc}
Return the inferred type for `node`.

    If there is more than one possible type, or if inferred type is Uninferable or None,
    return None
    

## node_type#assign:types {lead}
check there is only one possible type for the assign node. Else we
don't handle it for now

## is_registered_in_singledispatch_function {doc}
Check if the given function node is a singledispatch function.

## is_registered_in_singledispatch_function#for:decorator in decorators/if:not isinstance(decorator, nodes.Call) {lead}
func.register are function calls

## get_node_last_lineno {doc}
Get the last lineno of the given node.

    For a simple statement this will just be node.lineno,
    but for a node that has child statements (e.g. a method) this will be the lineno of the last
    child statement recursively.
    

## get_node_last_lineno#if:getattr(node, "finalbody", False) {lead}
'finalbody' is always the last clause in a try statement, if present

## get_node_last_lineno#if:getattr(node, "orelse", False) {lead}
For if, while, and for statements 'orelse' is always the last clause.
For try statements 'orelse' is the last in the absence of a 'finalbody'

## get_node_last_lineno#if:getattr(node, "handlers", False) {lead}
try statements have the 'handlers' last if there is no 'orelse' or 'finalbody'

## get_node_last_lineno#if:getattr(node, "body", False) {lead}
All compound statements have a 'body'

## get_node_last_lineno#return {lead}
Not a compound statement

## is_postponed_evaluation_enabled {doc}
Check if the postponed evaluation of annotations is enabled.

## is_class_subscriptable_pep585_with_postponed_evaluation_enabled {doc}
Check if class is subscriptable with PEP 585 and
    postponed evaluation enabled.
    

## subscriptable_with_postponed_evaluation_enabled {doc}
Check if class can be subscriptable in type annotation context.

## is_node_in_type_annotation_context {doc}
Check if node is in type annotation context.

    Check for 'AnnAssign', function 'Arguments',
    or part of function return type annotation.
    

## is_subclass_of {doc}
Check if first node is a subclass of second node.

    :param child: Node to check for subclass.
    :param parent: Node to check for superclass.
    :returns: True if child is derived from parent. False otherwise.
    

## is_overload_stub {doc}
Check if a node is a function stub decorated with typing.overload.

    :param node: Node to check.
    :returns: True if node is an overload function stub. False otherwise.
    

## is_protocol_class {doc}
Check if the given node represents a protocol class.

    :param cls: The node to check
    :returns: True if the node is a typing protocol class, false otherwise.
    

## is_protocol_class#return {lead}
Use .ancestors() since not all protocol classes can have
their mro deduced.

## is_call_of_name {doc}
Checks if node is a function call with the given name.

## is_test_condition {doc}
Returns true if the given node is being tested for truthiness.

## is_classdef_type {doc}
Test if ClassDef node is Type.

## is_attribute_typed_annotation {doc}
Test if attribute is typed annotation in current node
    or any base nodes.
    

## is_assign_name_annotated_with {doc}
Test if AssignName node has `typing_name` annotation.

    Especially useful to check for `typing._SpecialForm` instances
    like: `Union`, `Optional`, `Literal`, `ClassVar`, `Final`.
    

## get_iterating_dictionary_name {doc}
Get the name of the dictionary which keys are being iterated over on
    a ``nodes.For`` or ``nodes.Comprehension`` node.

    If the iterating object is not either the keys method of a dictionary
    or a dictionary itself, this returns None.
    

## get_iterating_dictionary_name#if:isinstance(node.iter, nodes.Call) and isinstance(node.iter.func, nodes.Attribute) and node.iter.func.attrname == "keys" {lead}
Is it a proper keys call?

## get_iterating_dictionary_name#if:isinstance(node.iter, (nodes.Name, nodes.Attribute)) {lead}
Is it a dictionary?

## get_subscript_const_value {doc}
Returns the value 'subscript.slice' of a Subscript node.

    :param node: Subscript Node to extract value from
    :returns: Const Node containing subscript value
    :raises InferredTypeError: if the subscript node cannot be inferred as a Const
    

## get_import_name {doc}
Get a prepared module name from the given import node.

    In the case of relative imports, this will return the
    absolute qualified module name, which might be useful
    for debugging. Otherwise, the initial module name
    is returned unchanged.

    :param importnode: node representing import statement.
    :param modname: module name from import statement.
    :returns: absolute qualified module name of the module
        used in import.
    

## is_node_in_typing_guarded_import_block {doc}
Return True if node is part for guarded `typing.TYPE_CHECKING` if block.

## is_node_in_guarded_import_block {doc}
Return True if node is part for guarded if block.

    I.e. `sys.version_info` or `typing.TYPE_CHECKING`
    

## is_reassigned_after_current {doc}
Check if the given variable name is reassigned in the same scope after the current node.

## is_deleted_after_current {doc}
Check if the given variable name is deleted in the same scope after the current node.

## is_function_body_ellipsis {doc}
Checks whether a function body only consists of a single Ellipsis.

## returns_bool {doc}
Returns true if a node is a return that returns a constant boolean.

## get_node_first_ancestor_of_type {doc}
Return the first parent node that is any of the provided types (or None).

## get_node_first_ancestor_of_type_and_its_child {doc}
Modified version of get_node_first_ancestor_of_type to also return the
    descendant visited directly before reaching the sought ancestor.

    Useful for extracting whether a statement is guarded by a try, except, or finally
    when searching for a TryFinally ancestor.
    

## in_type_checking_block {doc}
Check if a node is guarded by a TYPE_CHECKS guard.

## in_for_else_branch {doc}
Returns True if stmt is inside the else branch for a parent For stmt.
