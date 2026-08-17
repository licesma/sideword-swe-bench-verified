---
style: sphinx
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Try to find more bugs in the code using astroid inference capabilities.

## _unflatten#for:index, elem in enumerate(iterable)/if:isinstance(elem, Sequence) and not isinstance(elem, str)/elif:elem and not index/yield {lead}
We're interested only in the first element.

## _flatten_container#for:item in iterable {lead}
Flatten nested containers into a single iterable

## _is_owner_ignored {doc}
Check if the given owner should be ignored.

    This will verify if the owner's module is in *ignored_modules*
    or the owner's module fully qualified name is in *ignored_modules*
    or if the *ignored_modules* contains a pattern which catches
    the fully qualified name of the module.

    Also, similar checks are done for the owner itself, if its name
    matches any name from the *ignored_classes* or if its qualified
    name can be found in *ignored_classes*.
    

## _is_owner_ignored#for:ignore in ignored_modules/if:module_qname in ignored_modules or module_name in ignored_modules {lead}
Try to match the module name / fully qualified name directly

## _is_owner_ignored#for:ignore in ignored_modules/if:fnmatch.fnmatch(module_qname, ignore) {lead}
Try to see if the ignores pattern match against the module name.

## _is_owner_ignored#for:ignore in ignored_modules/assign:parts {lead}
Otherwise, we might have a root module name being ignored,
and the qualified owner has more levels of depth.

## _is_owner_ignored#assign:ignored_classes {lead}
Match against ignored classes.

## _similar_names {doc}
Given an owner and a name, try to find similar names.

    The similar names are searched given a distance metric and only
    a given number of choices will be returned.
    

## _similar_names#assign:picked {lead}
Now get back the values with a minimum, up to the given
limit or choices.

## _missing_member_hint#if:not names/return {lead}
No similar name.

## SEQUENCE_TYPES {lead}
builtin sequence types in Python 2 and 3.

## _emit_no_member {doc}
Try to see if no-member should be emitted for the given owner.

    The following cases are ignored:

        * the owner is a function and it has decorators.
        * the owner is an instance and it has __getattr__, __getattribute__ implemented
        * the module is explicitly ignored from no-member checks
        * the owner is a class and the name can be found in its metaclass.
        * The access node is protected by an except handler, which handles
          AttributeError, Exception or bare except.
        * The node is guarded behind and `IF` or `IFExp` node
    

## _emit_no_member#if:isinstance(owner, (astroid.Instance, nodes.ClassDef))/if:owner.has_dynamic_getattr()/try {lead}
Issue #2565: Don't ignore enums, as they have a `__getattr__` but it's not
invoked at this point.

## _emit_no_member#if:isinstance(owner, (astroid.Instance, nodes.ClassDef))/if:owner.has_dynamic_getattr()/if:metaclass/return {lead}
Renamed in Python 3.10 to `EnumType`

## _emit_no_member#if:isinstance(owner, (astroid.Instance, nodes.ClassDef))/if:utils.is_attribute_typed_annotation(owner, node.attrname) {lead}
Exclude typed annotations, since these might actually exist
at some point during the runtime of the program.

## _emit_no_member#if:isinstance(owner, astroid.objects.Super)/try {lead}
Verify if we are dealing with an invalid Super object.
If it is invalid, then there's no point in checking that
it has the required attribute. Also, don't fail if the
MRO is invalid.

## _emit_no_member#if:owner_name and node.attrname.startswith("_" + owner_name)/assign:unmangled_name {lead}
Test if an attribute has been mangled ('private' attribute)

## _emit_no_member#if:owner.parent and isinstance(owner.parent, nodes.ClassDef) and owner.parent.name == "EnumMeta" and owner_name == "__members__" and node.attrname in {"items", "values", "keys"}/return {lead}
Avoid false positive on Enum.__members__.{items(), values, keys}
See https://github.com/PyCQA/pylint/issues/4123

