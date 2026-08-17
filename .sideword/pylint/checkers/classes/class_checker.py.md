---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Classes checker for Python code.

## _CallSignature {lead}
Dealing with useless override detection, with regard
to parameters vs arguments

## _signature_from_call#for:keyword in call.keywords or []/if:arg is None and isinstance(value, nodes.Name)/call:starred_kws.append {lead}
Starred node and we are interested only in names,
otherwise some transformation might occur for the parameter.

## _signature_from_call#for:arg in call.args/if:isinstance(arg, nodes.Starred) and isinstance(arg.value, nodes.Name)/call:starred_args.append {lead}
Positional variadic and a name, otherwise some transformation
might have occurred.

## _definition_equivalent_to_call {doc}
Check if a definition signature is equivalent to a call.

## _definition_equivalent_to_call#return {lead}
No extra kwargs in call.

## _positional_parameters {lead}
Deal with parameters overriding in two methods.

## _DefaultMissing {doc}
Sentinel value for missing arg default, use _DEFAULT_MISSING.

## _has_different_parameters_default_value {doc}
Check if original and overridden methods arguments have different default values.

    Return True if one of the overridden arguments has a default
    value different from the default value of the original argument
    If one of the method doesn't have argument (.args is None)
    return False
    

## _has_different_parameters_default_value#for:param in chain(original.args, original.kwonlyargs)/try~2/if:original_default is _DEFAULT_MISSING/return {lead}
Only the original has a default.

## _has_different_parameters_default_value#for:param in chain(original.args, original.kwonlyargs)/try~2/except:astroid.exceptions.NoDefault/if:original_default is _DEFAULT_MISSING/continue {lead}
Both have a default, no difference

## _has_different_parameters_default_value#for:param in chain(original.args, original.kwonlyargs)/try~2/except:astroid.exceptions.NoDefault/return {lead}
Only the override has a default.

## _has_different_parameters_default_value#for:param in chain(original.args, original.kwonlyargs)/if:not isinstance(overridden_default, original_type)/return {lead}
Two args with same name but different types

## _has_different_parameters_default_value#for:param in chain(original.args, original.kwonlyargs)/if:is_same_fn is None/return {lead}
If the default value comparison is unhandled, assume the value is different

## _has_different_parameters_default_value#for:param in chain(original.args, original.kwonlyargs)/if:not is_same_fn(original_default, overridden_default)/return {lead}
Two args with same type but different values

## _has_different_parameters#for:original_param, overridden_param in zipped/assign:names {lead}
check for the arguments' name

## _has_different_keyword_only_parameters {doc}
Determine if the two methods have different keyword only parameters.

## _different_parameters {doc}
Determine if the two methods have different parameters.

    They are considered to have different parameters if:

       * they have different positional parameters, including different names

       * one of the methods is having variadics, while the other is not

       * they have different keyword only parameters.

    

## _different_parameters#assign:original_kwonlyargs {lead}
Copy kwonlyargs list so that we don't affect later function linting

## _different_parameters#if:overridden.args.vararg {lead}
Allow positional/keyword variadic in overridden to match against any
positional/keyword argument in original.
Keep any arguments that are found separately in overridden to satisfy
later tests

## _different_parameters#if:original.name in PYMETHODS/call:output_messages.clear {lead}
Ignore the difference for special methods. If the parameter
numbers are different, then that is going to be caught by
unexpected-special-method-signature.
If the names are different, it doesn't matter, since they can't
be used as keyword arguments anyway.

## _different_parameters#assign:kwarg_lost {lead}
Arguments will only violate LSP if there are variadics in the original
that are then removed from the overridden

## _has_data_descriptor#for:attribute in attributes/try/except:astroid.InferenceError/return {lead}
Can't infer, avoid emitting a false positive in this case.

## _called_in_methods {doc}
Check if the func was called in any of the given methods,
    belonging to the *klass*.

    Returns True if so, False otherwise.
    

