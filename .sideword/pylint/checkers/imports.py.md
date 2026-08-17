---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Imports checkers for Python code.

## _qualified_names {doc}
Split the names of the given module into subparts.

    For example,
        _qualified_names('pylint.checkers.ImportsChecker')
    returns
        ['pylint', 'pylint.checkers', 'pylint.checkers.ImportsChecker']
    

## _get_first_import {doc}
Return the node where [base.]<name> is imported or None if not found.

## _ignore_import_failure#if:is_node_in_guarded_import_block(node)/return {lead}
Ignore import failure if part of guarded import block
I.e. `sys.version_info` or `typing.TYPE_CHECKING`

## _make_tree_defs {lead}
utilities to represents import dependencies as tree and dot graph ###########

## _make_tree_defs {doc}
Get a list of 2-uple (module, list_of_files_which_import_this_module),
    it will return a dictionary to represent this as a tree.
    

## _repr_tree_defs {doc}
Return a string which represents imports as a tree.

## _dependencies_graph {doc}
Write dependencies as a dot (graphviz) file.

## _make_graph {doc}
Generate a dependencies graph and add some information about it in the
    report's section.
    

## MSGS {lead}
the import checker itself ###################################################

## ImportsChecker {doc}
BaseChecker for import statements.

    Checks for
    * external modules dependencies
    * relative / wildcard imports
    * cyclic imports
    * uses of deprecated modules
    * uses of modules instead of preferred modules
    

## ImportsChecker._module_pkg {trail}
mapping of modules to the pkg they belong in

## ImportsChecker.open {doc}
Called before visiting project (i.e set of modules).

## ImportsChecker.open#assign:self._module_pkg {trail}
mapping of modules to the pkg they belong in

## ImportsChecker.preferred_modules {lead}
Build a mapping {'module': 'preferred-module'}

## ImportsChecker.close {doc}
Called before visiting project (i.e set of modules).

## ImportsChecker.deprecated_modules {doc}
Callback returning the deprecated modules.

## ImportsChecker.deprecated_modules#assign:all_deprecated_modules {lead}
First get the modules the user indicated

## ImportsChecker.deprecated_modules#for:since_vers, mod_set in DEPRECATED_MODULES.items() {lead}
Now get the hard-coded ones from the stdlib

## ImportsChecker.visit_import {doc}
Triggered when an import statement is seen.

## ImportsChecker.visit_import#for:name in names/if:isinstance(node.parent, nodes.Module)/call:self._check_position {lead}
Allow imports nested

## ImportsChecker.visit_importfrom {doc}
Triggered when a from statement is seen.

## ImportsChecker.visit_importfrom#if:isinstance(node.parent, nodes.Module)/call:self._check_position {lead}
Allow imports nested

## ImportsChecker.leave_module#assign:std_imports, ext_imports, loc_imports {lead}
Check imports are grouped by category (standard, 3rd party, local)

## ImportsChecker.leave_module#assign:met_import {lead}
Check that imports are grouped by package within a given category

## ImportsChecker.leave_module#assign:met_import {trail}
set for 'import x' style

## ImportsChecker.leave_module#assign:met_from {trail}
set for 'from x import y' style

## ImportsChecker.compute_first_non_import_node#if:self._first_non_import_node {lead}
if the node does not contain an import instruction, and if it is the
first node of the module, keep a track of it (all the import positions
of the module will be compared to the position of this first
instruction)

## ImportsChecker.compute_first_non_import_node#if:isinstance(node, nodes.Assign)/assign:valid_targets {lead}
Add compatibility for module level dunder names
https://www.python.org/dev/peps/pep-0008/#module-level-dunder-names

## ImportsChecker.visit_functiondef#if:self._first_non_import_node {lead}
If it is the first non import instruction of the module, record it.

## ImportsChecker.visit_functiondef#if:not isinstance(node.parent.scope(), nodes.Module) {lead}
Check if the node belongs to an `If` or a `Try` block. If they
contain imports, skip recording this node.