## _emit_no_member#assign:scope {lead}
Don't emit no-member if guarded behind `IF` or `IFExp`
  * Walk up recursively until if statement is found.
  * Check if condition can be inferred as `Const`,
      would evaluate as `False`,
      and whether the node is part of the `body`.
  * Continue checking until scope of node is reached.

## _enum_has_attribute#if:isinstance(owner, astroid.Instance)/if:enum_def is None/assign:enum_def {lead}
We don't inherit from anything, so try to find the parent
class definition and roll with that

## _enum_has_attribute#if:isinstance(owner, astroid.Instance)/assert:enum_def is not None {lead}
If this blows, something is clearly wrong

## _enum_has_attribute#assign:dunder_new {lead}
Find __new__ and __init__

## _enum_has_attribute#if:dunder_new {lead}
Find attributes defined in __new__

## _enum_has_attribute#if:dunder_new/assign:returned_obj_name {lead}
Get the object returned in __new__

## _enum_has_attribute#if:dunder_new/if:returned_obj_name is not None/assign:enum_attributes {lead}
Find all attribute assignments to the returned object

## _enum_has_attribute#if:dunder_init and dunder_init.body and dunder_init.args {lead}
Find attributes defined in __init__

## _enum_has_attribute#if:dunder_init and dunder_init.body and dunder_init.args/assign:enum_attributes {lead}
Grab the name referring to `self` from the function def

## _determine_callable#returns {post}
TODO: The typing of the second return variable is actually Literal[0,1]
We need typing on astroid.NodeNG.implicit_parameters for this
TODO: The typing of the third return variable can be narrowed to a Literal
We need typing on astroid.NodeNG.type for this

## _determine_callable#assign:parameters {lead}
Ordering is important, since BoundMethod is a subclass of UnboundMethod,
and Function inherits Lambda.

## _determine_callable#if:isinstance(callable_obj, bases.BoundMethod)/return {lead}
Bound methods have an extra implicit 'self' argument.

## _determine_callable#if:isinstance(callable_obj, nodes.ClassDef)/try {lead}
Class instantiation, lookup __new__ instead.
If we only find object.__new__, we can safely check __init__
instead. If __new__ belongs to builtins, then we look
again for __init__ in the locals, since we won't have
argument information for the builtin __new__ function.

## _determine_callable#if:isinstance(callable_obj, nodes.ClassDef)/try/assign:new {lead}
Use the last definition of __new__.

## _determine_callable#if:isinstance(callable_obj, nodes.ClassDef)/if:not new or from_object or from_builtins/try/assign:callable_obj {lead}
Use the last definition of __init__.

## _determine_callable#if:isinstance(callable_obj, nodes.ClassDef)/return {lead}
both have an extra implicit 'cls'/'self' argument.

## _has_parent_of_type {doc}
Check if the given node has a parent of the given type.

## _no_context_variadic {doc}
Verify if the given call node has variadic nodes without context.

    This is a workaround for handling cases of nested call functions
    which don't have the specific call context at hand.
    Variadic arguments (variable positional arguments and variable
    keyword arguments) are inferred, inherently wrong, by astroid
    as a Tuple, respectively a Dict with empty elements.
    This can lead pylint to believe that a function call receives
    too few arguments.
    

## _no_context_variadic#for:name in statement.nodes_of_class(nodes.Name)/if:is_in_lambda_scope and isinstance(inferred.parent, nodes.Arguments)/assign:inferred_statement {lead}
The statement of the variadic will be the assignment itself,
so we need to go the lambda instead

## _is_invalid_metaclass#try/except:NotImplementedError/return {lead}
Cannot have a metaclass which is not a newstyle class.