## _is_attribute_property {doc}
Check if the given attribute *name* is a property in the given *klass*.

    It will look for `property` calls or for functions
    with the given name, decorated by `property` or `property`
    subclasses.
    Returns ``True`` if the name is a property in the given klass,
    ``False`` otherwise.
    

## MSGS#key:W0212/item:"Access to a protected member %s of a client class" {trail}
E0214

## ScopeAccessMap {doc}
Store the accessed variables per scope.

## ScopeAccessMap.set_accessed {doc}
Set the given node as accessed.

## ScopeAccessMap.set_accessed#if:frame is None/return {lead}
The node does not live in a class.

## ScopeAccessMap.accessed {doc}
Get the accessed variables for the given scope.

## ClassChecker {doc}
Checker for class nodes.

    Checks for :
    * methods without self as first argument
    * overridden methods signature
    * access only to existent members via self
    * attributes not defined in the __init__ method
    * unreachable code
    

## ClassChecker.name {lead}
configuration section name

## ClassChecker.msgs {lead}
messages

## ClassChecker.options {lead}
configuration options

## ClassChecker.options#item:( "exclude-protected", { "default": ( "_asdict", "_fields", "_replace", "_source", "_make", ), "type": "csv", "metavar": "<protected access exclusions>", "help": ( "List of member names, which should be excluded " "from the protected access warning." ), }, )/item:{ "default": ( "_asdict", "_fields", "_replace", "_source", "_make", ), "type": "csv", "metavar": "<protected access exclusions>", "help": ( "List of member names, which should be excluded " "from the protected access warning." ), }/key:default/item:"_asdict" {lead}
namedtuple public API.

## ClassChecker.visit_classdef {doc}
Init visit variable _accessed.

## ClassChecker._check_consistent_mro {doc}
Detect that a class has a consistent mro or duplicate bases.

## ClassChecker._check_consistent_mro#try/except:NotImplementedError/pass {lead}
Old style class, there's no mro so don't do anything.

## ClassChecker._check_proper_bases {doc}
Detect that a class inherits something which is not
        a class or a type.
        

## ClassChecker._check_typing_final {doc}
Detect that a class does not subclass a class decorated with `typing.final`.

## ClassChecker.leave_classdef {doc}
Checker for Class nodes.

        check that instance attributes are defined in __init__ and check
        access to existent members
        

## ClassChecker._check_unused_private_functions#for:function_def in node.nodes_of_class(nodes.FunctionDef)/if:isinstance(parent_scope, nodes.FunctionDef)/if:function_def.name in ( n.name for n in parent_scope.nodes_of_class(nodes.Name) ) {lead}
Handle nested functions

## ClassChecker._check_unused_private_functions#for:function_def in node.nodes_of_class(nodes.FunctionDef)/for:child in node.nodes_of_class((nodes.Name, nodes.Attribute))/if:isinstance(child, nodes.Name) and child.name == function_def.name {lead}
Check for cases where the functions are used as a variable instead of as a method call

## ClassChecker._check_unused_private_functions#for:function_def in node.nodes_of_class(nodes.FunctionDef)/for:child in node.nodes_of_class((nodes.Name, nodes.Attribute))/if:isinstance(child, nodes.Attribute)/if:child.attrname != function_def.name or child.scope() == function_def {lead}
Ignore recursive calls

## ClassChecker._check_unused_private_functions#for:function_def in node.nodes_of_class(nodes.FunctionDef)/for:child in node.nodes_of_class((nodes.Name, nodes.Attribute))/if:isinstance(child, nodes.Attribute)/if:isinstance(child.expr, nodes.Name) and child.expr.name in { "self", "cls", node.name, } {lead}
Check self.__attrname, cls.__attrname, node_name.__attrname

## ClassChecker._check_unused_private_functions#for:function_def in node.nodes_of_class(nodes.FunctionDef)/for:child in node.nodes_of_class((nodes.Name, nodes.Attribute))/if:isinstance(child, nodes.Attribute)/if:isinstance(child.expr, nodes.Call) {lead}
Check type(self).__attrname

