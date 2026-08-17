---
style: plain
---

## <module> {doc}

    sphinx.directives.other
    ~~~~~~~~~~~~~~~~~~~~~~~

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:sphinx.application {lead}
For type annotation

## TocTree {doc}

    Directive to notify Sphinx about the hierarchical structure of the docs,
    and to include a table-of-contents like tree in the current document.
    

## TocTree.run#assign:subnode['entries'] {lead}
(title, ref) pairs, where ref may be a document, or an external link,
and title may be None if the document's title is to be used

## TocTree.parse_content#assign:all_docnames {lead}
glob target documents

## TocTree.parse_content#call:all_docnames.remove/arg:self.env.docname {trail}
remove current document

## TocTree.parse_content#for:entry in self.content/assign:explicit {lead}
look for explicit titles ("Some Title <document>")

## TocTree.parse_content#for:entry in self.content/if:toctree['glob'] and glob_re.match(entry) and not explicit and not url_re.match(entry)/for:docname in docnames/call:all_docnames.remove/arg:docname {trail}
don't include it again

## TocTree.parse_content#for:entry in self.content/if:toctree['glob'] and glob_re.match(entry) and not explicit and not url_re.match(entry)/else/for:suffix in suffixes {lead}
remove suffixes (backwards compatibility)

## TocTree.parse_content#for:entry in self.content/if:toctree['glob'] and glob_re.match(entry) and not explicit and not url_re.match(entry)/else/assign:docname {lead}
absolutize filenames

## TocTree.parse_content#if:'reversed' in self.options {lead}
entries contains all entries (self references, external links etc.)

## Author {doc}

    Directive to give the name of the author of the current document
    or section. Shown in the output only if the show_authors option is on.
    

## SeeAlso {doc}

    An admonition mentioning things to look at as reference.
    

## TabularColumns {doc}

    Directive to give an explicit tabulary column definition to LaTeX.
    

## Centered {doc}

    Directive to create a centered line of bold text.
    

## Acks {doc}

    Directive for a list of names.
    

## HList {doc}

    Directive for a list that gets compacted horizontally.
    

## HList.run#assign:npercol, nmore {lead}
create a hlist node where the items are distributed

## Only {doc}

    Directive to only include text if the given tag(s) are enabled.
    

## Only.run#assign:memo {lead}
Same as util.nested_parse_with_titles but try to handle nested
sections which should be raised higher up the doctree.

## Only.run#try/if:not surrounding_title_styles or not title_styles or title_styles[0] not in surrounding_title_styles or not self.state.parent/return {lead}
No nested sections so no special handling needed.

## Only.run#try/assign:current_depth~1 {lead}
Calculate the depths of the current and nested sections.

## Only.run#try/assign:n_sects_to_raise {lead}
Use these depths to determine where the nested sections should
be placed in the doctree.

## Include {doc}

    Like the standard "Include" directive, but interprets absolute paths
    "correctly", i.e. relative to source directory.
    

## Include.run#if:self.arguments[0].startswith('<') and self.arguments[0].endswith('>')/return {lead}
docutils "standard" includes, do not do path processing

## <module>#import:sphinx.domains.index {lead}
Import old modules here for compatibility

## setup#call:directives.register_directive~12 {lead}
register the standard rst class directive under a different name
only for backwards compatibility now

## setup#call:directives.register_directive~13 {lead}
new standard name when default-domain with "class" is in effect