## _infer_from_metaclass_constructor {doc}
Try to infer what the given *func* constructor is building.

    :param astroid.FunctionDef func:
        A metaclass constructor. Metaclass definitions can be
        functions, which should accept three arguments, the name of
        the class, the bases of the class and the attributes.
        The function could return anything, but usually it should
        be a proper metaclass.
    :param astroid.ClassDef cls:
        The class for which the *func* parameter should generate
        a metaclass.
    :returns:
        The class generated by the function or None,
        if we couldn't infer it.
    :rtype: astroid.ClassDef
    

## _is_invalid_isinstance_type#assign:inferred {lead}
Return True if we are sure that arg is not a type

## _is_invalid_isinstance_type#if:not inferred/return {lead}
Cannot infer it so skip it.

## TypeChecker {doc}
Try to find bugs in the code using type inference.

## TypeChecker.name {lead}
configuration section name

## TypeChecker.msgs {lead}
messages

## TypeChecker.options {lead}
configuration options

## TypeChecker.options#item:( "ignored-classes", { "default": ( "optparse.Values", "thread._local", "_thread._local", "argparse.Namespace", ), "type": "csv", "metavar": "<members names>", "help": "List of class names for which member attributes " "should not be checked (useful for classes with " "dynamically set attributes). This supports " "the use of qualified names.", }, ) {lead}
the defaults here are *stdlib* names that (almost) always
lead to false positives, since their idiomatic use is
'too dynamic' for pylint to grok.

## TypeChecker._compiled_generated_members#assign:generated_members {lead}
do this lazily since config not fully initialized in __init__
generated_members may contain regular expressions
(surrounded by quote `"` and followed by a comma `,`)
REQUEST,aq_parent,"[a-zA-Z]+_set{1,2}"' =>
('REQUEST', 'aq_parent', '[a-zA-Z]+_set{1,2}')

## TypeChecker.visit_functiondef#if:node.args.vararg and node.args.defaults {lead}
check for keyword arg before varargs

## TypeChecker.visit_classdef._metaclass_name#if:type(metaclass) is bases.Instance/return {lead}
Really do mean type, not isinstance, since subclasses of bases.Instance
like Const or Dict should use metaclass.as_string below.

## TypeChecker.visit_classdef#if:isinstance(metaclass, nodes.FunctionDef)/assign:metaclass {lead}
Try to infer the result.

## TypeChecker.visit_classdef#if:isinstance(metaclass, nodes.FunctionDef)/if:not metaclass/return {lead}
Don't do anything if we cannot infer the result.

## TypeChecker.visit_attribute {doc}
Check that the accessed attribute exists.

        to avoid too much false positives for now, we'll consider the code as
        correct if a single of the inferred nodes has the accessed attribute.

        function/method, super call and metaclasses are ignored
        

## TypeChecker.visit_attribute#assign:missingattr {lead}
list of (node, nodename) which are missing the attribute

## TypeChecker.visit_attribute#if:len(non_opaque_inference_results) != len(inferred) and self.linter.config.ignore_on_opaque_inference/return {lead}
There is an ambiguity in the inference. Since we can't
make sure that we won't emit a false positive, we just stop
whenever the inference returns an opaque inference object.

## TypeChecker.visit_attribute#for:owner in non_opaque_inference_results/try/except:astroid.NotFoundError/if:not _emit_no_member( node, owner, name, self._mixin_class_rgx, ignored_mixins=( "no-member" in self.linter.config.ignored_checks_for_mixins ), ignored_none=self.linter.config.ignore_none, ) {lead}
This can't be moved before the actual .getattr call,
because there can be more values inferred and we are
stopping after the first one which has the attribute in question.
The problem is that if the first one has the attribute,
but we continue to the next values which doesn't have the
attribute, then we'll have a false positive.
So call this only after the call has been made.

## TypeChecker.visit_attribute#for:owner in non_opaque_inference_results/try/else/for:attr_node in attr_nodes/try {lead}
Skip augmented assignments