## ClassChecker._check_unused_private_functions#for:function_def in node.nodes_of_class(nodes.FunctionDef)/for:child in node.nodes_of_class((nodes.Name, nodes.Attribute))/else/while:curr != node {lead}
Generate proper names for nested functions

## ClassChecker._check_unused_private_variables {doc}
Check if private variables are never used within a class.

## ClassChecker._check_unused_private_variables#for:assign_name in node.nodes_of_class(nodes.AssignName)/if:isinstance(assign_name.parent, nodes.Arguments)/continue {trail}
Ignore function arguments

## ClassChecker._check_unused_private_attributes#for:assign_attr in node.nodes_of_class(nodes.AssignAttr)/assign:acceptable_obj_names {lead}
Logic for checking false positive when using __new__,
Get the returned object names of the __new__ magic function
Then check if the attribute was consumed in other instance methods

## ClassChecker._check_unused_private_attributes#for:assign_attr in node.nodes_of_class(nodes.AssignAttr)/for:attribute in node.nodes_of_class(nodes.Attribute)/if:assign_attr.expr.name in { "cls", node.name, } and attribute.expr.name in {"cls", "self", node.name}/break {lead}
If assigned to cls or class name, can be accessed by cls/self/class name

## ClassChecker._check_unused_private_attributes#for:assign_attr in node.nodes_of_class(nodes.AssignAttr)/for:attribute in node.nodes_of_class(nodes.Attribute)/if:assign_attr.expr.name in acceptable_obj_names and attribute.expr.name == "self"/break {lead}
If assigned to self.attrib, can only be accessed by self
Or if __new__ was used, the returned object names are acceptable

## ClassChecker._check_unused_private_attributes#for:assign_attr in node.nodes_of_class(nodes.AssignAttr)/for:attribute in node.nodes_of_class(nodes.Attribute)/if:assign_attr.expr.name == attribute.expr.name == node.name/break {lead}
Recognise attributes which are accessed via the class name

## ClassChecker._check_attribute_defined_outside_init#if:"attribute-defined-outside-init" in self.linter.config.ignored_checks_for_mixins and self._mixin_class_rgx.match(cnode.name) {lead}
check access to existent members on non metaclass classes

## ClassChecker._check_attribute_defined_outside_init#if:"attribute-defined-outside-init" in self.linter.config.ignored_checks_for_mixins and self._mixin_class_rgx.match(cnode.name)/return {lead}
We are in a mixin class. No need to try to figure out if
something is missing, since it is most likely that it will
miss.

## ClassChecker._check_attribute_defined_outside_init#if:not self.linter.is_message_enabled("attribute-defined-outside-init") {lead}
checks attributes are defined in an allowed method such as __init__

## ClassChecker._check_attribute_defined_outside_init#for:attr, nodes_lst in cnode.instance_attrs.items()/if:attr == "__dict__" {lead}
Exclude `__dict__` as it is already defined.

## ClassChecker._check_attribute_defined_outside_init#for:attr, nodes_lst in cnode.instance_attrs.items()/assign:nodes_lst {lead}
Skip nodes which are not in the current module and it may screw up
the output, while it's not worth it

## ClassChecker._check_attribute_defined_outside_init#for:attr, nodes_lst in cnode.instance_attrs.items()/if:not nodes_lst/continue {trail}
error detected by typechecking

## ClassChecker._check_attribute_defined_outside_init#for:attr, nodes_lst in cnode.instance_attrs.items()/assign:frames {lead}
Check if any method attr is defined in is a defining method
or if we have the attribute defined in a setter.

## ClassChecker._check_attribute_defined_outside_init#for:attr, nodes_lst in cnode.instance_attrs.items()/for:parent in cnode.instance_attr_ancestors(attr) {lead}
check attribute is defined in a parent's __init__

## ClassChecker._check_attribute_defined_outside_init#for:attr, nodes_lst in cnode.instance_attrs.items()/for:parent in cnode.instance_attr_ancestors(attr)/for:node in parent.instance_attrs[attr] {lead}
check if any parent method attr is defined in is a defining method

