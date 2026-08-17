---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Generic classes/functions for pyreverse core/extensions.

## get_default_options {doc}
Read config file and return list of options.

## get_default_options#if:home/try/except:OSError/pass {trail}
ignore if no config file found

## insert_default_options {doc}
Insert default options to sys.argv.

## SPECIAL {lead}
astroid utilities ###########################################################

## get_visibility {doc}
Return the visibility from a name: public, protected, private or special.

## is_abstract {doc}
Return true if the given class node correspond to an abstract class
    definition.
    

## is_final {doc}
Return true if the given class/function node correspond to final
    definition.
    

## is_interface#return {lead}
bw compatibility

## is_exception#return {lead}
bw compatibility

## _CONSTRUCTOR {lead}
Helpers #####################################################################

## FilterMixIn {doc}
Filter nodes according to a mode and nodes' visibility.

## FilterMixIn.__init__ {doc}
Init filter modes.

## FilterMixIn.show_attr {doc}
Return true if the node should be treated.

## ASTWalker {doc}
A walker visiting a tree in preorder, calling on the handler:.

    * visit_<class name> on entering a node, where class name is the class of
    the node in lower case

    * leave_<class name> on leaving a node, where class name is the class of
    the node in lower case
    

## ASTWalker.walk {doc}
Walk on the tree from <node>, getting callbacks from handler.

## ASTWalker.get_callbacks {doc}
Get callbacks from handler for the visited node.

## ASTWalker.visit {doc}
Walk on the tree from <node>, getting callbacks from handler.

## ASTWalker.leave {doc}
Walk on the tree from <node>, getting callbacks from handler.

## LocalsVisitor {doc}
Visit a project by traversing the locals dictionary.

## LocalsVisitor.visit {doc}
Launch the visit starting from the given node.

## LocalsVisitor.visit#if:hasattr(node, "locals") {trail}
skip Instance and other proxy

## get_annotation {doc}
Return the annotation for `node`.

## infer_node {doc}
Return a set containing the node annotation if it exists
    otherwise return a set of the inferred types using the NodeNG.infer method.
    

## check_graphviz_availability {doc}
Check if the ``dot`` command is available on the machine.

    This is needed if image output is desired and ``dot`` is used to convert
    from *.dot or *.gv into the final output format.
    

## check_if_graphviz_supports_format {doc}
Check if the ``dot`` command supports the requested output format.

    This is needed if image output is desired and ``dot`` is used to convert
    from *.gv into the final output format.
    