## TypeChecker.visit_attribute#for:owner in non_opaque_inference_results/try/else/for:attr_node in attr_nodes/if:attr_parent is node.parent {lead}
Skip self-referencing assignments

## TypeChecker.visit_attribute#for:owner in non_opaque_inference_results/break {lead}
stop on the first found

## TypeChecker.visit_attribute#for:owner in non_opaque_inference_results/else/assign:done {lead}
we have not found any node with the attributes, display the
message for inferred nodes

## TypeChecker.visit_assign {doc}
Process assignments in the AST.

## TypeChecker._check_assignment_from_function_call {doc}
When assigning to a function call, check that the function returns a valid value.

## TypeChecker._check_assignment_from_function_call#if:isinstance(function_node, astroid.BoundMethod) and isinstance( function_node._proxied, astroid.UnboundMethod ) {lead}
Unwrap to get the actual function node object

## TypeChecker._check_assignment_from_function_call#if:not function_node.is_function or function_node.decorators or self._is_ignored_function(function_node) {lead}
Make sure that it's a valid function that we can analyze.
Ordered from less expensive to more expensive checks.

## TypeChecker._check_assignment_from_function_call#if:self._is_list_sort_method(node.value) {lead}
Fix a false-negative for list.sort(), see issue #5722

## TypeChecker._check_dundername_is_string {doc}
Check a string is assigned to self.__name__.

## TypeChecker._check_dundername_is_string#assign:lhs {lead}
Check the left-hand side of the assignment is <something>.__name__

## TypeChecker._check_dundername_is_string#assign:rhs {lead}
If the right-hand side is not a string

## TypeChecker._check_dundername_is_string#if:not (isinstance(inferred, nodes.Const) and isinstance(inferred.value, str))/call:self.add_message {lead}
Add the message

## TypeChecker._check_uninferable_call {doc}
Check that the given uninferable Call node does not
        call an actual function.
        

## TypeChecker._check_uninferable_call#assign:expr {lead}
Look for properties. First, obtain
the lhs of the Attribute node and search the attribute
there. If that attribute is a property or a subclass of properties,
then most likely it's not callable.

## TypeChecker._check_uninferable_call#for:attr in attrs/if:decorated_with_property(attr) {lead}
Decorated, see if it is decorated with a property.
Also, check the returns and see if they are callable.

## TypeChecker._check_uninferable_call#for:attr in attrs/if:decorated_with_property(attr)/if:all( return_node is astroid.Uninferable for return_node in call_results )/continue {lead}
We were unable to infer return values of the call, skipping

## TypeChecker._check_uninferable_call#for:attr in attrs/if:decorated_with_property(attr)/if:any(return_node.callable() for return_node in call_results)/continue {lead}
Only raise this issue if *all* the inferred values are not callable

## TypeChecker._check_argument_order {doc}
Match the supplied argument names against the function parameters.

        Warn if some argument names are not in the same order as they are in
        the function signature.
        

## TypeChecker._check_argument_order#try~1 {lead}
Check for called function being an object instance function
If so, ignore the initial 'self' argument in the signature

## TypeChecker._check_argument_order#try~2/assign:calling_parg_names {lead}
extract argument names, if they have names

## TypeChecker._check_argument_order#try~2/assign:calling_kwarg_names {lead}
Additionally, get names of keyword arguments to use in a full match
against parameters

## TypeChecker._check_argument_order#try~2/except:AttributeError/return {lead}
the type of arg does not provide a `.name`. In this case we
stop checking for out-of-order arguments because it is only relevant
for named variables.

## TypeChecker._check_argument_order#assign:arg_set {lead}
Don't check for ordering if there is an unmatched arg or param

## TypeChecker._check_argument_order#if:calling_parg_names != called_param_names[: len(calling_parg_names)] {lead}
Warn based on the equality of argument ordering

## TypeChecker._check_isinstance_args#if:len(node.args) != 2/return {lead}
isinstance called with wrong number of args

