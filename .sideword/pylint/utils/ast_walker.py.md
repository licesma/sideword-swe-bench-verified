---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## AstCallback {lead}
Callable parameter type NodeNG not completely correct.
Due to contravariance of Callable parameter types,
it should be a Union of all NodeNG subclasses.
However, since the methods are only retrieved with
getattr(checker, member) and thus are inferred as Any,
NodeNG will work too.

## ASTWalker.nbstatements {lead}
callbacks per node types

## ASTWalker.add_checker {doc}
Walk to the checker's dir and collect visit and leave methods.

## ASTWalker.add_checker#for:member in dir(checker)/if:member.startswith("visit_")/if:self._is_method_enabled(v_meth) {lead}
don't use visit_methods with no activated message:

## ASTWalker.add_checker#for:member in dir(checker)/if:member.startswith("visit_")/elif:member.startswith("leave_")/if:self._is_method_enabled(l_meth) {lead}
don't use leave_methods with no activated message:

## ASTWalker.add_checker#if:visit_default {post}
For now, we have no "leave_default" method in Pylint

## ASTWalker.walk {doc}
Call visit events of astroid checkers for the given node, recurse on
        its children, then leave events.
        

## ASTWalker.walk#assign:visit_events {lead}
Detect if the node is a new name for a deprecated alias.
In this case, favour the methods for the deprecated
alias if any,  in order to maintain backwards
compatibility.

## ASTWalker.walk#try/for:callback in visit_events {lead}
generate events for this node on each checker

## ASTWalker.walk#try/for:child in astroid.get_children() {lead}
recurse on children
