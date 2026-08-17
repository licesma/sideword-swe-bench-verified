---
style: plain
---

## <module> {doc}
The Python domain.

## py_sig_re {lead}
REs for Python signatures

## parse_reftarget {doc}
Parse a type string and return (reftype, reftarget, title, refspecific flag)

## parse_reftarget#if:reftarget == 'None' or reftarget.startswith('typing.')/assign:reftype {lead}
typing module provides non-class types.  Obj reference is good to refer them.

## type_to_xref {doc}
Convert a type string to a cross reference node.

## type_to_xref#if:env.config.python_use_unqualified_type_names/assign:shortname {lead}
Note: It would be better to use qualname to describe the object to support support
nested classes.  But python domain can't access the real python object because this
module should work not-dynamically.

## _parse_annotation {doc}
Parse type annotation.

## _parse_annotation.unparse#if:isinstance(node, ast.Constant)/if:isinstance(node.value, str)/else/return {lead}
handles None, which is further handled by type_to_xref later
and fallback for other types that should be converted

## _parse_annotation.unparse#if:isinstance(node, ast.List)/if:node.elts/for:elem in node.elts {lead}
check if there are elements in node.elts to only pop the
last element of result if the for-loop was run at least
once

## _parse_annotation.unparse#if:isinstance(node, ast.Subscript)/if:result[0] in ('Literal', 'typing.Literal') {lead}
Wrap the Text nodes inside brackets by literal node if the subscript is a Literal

## _parse_annotation.unparse#raise:SyntaxError {trail}
unsupported syntax

## _parse_annotation._unparse_pep_604_annotation#if:isinstance(subscript, ast.Index)/assign:subscript {lead}
py38 only

## _parse_annotation._unparse_pep_604_annotation#if:isinstance(subscript, ast.Tuple)/else/call:flattened.extend {lead}
e.g. a Union[] inside an Optional[]

## _parse_arglist {doc}
Parse a list of arguments using AST parser

## _parse_arglist#for:param in sig.parameters.values()/if:param.kind != param.POSITIONAL_ONLY and last_kind == param.POSITIONAL_ONLY/assign:params {lead}
PEP-570: Separator for Positional Only Parameter: /

## _parse_arglist#for:param in sig.parameters.values()/if:param.kind == param.KEYWORD_ONLY and last_kind in (param.POSITIONAL_OR_KEYWORD, param.POSITIONAL_ONLY, None)/assign:params {lead}
PEP-3102: Separator for Keyword Only Parameter: *

## _parse_arglist#if:last_kind == Parameter.POSITIONAL_ONLY/assign:params {lead}
PEP-570: Separator for Positional Only Parameter: /

## _pseudo_parse_arglist {doc}
"Parse" a list of arguments separated by commas.

    Arguments can have "optional" annotations given by enclosing them in
    brackets.  Currently, this will split at any comma, even if it's inside a
    string literal (e.g. default argument value).
    

## _pseudo_parse_arglist#try/except:IndexError/assign:paramlist~1 {lead}
if there are too few or too many elements on the stack, just give up
and treat the whole argument list as one argument, discarding the
already partially populated paramlist node

## PyXrefMixin {lead}
This override allows our inline type specifiers to behave like :class: link
when it comes to handling "." and "~" prefixes.

## PyXrefMixin.make_xref#assign:result {lead}
we use inliner=None to make sure we get the old behaviour with a single
pending_xref node

## PyObject {doc}

    Description of a general Python object.

    :cvar allow_nesting: Class is an object that allows for nested namespaces
    :vartype allow_nesting: bool
    

## PyObject.get_signature_prefix {doc}
May return a prefix to put before the object name in the
        signature.
        

## PyObject.needs_arglist {doc}
May return true if an empty argument list is to be generated even if
        the document contains none.
        

## PyObject.handle_signature {doc}
Transform a Python signature into RST nodes.

        Return (fully qualified name of the thing, classname if any).

        If inside a class, the current class name is handled intelligently:
        * it is stripped from the displayed name if present
        * it is added to the full name (return value) if not present
        

## PyObject.handle_signature#assign:modname {lead}
determine module and class name (if applicable), as well as full name

## PyObject.handle_signature#if:classname/if:prefix and (prefix == classname or prefix.startswith(classname + "."))/assign:prefix {lead}
class name is given again in the signature