## TypeChecker.visit_call {doc}
Check that called functions/methods are inferred to callable objects,
        and that passed arguments match the parameters in the inferred function.
        

## TypeChecker.visit_call#try/except:ValueError/return {lead}
Any error occurred during determining the function type, most of
those errors are handled by different warnings.

## TypeChecker.visit_call#if:called.args.args is None/if:called.name == "isinstance"/call:self._check_isinstance_args {lead}
Verify whether second argument of isinstance is a valid type

## TypeChecker.visit_call#if:called.args.args is None/return {lead}
Built-in functions have no argument information.

## TypeChecker.visit_call#if:len(called.argnames()) != len(set(called.argnames()))/return {lead}
Duplicate parameter name (see duplicate-argument).  We can't really
make sense of the function call in this case, so just return.

## TypeChecker.visit_call#assign:call_site {lead}
Build the set of keyword arguments, checking for duplicate keywords,
and count the positional arguments.

## TypeChecker.visit_call#for:keyword in call_site.duplicated_keywords {lead}
Warn about duplicated keyword arguments, such as `f=24, **{'f': 24}`

## TypeChecker.visit_call#if:call_site.has_invalid_arguments() or call_site.has_invalid_keywords()/return {lead}
Can't make sense of this.

## TypeChecker.visit_call#if:hasattr(called, "decorators") and decorated_with( called, self.linter.config.signature_mutators ) {lead}
Has the function signature changed in ways we cannot reliably detect?

## TypeChecker.visit_call#assign:node_scope {lead}
Determine if we don't have a context for our call and we use variadics.

## TypeChecker.visit_call#assign:already_filled_positionals {lead}
These are coming from the functools.partial implementation in astroid

## TypeChecker.visit_call#assign:args {lead}
Analyze the list of formal parameters.

## TypeChecker.visit_call#for:i, arg in enumerate(args)/if:isinstance(arg, nodes.Tuple)/assign:name {post}
Don't store any parameter names within the tuple, since those
are not assignable from keyword arguments.

## TypeChecker.visit_call#for:i, arg in enumerate(args)/if:isinstance(arg, nodes.Tuple)/else/assign:name {lead}
This occurs with:
   def f( (a), (b) ): pass

## TypeChecker.visit_call#for:i in range(num_positional_args) {lead}
1. Match the positional arguments.

## TypeChecker.visit_call#for:i in range(num_positional_args)/if:i < len(parameters)/elif:called.args.vararg is not None/break {lead}
The remaining positional arguments get assigned to the *args
parameter.

## TypeChecker.visit_call#for:i in range(num_positional_args)/if:i < len(parameters)/elif:not overload_function/call:self.add_message {lead}
Too many positional arguments.

## TypeChecker.visit_call#for:keyword in keyword_args {lead}
2. Match the keyword arguments.

## TypeChecker.visit_call#for:keyword in keyword_args/if:keyword in parameter_name_to_index/assign:i {post}
Duplicate definition of function parameter.

## TypeChecker.visit_call#for:keyword in keyword_args/if:keyword in parameter_name_to_index/if:parameters[i][1]/if:not (keyword == "self" and called.qname() in STR_FORMAT) {lead}
Might be too hard-coded, but this can actually
happen when using str.format and `self` is passed
by keyword argument, as in `.format(self=self)`.
It's perfectly valid to so, so we're just skipping
it if that's the case.

## TypeChecker.visit_call#for:keyword in keyword_args/if:keyword in parameter_name_to_index/elif:keyword in kwparams/if:kwparams[keyword][1]/call:self.add_message {lead}
Duplicate definition of function parameter.

## TypeChecker.visit_call#for:keyword in keyword_args/if:keyword in parameter_name_to_index/elif:called.args.kwarg is not None/pass {lead}
The keyword argument gets assigned to the **kwargs parameter.

