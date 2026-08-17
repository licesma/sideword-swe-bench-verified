---
style: plain
---

## <module> {doc}

Sphinx plugins for Django documentation.


## simple_option_desc_re {lead}
RE for option descriptions without a '--' prefix

## setup#call:app.add_directive~4 {lead}
register the snippet directive

## setup#call:app.add_node {lead}
register a node for snippet directive so that the xml parser
knows how to handle the enter/exit parsing event

## snippet_with_filename {doc}

    Subclass the literal_block to override the visit/depart event handlers
    

## visit_snippet_literal {doc}

    default literal block handler
    

## depart_snippet_literal {doc}

    default literal block handler
    

## visit_snippet {doc}

    HTML document generator visit handler
    

## visit_snippet#if:'language' in node/assign:lang {lead}
code-block directives

## visit_snippet_latex {doc}

    Latex document generator visit handler
    

## visit_snippet_latex#if:'language' in node/assign:lang {lead}
code-block directives

## visit_snippet_latex#call:self.body.append~1/arg:'\n{\\colorbox[rgb]{0.9,0.9,0.9}' '{\\makebox[\\textwidth][l]' '{\\small\\texttt{%s}}}}\n' % ( fname.replace('_', r'\_'), ) {lead}
Some filenames have '_', which is special in latex.

## visit_snippet_latex#assign:hlcode~2 {trail}
strip \end{Verbatim}

## visit_snippet_latex#raise:nodes.SkipNode {lead}
Prevent rawsource from appearing in output a second time.

## depart_snippet_latex {doc}

    Latex document generator depart handler.
    

## SnippetWithFilename {doc}

    The 'snippet' directive that allows to add the filename (optional)
    of a code snippet in the document. This is modeled after CodeBlock.
    

## DjangoHTMLTranslator {doc}

    Django-specific reST to HTML tweaks.
    

## DjangoHTMLTranslator.visit_table {lead}
Don't use border=1, which docutils does by default.

## DjangoHTMLTranslator._table_row_index {trail}
Needed by Sphinx

## DjangoHTMLTranslator.visit_desc_parameterlist#call:self.body.append/arg:'(' {trail}
by default sphinx puts <big> around the "("

## DjangoHTMLTranslator.version_text {lead}

Turn the "new in version" stuff (versionadded/versionchanged) into a
better callout -- the Sphinx default is just a little span,
which is a bit less obvious that I'd like.

FIXME: these messages are all hardcoded in English. We need to change
that to accommodate other language docs, but I can't work out how to make
that work.


## DjangoHTMLTranslator.visit_section {lead}
Give each section a unique ID -- nice for custom CSS hooks

## DjangoStandaloneHTMLBuilder {doc}

    Subclass to add some extra things we need.
    
