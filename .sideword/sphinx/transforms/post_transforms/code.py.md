---
style: plain
---

## <module> {doc}
transforms for code-blocks.

## HighlightLanguageTransform {doc}

    Apply highlight_language to all literal_block nodes.

    This refers both :confval:`highlight_language` setting and
    :rst:dir:`highlight` directive.  After processing, this transform
    removes ``highlightlang`` node from doctree.
    

## TrimDoctestFlagsTransform {doc}

    Trim doctest flags like ``# doctest: +FLAG`` from python code-blocks.

    see :confval:`trim_doctest_flags` for more information.
    

## TrimDoctestFlagsTransform.is_pyconsole#if:node.rawsource != node.astext()/return {trail}
skip parsed-literal node