## TypeChecker.visit_call#for:keyword in keyword_args/if:keyword in parameter_name_to_index/elif:not overload_function/call:self.add_message {lead}
Unexpected keyword argument.

## TypeChecker.visit_call#if:node.kwargs {lead}
3. Match the **kwargs, if any.

## TypeChecker.visit_call#if:node.kwargs/for:i, [(name, defval), assigned] in enumerate(parameters)/if:name is not None {lead}
Assume that *kwargs provides values for all remaining
unassigned named parameters.

## TypeChecker.visit_call#if:node.kwargs/for:i, [(name, defval), assigned] in enumerate(parameters)/if:name is not None/else/pass {lead}
**kwargs can't assign to tuples.

## TypeChecker.visit_call#for:[(name, defval), assigned] in parameters {lead}
Check that any parameters without a default have been assigned
values.

## TypeChecker._keyword_argument_is_in_all_decorator_returns {doc}
Check if the keyword argument exists in all signatures of the
        return values of all decorators of the function.
        

## TypeChecker._keyword_argument_is_in_all_decorator_returns#for:decorator in func.decorators.nodes/if:not inferred {lead}
If we can't infer the decorator we assume it satisfies consumes
the keyword, so we don't raise false positives

## TypeChecker._keyword_argument_is_in_all_decorator_returns#for:decorator in func.decorators.nodes/if:not isinstance(inferred, nodes.FunctionDef) {lead}
We only check arguments of function decorators

## TypeChecker._keyword_argument_is_in_all_decorator_returns#for:decorator in func.decorators.nodes/for:return_value in inferred.infer_call_result()/if:not isinstance(return_value, nodes.FunctionDef) {lead}
infer_call_result() returns nodes.Const.None for None return values
so this also catches non-returning decorators

## TypeChecker._keyword_argument_is_in_all_decorator_returns#for:decorator in func.decorators.nodes/for:return_value in inferred.infer_call_result()/if:return_value.args.kwarg {lead}
If the return value uses a kwarg the keyword will be consumed

## TypeChecker._keyword_argument_is_in_all_decorator_returns#for:decorator in func.decorators.nodes/for:return_value in inferred.infer_call_result()/if:return_value.args.is_argument(keyword) {lead}
Check if the keyword is another type of argument

## TypeChecker._check_invalid_sequence_index#assign:parent_type {lead}
Look for index operations where the parent is a sequence type.
If the types can be determined, only allow indices to be int,
slice or instances with __index__.

## TypeChecker._check_invalid_sequence_index#if:subscript.ctx is astroid.Store {lead}
Determine what method on the parent this index will use
The parent of this node will be a Subscript, and the parent of that
node determines if the Subscript is a get, set, or delete operation.

## TypeChecker._check_invalid_sequence_index#try {lead}
Check if this instance's __getitem__, __setitem__, or __delitem__, as
appropriate to the statement, is implemented in a builtin sequence
type. This way we catch subclasses of sequence types but skip classes
that override __getitem__ and which may allow non-integer indices.

## TypeChecker._check_invalid_sequence_index#if:isinstance(subscript.value, nodes.ExtSlice) {lead}
For ExtSlice objects coming from visit_extslice, no further
inference is necessary, since if we got this far the ExtSlice
is an error.

## TypeChecker._check_invalid_sequence_index#if:isinstance(index_type, nodes.Const) {lead}
Constants must be of type int

## TypeChecker._check_invalid_sequence_index#if:isinstance(index_type, nodes.Const)/elif:isinstance(index_type, astroid.Instance) {lead}
Instance values must be int, slice, or have an __index__ method

## TypeChecker._check_invalid_sequence_index#if:isinstance(index_type, nodes.Const)/elif:isinstance(index_type, nodes.Slice)/return {lead}
A slice can be present
here after inferring the index node, which could
be a `slice(...)` call for instance.

## TypeChecker._check_invalid_sequence_index#call:self.add_message {lead}
Anything else is an error

