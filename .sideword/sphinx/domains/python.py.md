---
style: plain
---

## <module> {doc}

    sphinx.domains.python
    ~~~~~~~~~~~~~~~~~~~~~

    The Python domain.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:typing {lead}
For type annotation

## <module>#if:False/import:typing/item:Type {trail}
for python3.5.1

## py_sig_re {lead}
REs for Python signatures

## type_to_xref {doc}
Convert a type string to a cross reference node.

## _parse_annotation {doc}
Parse type annotation.

## _parse_annotation.unparse#if:isinstance(node, ast.Attribute)/else/raise:SyntaxError {trail}
unsupported syntax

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

## PyField.make_xref#if:rolename == 'class' and target == 'None'/assign:rolename {lead}
None is not a type, so use obj role instead.

## PyTypedField.make_xref#if:rolename == 'class' and target == 'None'/assign:rolename {lead}
None is not a type, so use obj role instead.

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

## PyObject.handle_signature#if:prefix/elif:add_module and self.env.config.add_module_names/if:modname and modname != 'exceptions'/assign:nodetext {lead}
exceptions are a special case, since they are documented in the
'exceptions' module.

## PyObject.handle_signature#if:arglist/try/except:SyntaxError/call:_pseudo_parse_arglist {lead}
fallback to parse arglist original parser.
it supports to represent optional arguments (ex. "func(foo [, bar])")

## PyObject.handle_signature#if:arglist/else/if:self.needs_arglist()/assign:signode {lead}
for callables, add an empty parameter list

## PyObject.get_index_text {doc}
Return the text for the index entry of the object.

## PyObject.add_target_and_index#if:node_id != fullname and fullname not in self.state.document.ids {lead}
Assign old styled node_id(fullname) not to break old hyperlinks (if possible)
Note: Will removed in Sphinx-5.0  (RemovedInSphinx50Warning)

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
        

## PyModulelevel {doc}

    Description of an object on module level (functions, data).
    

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
    

## PyClassmember {doc}

    Description of a class member (methods, attributes).
    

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

## PyDecoratorMixin {doc}

    Mixin for decorator directives.
    

## PyModule {doc}

    Directive to mark description of a new module.
    

## PyModule.run#if:not noindex/assign:node_id {lead}
note module to the domain

## PyModule.run#if:not noindex/assign:old_node_id {lead}
Assign old styled node_id not to break old hyperlinks (if possible)
Note: Will removed in Sphinx-5.0  (RemovedInSphinx50Warning)

## PyModule.run#if:not noindex/call:ret.append~1 {lead}
the platform and synopsis aren't printed; in fact, they are only
used in the modindex currently

## PyModule.make_old_id {doc}
Generate old styled node_id.

        Old styled node_id is incompatible with docutils' node_id.
        It can contain dots and hyphens.

        .. note:: Old styled node_id was mainly used until Sphinx-3.0.
        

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

## PythonModuleIndex {doc}

    Index subclass to provide the Python module index.
    

## PythonModuleIndex.generate#assign:ignores~1 {lead}
list of prefixes to ignore

## PythonModuleIndex.generate#assign:modules {lead}
list of all modules, sorted by module name

## PythonModuleIndex.generate#assign:prev_modname {lead}
sort out collapsable modules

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
fallback to meth (for property)

## PythonDomain.resolve_any_xref#assign:matches {lead}
always search in "refspecific" mode with the :any: role

## PythonDomain._make_module_refnode#assign:module {lead}
get additional info for modules

## PythonDomain.get_objects#for:refname, obj in self.objects.items()/if:obj.objtype != 'module' {trail}
modules are already handled

## builtin_resolver {doc}
Do not emit nitpicky warnings for built-in types.

## builtin_resolver#if:node.get('refdomain') != 'py'/elif:node.get('reftype') in ('class', 'exc')/if:inspect.isclass(getattr(builtins, reftarget, None))/return {lead}
built-in class

## builtin_resolver#if:node.get('refdomain') != 'py'/elif:node.get('reftype') in ('class', 'exc')/if:inspect.isclass(getattr(builtins, reftarget, None))/elif:istyping(reftarget)/return {lead}
typing class