## ClassChecker._check_attribute_defined_outside_init#for:attr, nodes_lst in cnode.instance_attrs.items()/for:parent in cnode.instance_attr_ancestors(attr)/if:attr_defined/break {lead}
we're done :)

## ClassChecker._check_attribute_defined_outside_init#for:attr, nodes_lst in cnode.instance_attrs.items()/for:parent in cnode.instance_attr_ancestors(attr)/else/try {lead}
check attribute is defined as a class attribute

## ClassChecker._check_attribute_defined_outside_init#for:attr, nodes_lst in cnode.instance_attrs.items()/for:parent in cnode.instance_attr_ancestors(attr)/else/try/except:astroid.NotFoundError/for:node in nodes_lst/if:node.frame(future=True).name not in defining_methods/if:_called_in_methods( node.frame(future=True), cnode, defining_methods ) {lead}
If the attribute was set by a call in any
of the defining methods, then don't emit
the warning.

## ClassChecker.visit_functiondef {doc}
Check method arguments, overriding.

## ClassChecker.visit_functiondef#if:not node.is_method() {lead}
ignore actual functions

## ClassChecker.visit_functiondef#assign:klass {lead}
'is_method()' is called and makes sure that this is a 'nodes.ClassDef'

## ClassChecker.visit_functiondef#call:self._check_first_arg_for_type {lead}
check first argument is self if this is actually a method

## ClassChecker.visit_functiondef#for:overridden in klass.local_attr_ancestors(node.name) {lead}
check signature if the method overloads inherited method

## ClassChecker.visit_functiondef#for:overridden in klass.local_attr_ancestors(node.name)/try {lead}
get astroid for the searched method

## ClassChecker.visit_functiondef#for:overridden in klass.local_attr_ancestors(node.name)/try/except:KeyError/continue {lead}
we have found the method but it's not in the local
dictionary.
This may happen with astroid build from living objects

## ClassChecker.visit_functiondef#if:node.decorators/for:decorator in node.decorators.nodes/if:isinstance(decorator, nodes.Attribute) and decorator.attrname in { "getter", "setter", "deleter", }/return {lead}
attribute affectation will call this method, not hiding it

## ClassChecker.visit_functiondef#if:node.decorators/for:decorator in node.decorators.nodes/if:isinstance(decorator, nodes.Name)/if:decorator.name == "property"/return {lead}
attribute affectation will either call a setter or raise
an attribute error, anyway not hiding the function

## ClassChecker.visit_functiondef#if:node.decorators/for:decorator in node.decorators.nodes/assign:inferred {lead}
Infer the decorator and see if it returns something useful

## ClassChecker.visit_functiondef#if:node.decorators/for:decorator in node.decorators.nodes/if:isinstance(inferred, nodes.FunctionDef)/try {lead}
Okay, it's a decorator, let's see what it can infer.

## ClassChecker.visit_functiondef#try {lead}
check if the method is hidden by an attribute

## ClassChecker.visit_functiondef#try/for:ancestor in klass.ancestors() {lead}
If a subclass defined the method then it's not our fault.

## ClassChecker._check_useless_super_delegation {doc}
Check if the given function node is an useless method override.

        We consider it *useless* if it uses the super() builtin, but having
        nothing additional whatsoever than not implementing the method at all.
        If the method uses super() to delegate an operation to the rest of the MRO,
        and if the method called is the same as the current one, the arguments
        passed to super() are the same as the parameters that were passed to
        this method, then the method could be removed altogether, by letting
        other implementation to take precedence.
        

## ClassChecker._check_useless_super_delegation#if:not function.is_method() or function.decorators/return {lead}
With decorators is a change of use

## ClassChecker._check_useless_super_delegation#if:len(body) != 1/return {lead}
Multiple statements, which means this overridden method
could do multiple things we are not aware of.

## ClassChecker._check_useless_super_delegation#if:not isinstance(statement, (nodes.Expr, nodes.Return))/return {lead}
Doing something else than what we are interested into.

