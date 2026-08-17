---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Check for imports on private external modules and names.

## PrivateImportChecker.all_used_type_annotations {lead}
A mapping of private names used as a type annotation to whether it is an acceptable import

## PrivateImportChecker.visit_importfrom#if:self.same_root_dir(node, node.modname) {lead}
Only check imported names if the module is external

## PrivateImportChecker.visit_importfrom#assign:private_names~1 {lead}
Check the imported objects first. If they are all valid type annotations, the package can be private

## PrivateImportChecker.visit_importfrom#assign:private_module_imports~1 {lead}
There are invalid imported objects, so check the name of the package

## PrivateImportChecker.visit_importfrom#if:private_module_imports/return {trail}
Do not emit messages on the objects if the package is private

## PrivateImportChecker._get_private_imports {doc}
Returns the private names from input names by a simple string check.

## PrivateImportChecker._name_is_private {doc}
Returns true if the name exists, starts with `_`, and if len(name) > 4
        it is not a dunder, i.e. it does not begin and end with two underscores.
        

## PrivateImportChecker._get_type_annotation_names {doc}
Removes from names any names that are used as type annotations with no other illegal usages.

## PrivateImportChecker._populate_type_annotations {doc}
Adds into the dict `all_used_type_annotations` the names of all names ever used as a type annotation
        in the scope and nested scopes of node and whether these names are only used for type checking.
        

## PrivateImportChecker._populate_type_annotations#for:name in node.locals/assign:private_name {lead}
If we find a private type annotation, make sure we do not mask illegal usages

## PrivateImportChecker._populate_type_annotations#for:name in node.locals/assign:name_assignments {lead}
All the assignments using this variable that we might have to check for illegal usages later

## PrivateImportChecker._populate_type_annotations#for:name in node.locals/if:private_name is not None/assign:all_used_type_annotations[ private_name ] {lead}
Found a new private annotation, make sure we are not accessing it elsewhere

## PrivateImportChecker._populate_type_annotations_function {doc}
Adds into the dict `all_used_type_annotations` the names of all names used as a type annotation
        in the arguments and return type of the function node.
        

## PrivateImportChecker._populate_type_annotations_annotation {doc}
Handles the possibility of an annotation either being a Name, i.e. just type,
        or a Subscript e.g. `Optional[type]` or an Attribute, e.g. `pylint.lint.linter`.
        

## PrivateImportChecker._populate_type_annotations_annotation#if:isinstance(node, nodes.Subscript) {trail}
e.g. Optional[List[str]]

## PrivateImportChecker._populate_type_annotations_annotation#if:isinstance(node, nodes.Subscript)/call:self._populate_type_annotations_annotation {lead}
slice is the next nested type

## PrivateImportChecker._populate_type_annotations_annotation#if:isinstance(node, nodes.Subscript)/return {lead}
value is the current type name: could be a Name or Attribute

## PrivateImportChecker._populate_type_annotations_annotation#if:isinstance(node, nodes.Attribute)/return {lead}
An attribute is a type like `pylint.lint.pylinter`. node.expr is the next level up, could be another attribute

## PrivateImportChecker._assignments_call_private_name {doc}
Returns True if no assignments involve accessing `private_name`.

## PrivateImportChecker._assignments_call_private_name#if:all(not assignment.value for assignment in assignments)/return {lead}
Variable annotated but unassigned is not allowed because there may be
possible illegal access elsewhere

## PrivateImportChecker.same_root_dir {doc}
Does the node's file's path contain the base name of `import_mod_name`?

## PrivateImportChecker.same_root_dir#if:not import_mod_name {trail}
from . import ...
