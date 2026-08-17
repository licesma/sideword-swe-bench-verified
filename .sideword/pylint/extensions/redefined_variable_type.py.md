---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## MultipleTypesChecker {doc}
Checks for variable type redefinition (NoneType excepted).

    At a function, method, class or module scope

    This rule could be improved:

    - Currently, if an attribute is set to different types in 2 methods of a
      same class, it won't be detected (see functional test)
    - One could improve the support for inference on assignment with tuples,
      ifexpr, etc. Also, it would be great to have support for inference on
      str.split()
    

## MultipleTypesChecker._check_and_add_messages#for:name, args in assigns.items()/for:redef_node, redef_type in args[1:] {lead}
Check if there is a type in the following nodes that would be
different from orig_type.

## MultipleTypesChecker._check_and_add_messages#for:name, args in assigns.items()/for:redef_node, redef_type in args[1:]/assign:orig_parent {lead}
if a variable is defined to several types in an if node,
this is not actually redefining.

## MultipleTypesChecker.visit_assign#assign:target {lead}
we don't handle multiple assignment nor slice assignment

## MultipleTypesChecker.visit_assign#if:is_none(node) {lead}
ignore NoneType