## ClassChecker._check_useless_super_delegation#if:not isinstance(call, nodes.Call) or not isinstance(call.func, nodes.Attribute)/return {lead}
Not a super() attribute access.

## ClassChecker._check_useless_super_delegation#try {lead}
Should be a super call.

## ClassChecker._check_useless_super_delegation#if:call.func.attrname != function.name {lead}
The name should be the same.

## ClassChecker._check_useless_super_delegation#assign:current_scope {lead}
Should be a super call with the MRO pointer being the
current class and the type being the current instance.

## ClassChecker._check_useless_super_delegation#assign:klass {lead}
Check values of default args

## ClassChecker._check_useless_super_delegation#for:overridden in klass.local_attr_ancestors(function.name)/try {lead}
get astroid for the searched method

## ClassChecker._check_useless_super_delegation#for:overridden in klass.local_attr_ancestors(function.name)/try/except:KeyError/continue {lead}
we have found the method but it's not in the local
dictionary.
This may happen with astroid build from living objects

## ClassChecker._check_useless_super_delegation#for:overridden in klass.local_attr_ancestors(function.name)/if:not isinstance(meth_node, nodes.FunctionDef) or _has_different_parameters_default_value( meth_node.args, function.args )/return {lead}
If the method have an ancestor which is not a
function then it is legitimate to redefine it

## ClassChecker._check_useless_super_delegation#assign:params {lead}
Detect if the parameters are the same as the call's arguments.

## ClassChecker._check_useless_super_delegation#if:meth_node is not None/if:function.returns is not None and meth_node.returns is not None and meth_node.returns.as_string() != function.returns.as_string()/return {lead}
Override adds typing information to the return type

## ClassChecker._check_slots#for:slots in node.igetattr("__slots__")/if:slots is astroid.Uninferable {lead}
check if __slots__ is a valid type

## ClassChecker._check_slots#for:slots in node.igetattr("__slots__")/if:isinstance(slots, nodes.Const)/call:self.add_message {lead}
a string, ignore the following checks

## ClassChecker._check_slots#for:slots in node.igetattr("__slots__")/if:not hasattr(slots, "itered")/continue {lead}
we can't obtain the values, maybe a .deque?

## ClassChecker._check_redefined_slots {doc}
Check if `node` redefines a slot which is defined in an ancestor class.

## ClassChecker._check_redefined_slots#assign:ancestors_slots_names {lead}
Slots of all parent classes

## ClassChecker._check_redefined_slots#assign:redefined_slots {lead}
Slots which are common to `node` and its parent classes

## ClassChecker._check_slots_elt#for:inferred in elt.infer()/assign:class_variable {lead}
Check if we have a conflict with a class variable.

## ClassChecker._check_slots_elt#for:inferred in elt.infer()/if:class_variable/if:len(class_variable) == 1 {lead}
Skip annotated assignments which don't conflict at all with slots.

## ClassChecker.leave_functiondef {doc}
On method node, check if this method couldn't be a function.

        ignore class, static and abstract methods, initializer,
        methods overridden from a parent class.
        

## ClassChecker.visit_attribute {doc}
Check if the getattr is an access to a class member
        if so, register it.

        Also check for access to protected
        class member from outside its class (but ignore __special__
        methods)
        

## ClassChecker.visit_attribute#if:self._uses_mandatory_method_param(node) {lead}
Check self

## ClassChecker._check_super_without_brackets {doc}
Check if there is a function call on a super call without brackets.

## ClassChecker._check_super_without_brackets#assign:frame {lead}
Check if attribute call is in frame definition in class definition

## ClassChecker._check_invalid_class_object#if:isinstance(inferred, nodes.ClassDef) or inferred is astroid.Uninferable or inferred is None/return {lead}
If is uninferable, we allow it to prevent false positives

## ClassChecker._check_in_slots {doc}
Check that the given AssignAttr node
        is defined in the class slots.
        

