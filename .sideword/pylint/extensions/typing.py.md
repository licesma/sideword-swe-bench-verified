---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## TypingChecker {doc}
Find issue specifically related to type annotations.

## TypingChecker.__init__ {doc}
Initialize checker instance.

## TypingChecker._msg_postponed_eval_hint {doc}
Message hint if postponed evaluation isn't enabled.

## TypingChecker._check_for_alternative_union_syntax {doc}
Check if alternative union syntax could be used.

        Requires
        - Python 3.10
        - OR: Python 3.7+ with postponed evaluation in
              a type annotation context
        

## TypingChecker._check_for_typing_alias {doc}
Check if typing alias is deprecated or could be replaced.

        Requires
        - Python 3.9
        - OR: Python 3.7+ with postponed evaluation in
              a type annotation context

        For Python 3.7+: Only emit message if change doesn't create
            any name collisions, only ever used in a type annotation
            context, and can safely be replaced.
        

## TypingChecker._check_for_typing_alias#if:not is_node_in_type_annotation_context(node) and isinstance( node.parent, nodes.Subscript ) {lead}
For PY37+, check for type annotation context first

## TypingChecker.leave_module {doc}
After parsing of module is complete, add messages for
        'consider-using-alias' check.

        Make sure results are safe to recommend / collision free.
        

## TypingChecker.leave_module#assign:self._found_broken_callable_location {lead}
Clear all module cache variables

## TypingChecker._check_broken_noreturn {doc}
Check for 'NoReturn' inside compound types.

## TypingChecker._check_broken_noreturn#if:not isinstance(node.parent, nodes.BaseContainer)/return {lead}
NoReturn not part of a Union or Callable type

## TypingChecker._check_broken_noreturn#for:inferred in node.infer()/if:isinstance(inferred, (nodes.FunctionDef, nodes.ClassDef)) and inferred.qname() in TYPING_NORETURN or isinstance(inferred, astroid.bases.BaseInstance) and isinstance(inferred._proxied, nodes.ClassDef) and inferred._proxied.qname() == "typing._SpecialForm" {lead}
To deal with typing_extensions, don't use safe_infer

## TypingChecker._check_broken_noreturn#for:inferred in node.infer()/if:isinstance(inferred, (nodes.FunctionDef, nodes.ClassDef)) and inferred.qname() in TYPING_NORETURN or isinstance(inferred, astroid.bases.BaseInstance) and isinstance(inferred._proxied, nodes.ClassDef) and inferred._proxied.qname() == "typing._SpecialForm"/call:self.add_message {lead}
In Python 3.7 - 3.8, NoReturn is alias of '_SpecialForm'

## TypingChecker._check_broken_callable {doc}
Check for 'collections.abc.Callable' inside Optional and Union.

## TypingChecker._broken_callable_location {doc}
Check if node would be a broken location for collections.abc.Callable.

## TypingChecker._broken_callable_location#if:not ( isinstance(node.parent, nodes.Subscript) and isinstance(node.parent.slice, nodes.Tuple) and len(node.parent.slice.elts) == 2 and isinstance(node.parent.slice.elts[0], nodes.List) ) {lead}
Check first Callable arg is a list of arguments -> Callable[[int], None]

## TypingChecker._broken_callable_location#assign:parent_subscript {lead}
Check nested inside Optional or Union
