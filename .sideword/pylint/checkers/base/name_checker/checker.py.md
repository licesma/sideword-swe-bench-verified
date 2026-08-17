---
style: sphinx
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Basic checker for Python code.

## DEFAULT_PATTERNS {lead}
Default patterns for name types that do not have styles

## _get_properties {doc}
Returns a tuple of property classes and names.

    Property classes are fully qualified, such as 'abc.abstractproperty' and
    property names are the actual names, such as 'abstract_property'.
    

## _get_properties#assign:property_names {trail}
Not returning 'property', it has its own check.

## _redefines_import {doc}
Detect that the given node (AssignName) is inside an
    exception handler and redefines an import from the tryexcept body.

    Returns True if the node redefines an import, False otherwise.
    

## _determine_function_name_type {doc}
Determine the name type whose regex the function's name should match.

    :param node: A function node.
    :param config: Configuration from which to pull additional property classes.
    :type config: :class:`optparse.Values`

    :returns: One of ('function', 'method', 'attr')
    :rtype: str
    

## _determine_function_name_type#if:is_property_setter(node) or is_property_deleter(node)/return {lead}
If the function is decorated using the prop_method.{setter,getter}
form, treat it like an attribute as well.

## _determine_function_name_type#for:decorator in decorators/if:isinstance(decorator, nodes.Name) or ( isinstance(decorator, nodes.Attribute) and decorator.attrname in property_names ) {lead}
If the function is a property (decorated with @property
or @abc.abstractproperty), the name type is 'attr'.

## EXEMPT_NAME_CATEGORIES {lead}
Name categories that are always consistent with all naming conventions.

## NameChecker.visit_functiondef#assign:confidence {lead}
Do not emit any warnings if the method is just an implementation
of a base class method.

## NameChecker.visit_functiondef#assign:args {lead}
Check argument names

## NameChecker.visit_assignname {doc}
Check module level assigned names.

## NameChecker.visit_assignname#if:isinstance(assign_type, nodes.Comprehension) {lead}
Check names defined in comprehensions

## NameChecker.visit_assignname#if:isinstance(assign_type, nodes.Comprehension)/elif:isinstance(frame, nodes.Module) {lead}
Check names defined in module scope

## NameChecker.visit_assignname#if:isinstance(assign_type, nodes.Comprehension)/elif:isinstance(frame, nodes.Module)/if:isinstance(assign_type, nodes.Assign) {lead}
Check names defined in Assign nodes

## NameChecker.visit_assignname#if:isinstance(assign_type, nodes.Comprehension)/elif:isinstance(frame, nodes.Module)/if:isinstance(assign_type, nodes.Assign)/if:isinstance(node.parent, nodes.Assign) and self._assigns_typevar( assign_type.value ) {lead}
Check TypeVar's assigned alone or in tuple assignment

## NameChecker.visit_assignname#if:isinstance(assign_type, nodes.Comprehension)/elif:isinstance(frame, nodes.Module)/if:isinstance(assign_type, nodes.Assign)/if:isinstance(node.parent, nodes.Assign) and self._assigns_typevar( assign_type.value )/elif:isinstance(node.parent, nodes.Tuple) and isinstance(assign_type.value, nodes.Tuple) and node.parent.elts.index(node) < len(assign_type.value.elts) and self._assigns_typevar( assign_type.value.elts[node.parent.elts.index(node)] )/call:self._check_name {lead}
protect against unbalanced tuple unpacking

## NameChecker.visit_assignname#if:isinstance(assign_type, nodes.Comprehension)/elif:isinstance(frame, nodes.Module)/if:isinstance(assign_type, nodes.Assign)/if:isinstance(node.parent, nodes.Assign) and self._assigns_typevar( assign_type.value )/elif:isinstance(inferred_assign_type, nodes.ClassDef) {lead}
Check classes (TypeVar's are classes so they need to be excluded first)

## NameChecker.visit_assignname#if:isinstance(assign_type, nodes.Comprehension)/elif:isinstance(frame, nodes.Module)/if:isinstance(assign_type, nodes.Assign)/if:isinstance(node.parent, nodes.Assign) and self._assigns_typevar( assign_type.value )/elif:not _redefines_import(node) and isinstance( inferred_assign_type, nodes.Const ) {lead}
Don't emit if the name redefines an import in an ImportError except handler.

## NameChecker.visit_assignname#if:isinstance(assign_type, nodes.Comprehension)/elif:isinstance(frame, nodes.Module)/if:isinstance(assign_type, nodes.Assign)/elif:isinstance( assign_type, nodes.AnnAssign ) and utils.is_assign_name_annotated_with(node, "Final") {lead}
Check names defined in AnnAssign nodes

## NameChecker.visit_assignname#if:isinstance(assign_type, nodes.Comprehension)/elif:isinstance(frame, nodes.FunctionDef) {lead}
Check names defined in function scopes

## NameChecker.visit_assignname#if:isinstance(assign_type, nodes.Comprehension)/elif:isinstance(frame, nodes.FunctionDef)/if:node.name in frame and node.name not in frame.argnames() {lead}
global introduced variable aren't in the function locals

## NameChecker.visit_assignname#if:isinstance(assign_type, nodes.Comprehension)/elif:isinstance(frame, nodes.ClassDef) {lead}
Check names defined in class scopes

## NameChecker._recursive_check_names {doc}
Check names in a possibly recursive list <arg>.

## NameChecker._raise_name_warning#if:prevalent_group/assign:hint {lead}
This happens in the multi naming match case. The expected
prevalent group needs to be spelled out to make the message
correct.

## NameChecker._check_name {doc}
Check for a name using the type's regexp.

## NameChecker._check_name#if:node_type == "typevar" {lead}
Check TypeVar names for variance suffixes

## NameChecker._assigns_typevar {doc}
Check if a node is assigning a TypeVar.

## NameChecker._check_typevar {doc}
Check for TypeVar lint violations.