## ClassChecker._check_in_slots#if:any( base.locals.get("__setattr__") for base in klass.mro() if base.qname() != "builtins.object" ) {lead}
If `__setattr__` is defined on the class, then we can't reason about
what will happen when assigning to an attribute.

## ClassChecker._check_in_slots#if:any(base.qname() == "typing.Generic" for base in klass.mro()) {lead}
If 'typing.Generic' is a base of bases of klass, the cached version
of 'slots()' might have been evaluated incorrectly, thus deleted cache entry.

## ClassChecker._check_in_slots#if:any( "__slots__" not in ancestor.locals and ancestor.name != "object" for ancestor in klass.ancestors() ) {lead}
If any ancestor doesn't use slots, the slots
defined for this class are superfluous.

## ClassChecker._check_in_slots#if:not any(slot.value == node.attrname for slot in slots)/if:not any(slot.value == "__dict__" for slot in slots) {lead}
If we have a '__dict__' in slots, then
assigning any name is valid.

## ClassChecker._check_in_slots#if:not any(slot.value == node.attrname for slot in slots)/if:not any(slot.value == "__dict__" for slot in slots)/if:_is_attribute_property(node.attrname, klass)/return {lead}
Properties circumvent the slots mechanism,
so we should not emit a warning for them.

## ClassChecker._check_in_slots#if:not any(slot.value == node.attrname for slot in slots)/if:not any(slot.value == "__dict__" for slot in slots)/if:node.attrname in klass.locals/if:_has_data_descriptor(klass, node.attrname)/return {lead}
Descriptors circumvent the slots mechanism as well.

## ClassChecker._check_classmethod_declaration {doc}
Checks for uses of classmethod() or staticmethod().

        When a @classmethod or @staticmethod decorator should be used instead.
        A message will be emitted only if the assignment is at a class scope
        and only if the classmethod's argument belongs to the class where it
        is defined.
        `node` is an assign node.
        

## ClassChecker._check_classmethod_declaration#assign:func {lead}
check the function called is "classmethod" or "staticmethod"

## ClassChecker._check_classmethod_declaration#assign:parent_class {lead}
assignment must be at a class scope

## ClassChecker._check_classmethod_declaration#assign:classmeth_arg {lead}
Check if the arg passed to classmethod is a class member

## ClassChecker._check_protected_attribute_access {doc}
Given an attribute access node (set or get), check if attribute
        access is legitimate.

        Call _check_first_attr with node before calling
        this method. Valid cases are:
        * self._attr in a method or cls._attr in a classmethod. Checked by
        _check_first_attr.
        * Klass._attr inside "Klass" class.
        * Klass2._attr inside "Klass" class when Klass2 is a base class of
            Klass.
        

## ClassChecker._check_protected_attribute_access#if:is_attr_protected(attrname) and attrname not in self.linter.config.exclude_protected/assign:callee {lead}
In classes, check we are not getting a parent method
through the class object or through super

## ClassChecker._check_protected_attribute_access#if:is_attr_protected(attrname) and attrname not in self.linter.config.exclude_protected/if:utils.is_node_in_type_annotation_context(node) {lead}
Typing annotations in function definitions can include protected members

## ClassChecker._check_protected_attribute_access#if:is_attr_protected(attrname) and attrname not in self.linter.config.exclude_protected/if:klass is None {lead}
We are not in a class, no remaining valid case

## ClassChecker._check_protected_attribute_access#if:is_attr_protected(attrname) and attrname not in self.linter.config.exclude_protected/if:isinstance(node.expr, nodes.Call) and isinstance(node.expr.func, nodes.Name) and node.expr.func.name == "super" {lead}
If the expression begins with a call to super, that's ok.

## ClassChecker._check_protected_attribute_access#if:is_attr_protected(attrname) and attrname not in self.linter.config.exclude_protected/if:self._is_type_self_call(node.expr) {lead}
If the expression begins with a call to type(self), that's ok.

## ClassChecker._check_protected_attribute_access#if:is_attr_protected(attrname) and attrname not in self.linter.config.exclude_protected/assign:inside_klass {lead}
Check if we are inside the scope of a class or nested inner class