## TypeChecker._check_not_callable {doc}
Checks to see if the not-callable message should be emitted.

        Only functions, generators and objects defining __call__ are "callable"
        We ignore instances of descriptors since astroid cannot properly handle them yet
        

## TypeChecker._check_not_callable#if:not inferred_call or inferred_call.callable() {lead}
Handle uninferable calls

## TypeChecker._check_not_callable#if:not has_known_bases(inferred_call) {lead}
Don't emit if we can't make sure this object is callable.

## TypeChecker._check_not_callable#if:inferred_call.parent and isinstance(inferred_call.scope(), nodes.ClassDef)/if:"__get__" in inferred_call.locals {lead}
Ignore descriptor instances

## TypeChecker._check_not_callable#if:inferred_call.parent and isinstance(inferred_call.scope(), nodes.ClassDef)/if:inferred_call.qname() == "typing.NamedTuple" {lead}
NamedTuple instances are callable

## TypeChecker.visit_extslice#return {lead}
Check extended slice objects as if they were used as a sequence
index to check if the object being sliced can support them

## TypeChecker._check_invalid_slice_index#assign:invalid_slices_nodes {lead}
Check the type of each part of the slice

## TypeChecker._check_invalid_slice_index#for:index in (node.lower, node.upper, node.step)/if:isinstance(index_type, nodes.Const) {lead}
Constants must be of type int or None

## TypeChecker._check_invalid_slice_index#for:index in (node.lower, node.upper, node.step)/if:isinstance(index_type, nodes.Const)/elif:isinstance(index_type, astroid.Instance) {lead}
Instance values must be of type int, None or an object
with __index__

## TypeChecker._check_invalid_slice_index#assign:parent {lead}
Anything else is an error, unless the object that is indexed
is a custom object, which knows how to handle this kind of slices

## TypeChecker._check_invalid_slice_index#if:isinstance(parent, nodes.Subscript)/if:inferred is None or inferred is astroid.Uninferable/return {lead}
Don't know what this is

## TypeChecker._check_invalid_slice_index#if:isinstance(parent, nodes.Subscript)/if:not isinstance(inferred, known_objects)/return {lead}
Might be an instance that knows how to handle this slice object

## TypeChecker.visit_with#for:ctx_mgr, _ in node.items/if:isinstance(inferred, astroid.bases.Generator)/if:decorated_with( inferred.parent, self.linter.config.contextmanager_decorators ) {lead}
Check if we are dealing with a function decorated
with contextlib.contextmanager.

## TypeChecker.visit_with#for:ctx_mgr, _ in node.items/if:isinstance(inferred, astroid.bases.Generator)/if:decorated_with( inferred.parent, self.linter.config.contextmanager_decorators ) {post}
If the parent of the generator is not the context manager itself,
that means that it could have been returned from another
function which was the real context manager.
The following approach is more of a hack rather than a real
solution: walk all the inferred statements for the
given *ctx_mgr* and if you find one function scope
which is decorated, consider it to be the real
manager and give up, otherwise emit not-context-manager.
See the test file for not_context_manager for a couple
of self explaining tests.

## TypeChecker.visit_with#for:ctx_mgr, _ in node.items/if:isinstance(inferred, astroid.bases.Generator)/assign:context_path_names {lead}
Retrieve node from all previously visited nodes in the
inference history

## TypeChecker.visit_with#for:ctx_mgr, _ in node.items/if:isinstance(inferred, astroid.bases.Generator)/else/try/except:astroid.NotFoundError/if:isinstance(inferred, astroid.Instance)/if:not has_known_bases(inferred) {lead}
If we do not know the bases of this class,
just skip it.

## TypeChecker.visit_with#for:ctx_mgr, _ in node.items/if:isinstance(inferred, astroid.bases.Generator)/else/try/except:astroid.NotFoundError/if:isinstance(inferred, astroid.Instance)/if:"not-context-manager" in self.linter.config.ignored_checks_for_mixins {lead}
Just ignore mixin classes.

