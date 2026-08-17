---
style: plain
---

## <module> {doc}

    sphinx.pycode.ast
    ~~~~~~~~~~~~~~~~~

    Helpers for AST (Abstract Syntax Tree).

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:sys.version_info > (3, 8)/else/try/import:typed_ast {lead}
use typed_ast module if installed

## parse {doc}
Parse the *code* using built-in ast or typed_ast.

    This enables "type_comments" feature if possible.
    

## parse#try/return {lead}
type_comments parameter is available on py38+

## parse#try/except:TypeError/return {lead}
fallback to ast module.
typed_ast is used to parse type_comments if installed.

## unparse {doc}
Unparse an AST to string.

## _UnparseVisitor {lead}
a greatly cut-down version of `ast._Unparser`

## _UnparseVisitor._visit_arg_with_default {doc}
Unparse a single argument to a string.

## _UnparseVisitor.visit_arguments#if:hasattr(node, "posonlyargs")~1 {trail}
for py38+

## _UnparseVisitor.visit_arguments#if:hasattr(node, "posonlyargs")~2 {trail}
for py38+

## _UnparseVisitor.visit_Bytes {lead}
these ast nodes were deprecated in python 3.8
