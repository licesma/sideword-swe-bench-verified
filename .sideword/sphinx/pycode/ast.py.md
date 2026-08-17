---
style: plain
---

## <module> {doc}
Helpers for AST (Abstract Syntax Tree).

## unparse~3 {doc}
Unparse an AST to string.

## _UnparseVisitor {lead}
a greatly cut-down version of `ast._Unparser`

## _UnparseVisitor._visit_arg_with_default {doc}
Unparse a single argument to a string.

## _UnparseVisitor.visit_BinOp#if:isinstance(node.op, ast.Pow) {lead}
Special case ``**`` to not have surrounding spaces.

## _UnparseVisitor.visit_UnaryOp#if:isinstance(node.op, ast.Not) {lead}
UnaryOp is one of {UAdd, USub, Invert, Not}, which refer to ``+x``,
``-x``, ``~x``, and ``not x``. Only Not needs a space.
