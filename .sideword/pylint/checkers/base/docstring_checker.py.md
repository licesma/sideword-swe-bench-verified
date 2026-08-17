---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Docstring checker from the basic checker.

## NO_REQUIRED_DOC_RGX {lead}
do not require a doc string on private/system methods

## _infer_dunder_doc_attribute#try {lead}
Try to see if we have a `__doc__` attribute.

## DocStringChecker.visit_functiondef#if:self.linter.config.no_docstring_rgx.match(node.name) is None/if:isinstance(node.parent.frame(future=True), nodes.ClassDef)/for:ancestor in node.parent.frame(future=True).ancestors() {lead}
check if node is from a method overridden by its ancestor

## DocStringChecker._check_docstring {doc}
Check if the node has a non-empty docstring.

## DocStringChecker._check_docstring#if:docstring is None~2/if:node_type == "module" and not lines/return {lead}
If the module does not have a body, there's no reason
to require a docstring.

## DocStringChecker._check_docstring#if:docstring is None~2/if:node.body and isinstance(node.body[0], nodes.Expr) and isinstance(node.body[0].value, nodes.Call)/assign:func {lead}
Most likely a string with a format call. Let's see.

## DocStringChecker._check_docstring#if:docstring is None~2/if:node.body and isinstance(node.body[0], nodes.Expr) and isinstance(node.body[0].value, nodes.Call)/if:isinstance(func, astroid.BoundMethod) and isinstance( func.bound, astroid.Instance )/if:func.bound.name in {"str", "unicode", "bytes"} {lead}
Strings.