## TypeChecker.visit_unaryop {doc}
Detect TypeErrors for unary operands.

## TypeChecker.visit_unaryop#for:error in node.type_errors()/call:self.add_message {lead}
Let the error customize its output.

## TypeChecker._detect_unsupported_alternative_union_syntax {doc}
Detect if unsupported alternative Union syntax (PEP 604) was used.

## TypeChecker._detect_unsupported_alternative_union_syntax#if:self._py310_plus {trail}
310+ supports the new syntax

## TypeChecker._detect_unsupported_alternative_union_syntax#if:isinstance( node.parent, TYPE_ANNOTATION_NODES_TYPES ) and not is_postponed_evaluation_enabled(node)/call:self._check_unsupported_alternative_union_syntax {lead}
Use in type annotations only allowed if
postponed evaluation is enabled.

## TypeChecker._detect_unsupported_alternative_union_syntax#if:isinstance( node.parent, ( nodes.Assign, nodes.Call, nodes.Keyword, nodes.Dict, nodes.Tuple, nodes.Set, nodes.List, nodes.BinOp, ), )/assign:allowed_nested_syntax {lead}
Check other contexts the syntax might appear, but are invalid.
Make sure to filter context if postponed evaluation is enabled
and parent is allowed node type.

## TypeChecker._check_unsupported_alternative_union_syntax {doc}
Check if left or right node is of type `type`.

## TypeChecker._visit_binop#decorator:only_required_for_messages {lead}
TODO: This check was disabled (by adding the leading underscore)
due to false positives several years ago - can we re-enable it?
https://github.com/PyCQA/pylint/issues/6359

## TypeChecker._visit_binop {doc}
Detect TypeErrors for binary arithmetic operands.

## TypeChecker._visit_augassign#decorator:only_required_for_messages {lead}
TODO: This check was disabled (by adding the leading underscore)
due to false positives several years ago - can we re-enable it?
https://github.com/PyCQA/pylint/issues/6359

## TypeChecker._visit_augassign {doc}
Detect TypeErrors for augmented binary arithmetic operands.

## TypeChecker._check_binop_errors#for:error in node.type_errors()/if:any( isinstance(obj, nodes.ClassDef) and not has_known_bases(obj) for obj in (error.left_type, error.right_type) ) {lead}
Let the error customize its output.

## TypeChecker.visit_subscript#if:isinstance(node.value, nodes.Dict)/assign:inferred {lead}
Assert dict key is hashable

## TypeChecker.visit_subscript#if:getattr(inferred, "decorators", None)/if:isinstance(first_decorator, nodes.ClassDef)/else/return {trail}
It would be better to handle function

## TypeChecker.visit_subscript#if:getattr(inferred, "decorators", None)/if:isinstance(first_decorator, nodes.ClassDef)/else/return {post}
decorators, but let's start slow.

## TypeChecker.visit_for#if:not isinstance(node.target, nodes.Tuple)/return {lead}
target is not a tuple

## TypeChecker.visit_for#if:not len(node.target.elts) == 2/return {lead}
target is not a tuple of two elements

## TypeChecker.visit_for#if:not isinstance(iterable, nodes.Name)/return {lead}
it's not a bare variable

## TypeChecker.visit_for#if:not isinstance(inferred, nodes.Dict)/return {lead}
the iterable is not a dict

## TypeChecker.visit_for#if:all(isinstance(i[0], nodes.Tuple) for i in inferred.items)/return {lead}
if all keys are tuples

## IterableChecker {doc}
Checks for non-iterables used in an iterable context.

    Contexts include:
    - for-statement
    - starargs in function call
    - `yield from`-statement
    - list, dict and set comprehensions
    - generator expressions
    Also checks for non-mappings in function call kwargs.
    