## ImportsChecker._check_misplaced_future#if:basename == "__future__"/assign:prev {lead}
check if this is the first non-docstring statement in the module

## ImportsChecker._check_misplaced_future#if:basename == "__future__"/if:prev/if:not ( isinstance(prev, nodes.ImportFrom) and prev.modname == "__future__" ) {lead}
consecutive future statements are possible

## ImportsChecker._check_same_line_imports#assign:names {lead}
Detect duplicate imports on the same line.

## ImportsChecker._check_position {doc}
Check `node` import or importfrom node position is correct.

        Send a message  if `node` comes before another instruction
        

## ImportsChecker._check_position#if:self._first_non_import_node {lead}
if a first non-import instruction has already been encountered,
it means the import comes after it and therefore is not well placed

## ImportsChecker._record_import {doc}
Record the package `node` imports from.

## ImportsChecker._record_import#if:isinstance(node, nodes.ImportFrom) and (node.level or 0) >= 1/assign:importedname {lead}
We need the importedname with first point to detect local package
Example of node:
 'from .my_package1 import MyClass1'
 the output should be '.my_package1' instead of 'my_package1'
Example of node:
 'from . import my_package2'
 the output should be '.my_package2' instead of '{pyfile}'

## ImportsChecker._check_imports_order {doc}
Checks imports of module `node` are grouped by category.

        Imports must follow this order: standard, 3rd party, local
        

## ImportsChecker._check_imports_order#assign:external_imports {lead}
need of a list that holds third or first party ordered import

## ImportsChecker._add_imported_module {doc}
Notify an imported module, used to analyze dependencies.

## ImportsChecker._add_imported_module#if:context_name == importedmodname/elif:not astroid.modutils.is_standard_module(importedmodname)/if:base != "__init__" and context_name not in self._module_pkg {lead}
if this is not a package __init__ module

## ImportsChecker._add_imported_module#if:context_name == importedmodname/elif:not astroid.modutils.is_standard_module(importedmodname)/if:base != "__init__" and context_name not in self._module_pkg/assign:self._module_pkg[context_name] {lead}
record the module's parent, or the module itself if this is
a top level module, as the package it belongs to

## ImportsChecker._add_imported_module#if:context_name == importedmodname/elif:not astroid.modutils.is_standard_module(importedmodname)/assign:dependencies_stat {lead}
handle dependencies

## ImportsChecker._add_imported_module#if:context_name == importedmodname/elif:not astroid.modutils.is_standard_module(importedmodname)/call:self.import_graph[context_name].add {lead}
update import graph

## ImportsChecker._check_preferred_module {doc}
Check if the module has a preferred replacement.

## ImportsChecker._check_reimport {doc}
Check if the import is necessary (i.e. not already done).

## ImportsChecker._report_external_dependencies {doc}
Return a verbatim layout for displaying dependencies.

## ImportsChecker._report_dependencies_graph {doc}
Write dependencies as a dot (graphviz) file.

## ImportsChecker._filter_dependencies_graph {doc}
Build the internal or the external dependency graph.

## ImportsChecker._external_dependencies_info {doc}
Return cached external dependencies information or build and
        cache them.
        

## ImportsChecker._internal_dependencies_info {doc}
Return cached internal dependencies information or build and
        cache them.
        

## ImportsChecker._check_wildcard_imports#if:node.root().package/return {lead}
Skip the check if in __init__.py issue #2026

## ImportsChecker._check_toplevel {doc}
Check whether the import is made outside the module toplevel.

## ImportsChecker._check_toplevel#if:isinstance(node.scope(), nodes.Module) {lead}
If the scope of the import is a module, then obviously it is
not outside the module toplevel.

## ImportsChecker._check_toplevel#assign:scoped_imports {lead}
Get the full names of all the imports that are only allowed at the module level