## ClassChecker._check_protected_attribute_access#if:is_attr_protected(attrname) and attrname not in self.linter.config.exclude_protected/for:callee in parents_callee/assign:outer_klass {lead}
Move up one level within the nested classes

## ClassChecker._check_protected_attribute_access#if:is_attr_protected(attrname) and attrname not in self.linter.config.exclude_protected/if:not (inside_klass or callee in klass.basenames) {lead}
We are in a class, one remaining valid cases, Klass._attr inside
Klass

## ClassChecker._check_protected_attribute_access#if:is_attr_protected(attrname) and attrname not in self.linter.config.exclude_protected/if:not (inside_klass or callee in klass.basenames)/assign:stmt {lead}
Detect property assignments in the body of the class.
This is acceptable:

class A:
    b = property(lambda: self._b)

## ClassChecker._is_called_inside_special_method {doc}
Returns true if the node is located inside a special (aka dunder) method.

## ClassChecker._is_classmethod {doc}
Check if the given *func* node is a class method.

## ClassChecker._is_inferred_instance {doc}
Check if the inferred value of the given *expr* is an instance of *klass*.

## ClassChecker._is_class_attribute {doc}
Check if the given attribute *name* is a class or instance member of the given *klass*.

        Returns ``True`` if the name is a property in the given klass,
        ``False`` otherwise.
        

## ClassChecker._check_accessed_members {doc}
Check that accessed members are defined.

## ClassChecker._check_accessed_members#for:attr, nodes_lst in accessed.items()/try~1/call:node.local_attr {lead}
is it a class attribute ?

## ClassChecker._check_accessed_members#for:attr, nodes_lst in accessed.items()/try~1/continue {lead}
yes, stop here

## ClassChecker._check_accessed_members#for:attr, nodes_lst in accessed.items()/try~2 {lead}
is it an instance attribute of a parent class ?

## ClassChecker._check_accessed_members#for:attr, nodes_lst in accessed.items()/try~2/continue {lead}
yes, stop here

## ClassChecker._check_accessed_members#for:attr, nodes_lst in accessed.items()/try~3 {lead}
is it an instance attribute ?

## ClassChecker._check_accessed_members#for:attr, nodes_lst in accessed.items()/try~3/else/assign:defstmts~1 {lead}
filter out augment assignment nodes

## ClassChecker._check_accessed_members#for:attr, nodes_lst in accessed.items()/try~3/else/if:not defstmts/continue {lead}
only augment assignment for this node, no-member should be
triggered by the typecheck checker

## ClassChecker._check_accessed_members#for:attr, nodes_lst in accessed.items()/try~3/else/assign:scope {lead}
filter defstmts to only pick the first one when there are
several assignments in the same scope

## ClassChecker._check_accessed_members#for:attr, nodes_lst in accessed.items()/try~3/else/if:len(defstmts) == 1 {lead}
if there are still more than one, don't attempt to be smarter
than we can be

## ClassChecker._check_accessed_members#for:attr, nodes_lst in accessed.items()/try~3/else/if:len(defstmts) == 1/assign:frame {lead}
check that if the node is accessed in the same method as
it's defined, it's accessed after the initial assignment

## ClassChecker._check_first_arg_for_type {doc}
Check the name of first argument, expect:.

        * 'self' for a regular method
        * 'cls' for a class method or a metaclass regular method (actually
          valid-classmethod-first-arg value)
        * 'mcs' for a metaclass class method (actually
          valid-metaclass-classmethod-first-arg)
        * not one of the above for a static method
        

## ClassChecker._check_first_arg_for_type#if:node.args.args is None {lead}
don't care about functions with unknown argument (builtins)

## ClassChecker._check_first_arg_for_type#if:node.type == "staticmethod" {lead}
static method

## ClassChecker._check_first_arg_for_type#if:node.type == "staticmethod"/elif:not node.args.args and not node.args.posonlyargs {lead}
class / regular method with no args