## PyObject.handle_signature#if:classname/if:prefix and (prefix == classname or prefix.startswith(classname + "."))/elif:prefix/assign:fullname {lead}
class name is given in the signature, but different
(shouldn't happen)

## PyObject.handle_signature#if:classname/if:prefix and (prefix == classname or prefix.startswith(classname + "."))/else/assign:fullname {lead}
class name is not given in the signature

## PyObject.handle_signature#if:arglist/try/except:SyntaxError/call:_pseudo_parse_arglist {lead}
fallback to parse arglist original parser.
it supports to represent optional arguments (ex. "func(foo [, bar])")

## PyObject.handle_signature#if:arglist/else/if:self.needs_arglist()/assign:signode {lead}
for callables, add an empty parameter list

## PyObject.get_index_text {doc}
Return the text for the index entry of the object.

## PyObject.before_content {doc}
Handle object nesting before content

        :py:class:`PyObject` represents Python language constructs. For
        constructs that are nestable, such as a Python classes, this method will
        build up a stack of the nesting hierarchy so that it can be later
        de-nested correctly, in :py:meth:`after_content`.

        For constructs that aren't nestable, the stack is bypassed, and instead
        only the most recent object is tracked. This object prefix name will be
        removed with :py:meth:`after_content`.
        

## PyObject.before_content#if:self.names/assign:(fullname, name_prefix) {lead}
fullname and name_prefix come from the `handle_signature` method.
fullname represents the full object name that is constructed using
object nesting and explicit prefixes. `name_prefix` is the
explicit prefix given in a signature

## PyObject.after_content {doc}
Handle object de-nesting after content

        If this class is a nestable object, removing the last nested class prefix
        ends further nesting in the object.

        If this class is not a nestable object, the list of classes should not
        be altered as we didn't affect the nesting levels in
        :py:meth:`before_content`.
        

## PyFunction {doc}
Description of a function.

## PyFunction.get_index_text#return {lead}
add index in own add_target_and_index() instead.

## PyDecoratorFunction {doc}
Description of a decorator.

## PyDecoratorFunction.name {lead}
a decorator function is a function after all

## PyVariable {doc}
Description of a variable.

## PyClasslike {doc}

    Description of a class-like object (classes, interfaces, exceptions).
    

## PyMethod {doc}
Description of a method.

## PyClassMethod {doc}
Description of a classmethod.

## PyStaticMethod {doc}
Description of a staticmethod.

## PyDecoratorMethod {doc}
Description of a decoratormethod.

## PyAttribute {doc}
Description of an attribute.

## PyProperty {doc}
Description of an attribute.

## PyModule {doc}

    Directive to mark description of a new module.
    

## PyModule.run#assign:content_node.document {lead}
necessary so that the child nodes get the right source/line set

## PyModule.run#if:not noindex/assign:node_id {lead}
note module to the domain

## PyModule.run#if:not noindex/call:ret.append~1 {lead}
the platform and synopsis aren't printed; in fact, they are only
used in the modindex currently

## PyCurrentModule {doc}

    This directive is just to tell Sphinx that we're documenting
    stuff in module foo, but links to module foo won't lead here.
    

## PyXRefRole.process_link#if:not has_explicit_title/assign:title/arg:'.' {trail}
only has a meaning for the target

## PyXRefRole.process_link#if:not has_explicit_title/assign:target/arg:'~' {trail}
only has a meaning for the title

## PyXRefRole.process_link#if:not has_explicit_title/if:title[0:1] == '~' {lead}
if the first character is a tilde, don't display the module/class
parts of the contents

## PyXRefRole.process_link#if:target[0:1] == '.' {lead}
if the first character is a dot, search more specific namespaces first
else search builtins first

## filter_meta_fields {doc}
Filter ``:meta:`` field from its docstring.

## filter_meta_fields#for:node in content/if:isinstance(node, nodes.field_list)/for:field in reversed(fields) {lead}
removing list items while iterating the list needs reversed()

## PythonModuleIndex {doc}

    Index subclass to provide the Python module index.
    

## PythonModuleIndex.generate#assign:ignores~1 {lead}
list of prefixes to ignore

## PythonModuleIndex.generate#assign:modules {lead}
list of all modules, sorted by module name

## PythonModuleIndex.generate#assign:prev_modname {lead}
sort out collapsible modules

## PythonModuleIndex.generate#for:modname, (docname, node_id, synopsis, platforms, deprecated) in modules/if:not modname {lead}
we stripped the whole module name?

## PythonModuleIndex.generate#for:modname, (docname, node_id, synopsis, platforms, deprecated) in modules/if:package != modname/if:prev_modname == package {lead}
it's a submodule

## PythonModuleIndex.generate#for:modname, (docname, node_id, synopsis, platforms, deprecated) in modules/if:package != modname/if:prev_modname == package/if:entries {lead}
first submodule - make parent a group head

## PythonModuleIndex.generate#for:modname, (docname, node_id, synopsis, platforms, deprecated) in modules/if:package != modname/if:prev_modname == package/elif:not prev_modname.startswith(package)/call:entries.append {lead}
submodule without parent in list, add dummy entry

## PythonModuleIndex.generate#assign:collapse {lead}
apply heuristics when to collapse modindex at page load:
only collapse if number of toplevel modules is larger than
number of submodules

## PythonModuleIndex.generate#assign:sorted_content {lead}
sort by first letter

## PythonDomain {doc}
Python language domain.

## PythonDomain.initial_data#key:objects {trail}
fullname -> docname, objtype

## PythonDomain.initial_data#key:modules {trail}
modname -> docname, synopsis, platform, deprecated

## PythonDomain.objects#return/arg:'objects' {trail}
fullname -> ObjectEntry

## PythonDomain.note_object {doc}
Note a python object for cross reference.

        .. versionadded:: 2.1
        

## PythonDomain.note_object#if:name in self.objects/if:other.aliased and aliased is False/pass {lead}
The original definition found. Override it!

## PythonDomain.note_object#if:name in self.objects/if:other.aliased and aliased is False/elif:other.aliased is False and aliased/return {lead}
The original definition is already registered.

## PythonDomain.note_object#if:name in self.objects/if:other.aliased and aliased is False/else/call:logger.warning {lead}
duplicated

## PythonDomain.modules#return/arg:'modules' {trail}
modname -> ModuleEntry

## PythonDomain.note_module {doc}
Note a python module for cross reference.

        .. versionadded:: 2.1
        

## PythonDomain.merge_domaindata#for:fullname, obj in otherdata['objects'].items() {lead}
XXX check duplicates?

## PythonDomain.find_obj {doc}
Find a Python object for "name", perhaps using the given module
        and/or classname.  Returns a list of (name, object entry) tuples.
        

## PythonDomain.find_obj#if:name[-2:] == '()' {lead}
skip parens

## PythonDomain.find_obj#if:searchmode == 1/if:objtypes is not None/if:not newname/if:modname and modname + '.' + name in self.objects and self.objects[modname + '.' + name].objtype in objtypes/else/assign:searchname {lead}
"fuzzy" searching mode

## PythonDomain.find_obj#if:searchmode == 1/else/if:name in self.objects {lead}
NOTE: searching for exact match, object type is not considered

## PythonDomain.find_obj#if:searchmode == 1/else/if:name in self.objects/elif:type == 'mod'/return {lead}
only exact matches allowed for modules

## PythonDomain.resolve_xref#if:not matches and type == 'attr'/assign:matches {lead}
fallback to meth (for property; Sphinx 2.4.x)
this ensures that `:attr:` role continues to refer to the old property entry
that defined by ``method`` directive in old reST files.

## PythonDomain.resolve_xref#if:not matches and type == 'meth'/assign:matches {lead}
fallback to attr (for property)
this ensures that `:meth:` in the old reST files can refer to the property
entry that defined by ``property`` directive.

Note: _prop is a secret role only for internal look-up.

## PythonDomain.resolve_xref#if:obj[2] == 'module'/else/assign:content {lead}
determine the content of the reference by conditions

## PythonDomain.resolve_xref#if:obj[2] == 'module'/else/if:content/else/assign:children {lead}
if not found, use contnode

## PythonDomain.resolve_any_xref#assign:matches {lead}
always search in "refspecific" mode with the :any: role

## PythonDomain.resolve_any_xref#for:name, obj in matches/if:multiple_matches and obj.aliased/continue {lead}
Skip duplicated matches

## PythonDomain.resolve_any_xref#for:name, obj in matches/if:obj[2] == 'module'/else/assign:content {lead}
determine the content of the reference by conditions

## PythonDomain.resolve_any_xref#for:name, obj in matches/if:obj[2] == 'module'/else/if:content/else/assign:children {lead}
if not found, use contnode

## PythonDomain._make_module_refnode#assign:module {lead}
get additional info for modules

## PythonDomain.get_objects#for:refname, obj in self.objects.items()/if:obj.objtype != 'module' {trail}
modules are already handled

## PythonDomain.get_objects#for:refname, obj in self.objects.items()/if:obj.objtype != 'module'/if:obj.aliased/yield {lead}
aliased names are not full-text searchable.

## builtin_resolver {doc}
Do not emit nitpicky warnings for built-in types.

## builtin_resolver#if:node.get('refdomain') != 'py'/elif:node.get('reftype') in ('class', 'obj', 'exc')/if:inspect.isclass(getattr(builtins, reftarget, None))/return {lead}
built-in class

## builtin_resolver#if:node.get('refdomain') != 'py'/elif:node.get('reftype') in ('class', 'obj', 'exc')/if:istyping(reftarget)/return {lead}
typing class
