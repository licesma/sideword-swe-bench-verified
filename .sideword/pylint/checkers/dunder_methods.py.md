---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## DunderCallChecker {doc}
Check for unnecessary dunder method calls.

    Docs: https://docs.python.org/3/reference/datamodel.html#basic-customization
    We exclude __new__, __subclasses__, __init_subclass__, __set_name__,
    __class_getitem__, __missing__, __exit__, __await__,
    __aexit__, __getnewargs_ex__, __getnewargs__, __getstate__,
    __setstate__, __reduce__, __reduce_ex__
    since these either have no alternative method of being called or
    have a genuine use case for being called manually.

    Additionally, we exclude classes that are not instantiated since these
    might be used to access the dunder methods of a base class of an instance.
    We also exclude dunder method calls on super() since
    these can't be written in an alternative manner.
    

## DunderCallChecker.within_dunder_def {doc}
Check if dunder method call is within a dunder method definition.

## DunderCallChecker.visit_call {doc}
Check if method being called is an unnecessary dunder method.

## DunderCallChecker.visit_call#if:isinstance(node.func, nodes.Attribute) and node.func.attrname in DUNDER_METHODS and not self.within_dunder_def(node) and not ( isinstance(node.func.expr, nodes.Call) and isinstance(node.func.expr.func, nodes.Name) and node.func.expr.func.name == "super" )/if:not (inf_expr in {None, Uninferable} or isinstance(inf_expr, Instance))/return {lead}
Skip dunder calls to non instantiated classes.
