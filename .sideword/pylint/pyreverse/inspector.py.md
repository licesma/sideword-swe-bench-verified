---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Visitor doing some post-processing on the astroid tree.

Try to resolve definitions (namespace) dictionary, relationship...


## _iface_hdlr {doc}
Handler used by interfaces to handle suspicious interface nodes.

## interfaces {doc}
Return an iterator on interfaces implemented by the given class node.

## IdGeneratorMixIn {doc}
Mixin adding the ability to generate integer uid.

## IdGeneratorMixIn.init_counter {doc}
Init the id counter.

## IdGeneratorMixIn.generate_id {doc}
Generate a new identifier.

## Project {doc}
A project handle a set of modules / packages.

## Linker {doc}
Walk on the project tree and resolve relationships.

    According to options the following attributes may be
    added to visited nodes:

    * uid,
      a unique identifier for the node (on astroid.Project, astroid.Module,
      astroid.Class and astroid.locals_type). Only if the linker
      has been instantiated with tag=True parameter (False by default).

    * Function
      a mapping from locals names to their bounded value, which may be a
      constant like a string or an integer, or an astroid node
      (on astroid.Module, astroid.Class and astroid.Function).

    * instance_attrs_type
      as locals_type but for klass member attributes (only on astroid.Class)

    * implements,
      list of implemented interface _objects_ (only on astroid.Class nodes)
    

## Linker.inherited_interfaces {lead}
take inherited interface in consideration or not

## Linker.tag {lead}
tag nodes or not

## Linker.project {lead}
visited project

## Linker.visit_project {doc}
Visit a pyreverse.utils.Project node.

        * optionally tag the node with a unique id
        

## Linker.visit_module {doc}
Visit an astroid.Module node.

        * set the locals_type mapping
        * set the depends mapping
        * optionally tag the node with a unique id
        

## Linker.visit_classdef {doc}
Visit an astroid.Class node.

        * set the locals_type and instance_attrs_type mappings
        * set the implements list and build it
        * optionally tag the node with a unique id
        

## Linker.visit_classdef#for:baseobj in node.ancestors(recurs=False) {lead}
resolve ancestors

## Linker.visit_classdef#assign:node.instance_attrs_type {lead}
resolve instance attributes

## Linker.visit_classdef#try {lead}
resolve implemented interface

## Linker.visit_functiondef {doc}
Visit an astroid.Function node.

        * set the locals_type mapping
        * optionally tag the node with a unique id
        

## Linker.visit_assignname {doc}
Visit an astroid.AssignName node.

        handle locals_type
        

## Linker.visit_assignname#if:hasattr(node, "_handled") {lead}
avoid double parsing done by different Linkers.visit
running over the same project:

## Linker.visit_assignname#if:node.name in node.frame(future=True)/else/assign:frame {lead}
the name has been defined as 'global' in the frame and belongs
there.

## Linker.visit_assignname#if:not hasattr(frame, "locals_type")/if:isinstance(frame, nodes.ClassDef) {lead}
If the frame doesn't have a locals_type yet,
it means it wasn't yet visited. Visit it now
to add what's missing from it.

## Linker.handle_assignattr_type {doc}
Handle an astroid.assignattr node.

        handle instance_attrs_type
        

## Linker.visit_import {doc}
Visit an astroid.Import node.

        resolve module dependencies
        

## Linker.visit_importfrom {doc}
Visit an astroid.ImportFrom node.

        resolve module dependencies
        

## Linker.visit_importfrom#for:name in node.names/assign:fullname {lead}
analyze dependencies

## Linker.compute_module {doc}
Return true if the module should be added to dependencies.

## Linker._imported_module {doc}
Notify an imported module, used to analyze dependencies.

## Linker._imported_module#if:self.compute_module(context_name, mod_path)/if:not hasattr(module, "depends") {lead}
handle dependencies

## project_from_files {doc}
Return a Project from a list of files or modules.

## project_from_files#assign:astroid_manager {lead}
build the project representation

## project_from_files#for:something in files/if:ast.package and something.find("__init__") == -1 {lead}
recurse in package except if __init__ was explicitly given

## project_from_files#for:something in files/if:ast.package and something.find("__init__") == -1/for:fpath in astroid.modutils.get_module_files( os.path.dirname(ast.file), black_list ) {lead}
recurse on others packages / modules if this is a package