## ClassChecker._check_first_arg_for_type#if:node.type == "staticmethod"/elif:metaclass {lead}
metaclass

## ClassChecker._check_first_arg_for_type#if:node.type == "staticmethod"/elif:metaclass/if:node.type == "classmethod" {lead}
metaclass __new__ or classmethod

## ClassChecker._check_first_arg_for_type#if:node.type == "staticmethod"/elif:metaclass/if:node.type == "classmethod"/else {lead}
metaclass regular method

## ClassChecker._check_first_arg_for_type#if:node.type == "staticmethod"/elif:node.type == "classmethod" or node.name == "__class_getitem__" {lead}
regular class with class method

## ClassChecker._check_first_arg_for_type#if:node.type == "staticmethod"/elif:first != "self" {lead}
regular class with regular method without self as argument

## ClassChecker._check_bases_classes {doc}
Check that the given class node implements abstract methods from
        base classes.
        

## ClassChecker._check_bases_classes#if:class_is_abstract(node) {lead}
check if this class abstract

## ClassChecker._check_bases_classes#for:name, method in methods/if:name in node.locals {lead}
owner is not this class, it must be a parent class
check that the ancestor's method is not abstract

## ClassChecker._check_bases_classes#for:name, method in methods/if:name in node.locals/continue {lead}
it is redefined as an attribute or with a descriptor

## ClassChecker._check_init {doc}
Check that the __init__ method call super or ancestors'__init__
        method (unless it is used for type hinting with `typing.overload`).
        

## ClassChecker._check_init#for:stmt in node.nodes_of_class(nodes.Call)/if:isinstance(expr.expr, nodes.Call) and isinstance(expr.expr.func, nodes.Name) and expr.expr.func.name == "super" {lead}
skip the test if using super

## ClassChecker._check_init#for:stmt in node.nodes_of_class(nodes.Call)/try/for:klass in expr.expr.infer()/if:klass is astroid.Uninferable {post}
The inferred klass can be super(), which was
assigned to a variable and the `__init__`
was called later.

base = super()
base.__init__(...)

## ClassChecker._check_init#for:stmt in node.nodes_of_class(nodes.Call)/try/for:klass in expr.expr.infer()/try/call:parents_with_called_inits.add {lead}
Record that the class' init has been called

## ClassChecker._check_init#for:klass, method in not_called_yet.items()/if:node_frame_class(method) in parents_with_called_inits {lead}
Check if the init of the class that defines this init has already
been called.

## ClassChecker._check_init#for:klass, method in not_called_yet.items()/if:klass.qname() in utils.TYPING_PROTOCOLS {lead}
Return if klass is protocol

## ClassChecker._check_init#for:klass, method in not_called_yet.items()/for:base in klass.bases {lead}
Return if any of the klass' first-order bases is protocol

## ClassChecker._check_signature {doc}
Check that the signature of the two given methods match.

## ClassChecker._check_signature#if:method1.args.args is None or refmethod.args.args is None {lead}
Don't care about functions with unknown argument (builtins).

## ClassChecker._check_signature#if:is_attr_private(method1.name) {lead}
Ignore private to class methods.

## ClassChecker._check_signature#if:is_property_setter(method1) {lead}
Ignore setters, they have an implicit extra argument,
which shouldn't be taken in consideration.

## ClassChecker._uses_mandatory_method_param {doc}
Check that attribute lookup name use first attribute variable name.

        Name is `self` for method, `cls` for classmethod and `mcs` for metaclass.
        

## ClassChecker._is_mandatory_method_param {doc}
Check if nodes.Name corresponds to first attribute variable name.

        Name is `self` for method, `cls` for classmethod and `mcs` for metaclass.
        Static methods return False.
        

## ClassChecker._is_mandatory_method_param#if:self._first_attrs/else/assign:closest_func {lead}
It's possible the function was already unregistered.

## _ancestors_to_call {doc}
Return a dictionary where keys are the list of base classes providing
    the queried method, and so that should/may be called from the method node.
    
